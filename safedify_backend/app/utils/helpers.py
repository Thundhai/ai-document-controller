"""Shared utility functions."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, Optional

from sqlalchemy.orm import Session


def apply_update(db_obj: Any, update_data: Dict[str, Any]) -> Any:
    """Apply a dict of non-None values to an ORM object."""
    for field, value in update_data.items():
        if value is not None:
            setattr(db_obj, field, value)
    return db_obj


def paginate_query(query, skip: int = 0, limit: int = 100):
    """Apply offset / limit pagination to a SQLAlchemy query."""
    return query.offset(skip).limit(limit)
