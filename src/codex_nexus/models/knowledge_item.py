"""
Knowledge item model.

Defines the fundamental unit of knowledge within Codex Nexus.
"""

from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4


@dataclass
class KnowledgeItem:
    """Represents a unit of knowledge managed by Codex Nexus."""

    title: str
    content: str
    item_type: str = "note"
    source: str | None = None
    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    metadata: dict[str, object] = field(default_factory=dict)