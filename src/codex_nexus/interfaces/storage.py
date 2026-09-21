"""
Storage interfaces for Codex Nexus.
"""

from abc import ABC, abstractmethod
from uuid import UUID

from codex_nexus.models import KnowledgeItem


class StorageProvider(ABC):
    """Abstract interface for Codex Nexus storage providers."""

    @abstractmethod
    def save(self, item: KnowledgeItem) -> None:
        """Save a knowledge item."""
        raise NotImplementedError

    @abstractmethod
    def get(self, item_id: UUID) -> KnowledgeItem | None:
        """Retrieve a knowledge item by its ID."""
        raise NotImplementedError

    @abstractmethod
    def delete(self, item_id: UUID) -> None:
        """Delete a knowledge item by its ID."""
        raise NotImplementedError

    @abstractmethod
    def list_all(self) -> list[KnowledgeItem]:
        """Return all stored knowledge items."""
        raise NotImplementedError