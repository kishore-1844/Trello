"""Small database helpers used by the Flask application."""

from .database import get_db_connection


def get_user_by_email(email: str):
    """Return a user row by email, or None when no account exists."""
    with get_db_connection() as connection:
        return connection.execute(
            "SELECT id, name, email, password_hash, created_at FROM users WHERE LOWER(email) = LOWER(%s)",
            (email,),
        ).fetchone()
