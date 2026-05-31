"""Морская доставка — событие-мини-игра «торговая экспедиция между островами».

Ролевой текстовый ивент для Telegram-группы: игроки помогают торговцам с
острова «Парламумти» доставлять товары между островами, проходя игровое поле
с клетками-испытаниями (три мини-игры). Всё взаимодействие — через инлайн-кнопки.

Подпакет самодостаточен и подключается к боту двумя роутерами:

* :func:`make_sea_router` — игровой роутер для участников (с гейтингом по
  хештегу ``#морскаядоставка``).
* :func:`make_sea_admin_router` — административный роутер (раунды, статистика,
  экспорт, финальный рейтинг).

Хранилище (:class:`~reputation_bot.seadelivery.store.SeaStore`) поддерживает те
же два бэкенда, что и репутационная часть бота: SQLite (локально/тесты) и
PostgreSQL (продакшен).
"""

from __future__ import annotations

from .admin import make_sea_admin_router
from .handlers import make_sea_router
from .store import SeaStore, create_sea_store

__all__ = [
    "SeaStore",
    "create_sea_store",
    "make_sea_admin_router",
    "make_sea_router",
]
