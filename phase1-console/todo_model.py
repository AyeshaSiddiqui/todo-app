"""Todo entity model for Phase I console application.

This module defines the Todo dataclass and status constants.
Designed to be reusable in Phase II (can be converted to SQLModel).
"""

from dataclasses import dataclass, field
from datetime import datetime

# Status constants
STATUS_PENDING = "pending"
STATUS_COMPLETE = "complete"


@dataclass
class Todo:
    """Represents a single todo item.

    Attributes:
        id: Unique numeric identifier (auto-generated)
        title: Task description (required, non-empty)
        status: Current state - "pending" or "complete"
        created: Timestamp when todo was created
    """
    id: int
    title: str
    status: str = STATUS_PENDING
    created: datetime = field(default_factory=datetime.now)
