"""
Knowledge service.

Provides high-level operations for managing knowledge items.
"""

from datetime import datetime
from uuid import UUID

from codex_nexus.interfaces import StorageProvider
from codex_nexus.models import KnowledgeItem


class KnowledgeService:
    """Manages the creation, retrieval, updating, and deletion of knowledge items."""

    def __init__(self, storage: StorageProvider) -> None:
        self.storage = storage

    def create(
        self,
        title: str,
        content: str,
        item_type: str = "note",
        source: str | None = None,
        metadata: dict[str, object] | None = None,
    ) -> KnowledgeItem:
        """Create and store a new knowledge item."""
        item = KnowledgeItem(
            title=title,
            content=content,
            item_type=item_type,
            source=source,
            metadata=metadata if metadata is not None else {},
        )
        self.storage.save(item)
        return item

    def get(self, item_id: UUID) -> KnowledgeItem | None:
        """Retrieve a knowledge item by its ID."""
        return self.storage.get(item_id)

    def list_all(self) -> list[KnowledgeItem]:
        """Return all stored knowledge items."""
        return self.storage.list_all()

    def update(
        self,
        item_id: UUID,
        title: str | None = None,
        content: str | None = None,
        item_type: str | None = None,
        source: str | None = None,
        metadata: dict[str, object] | None = None,
    ) -> KnowledgeItem:
        """Update an existing knowledge item."""
        item = self.storage.get(item_id)

        if item is None:
            raise ValueError(f"Knowledge item not found: {item_id}")

        if title is not None:
            item.title = title

        if content is not None:
            item.content = content

        if item_type is not None:
            item.item_type = item_type

        if source is not None:
            item.source = source

        if metadata is not None:
            item.metadata = metadata

        item.updated_at = datetime.now()

        self.storage.save(item)
        return item

    def delete(self, item_id: UUID) -> None:
        """Delete a knowledge item by its ID."""
        self.storage.delete(item_id)
