"""Dependency readiness checks for the FastAPI application."""

import logging

import psycopg

from app.config import get_settings

logger = logging.getLogger(__name__)


def check_dependencies() -> list[str]:
    """Return problems when required dependencies are unavailable."""
    settings = get_settings()

    try:
        with (
            psycopg.connect(
                host=settings.postgres_host,
                port=settings.postgres_port,
                dbname=settings.postgres_db,
                user=settings.postgres_user,
                password=settings.postgres_password.get_secret_value(),
                connect_timeout=3,
            ) as connection,
            connection.cursor() as cursor,
        ):
            cursor.execute("SELECT 1")
            cursor.fetchone()

    except psycopg.Error:
        logger.warning("PostgreSQL readiness check failed")
        return ["PostgreSQL unavailable"]

    return []
