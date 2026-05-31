"""Bot bootstrap: build the Bot/Dispatcher and run polling."""

from __future__ import annotations

import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from .config import Config
from .database import create_database
from .handlers import make_router
from .middlewares import ChatWhitelistMiddleware
from .seadelivery import create_sea_store, make_sea_admin_router, make_sea_router

logger = logging.getLogger(__name__)


async def run(config: Config) -> None:
    db = create_database(config.database_url)
    await db.connect()
    sea_store = create_sea_store(config.database_url)
    await sea_store.connect()
    try:
        bot = Bot(
            token=config.bot_token,
            default=DefaultBotProperties(parse_mode=ParseMode.HTML),
        )
        dp = Dispatcher()
        whitelist = ChatWhitelistMiddleware(config.allowed_chat_ids)
        dp.message.outer_middleware(whitelist)
        dp.callback_query.outer_middleware(whitelist)
        # Роутеры события «Морская доставка» подключаются раньше репутационного:
        # его mention-обработчик (F.entities) иначе перехватил бы сообщения с
        # хештегом #морскаядоставка.
        dp.include_router(make_sea_admin_router(sea_store, config))
        dp.include_router(make_sea_router(sea_store))
        dp.include_router(make_router(db, config))

        me = await bot.get_me()
        logger.info("Starting bot @%s (id=%s)", me.username, me.id)

        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await db.close()
        await sea_store.close()


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    config = Config.from_env()
    asyncio.run(run(config))
