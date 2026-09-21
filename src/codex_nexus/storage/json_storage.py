"""
JSON storage provider for Codex Nexus.
"""

import json
from datetime import datetime
from pathlib import Path
from uuid import UUID

from codex_nexus.interfaces import StorageProvider
from codex_nexus.models import KnowledgeItem


class JsonStorageProvider(StorageProvider):
    """Store knowledge items as individual JSON files."""

    def __init__(self, root: Path) -> None:
        """Initialize the JSON storage directory."""
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def _path(self, item_id: UUID) -> Path:
        """Return the file path for a knowledge item."""
        return self.root / f"{item_id}.json"

    def _serialize(self, item: KnowledgeItem) -> dict[str, object]:
        """Convert a knowledge item into JSON-compatible data."""
        return {
            "id": str(item.id),
            "title": item.title,
            "content": item.content,
            "item_type": item.item_type,
            "source": item.source,
            "created_at": item.created_at.isoformat(),
            "updated_at": item.updated_at.isoformat(),
            "metadata": item.metadata,
        }

    def _deserialize(self, data: dict[str, object]) -> KnowledgeItem:
        """Convert JSON data back into a knowledge item."""
        return KnowledgeItem(
            id=UUID(str(data["id"])),
            title=str(data["title"]),
            content=str(data["content"]),
            item_type=str(data["item_type"]),
            source=data["source"] if data["source"] is None else str(data["source"]),
            created_at=datetime.fromisoformat(str(data["created_at"])),
            updated_at=datetime.fromisoformat(str(data["updated_at"])),
            metadata=dict(data["metadata"]),
        )

    def save(self, item: KnowledgeItem) -> None:
        """Save a knowledge item as a JSON file."""
        path = self._path(item.id)

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                self._serialize(item),
                file,
                indent=4,
                ensure_ascii=False,
            )

    def get(self, item_id: UUID) -> KnowledgeItem | None:
        """Retrieve a knowledge item by its ID."""
        path = self._path(item_id)

        if not path.exists():
            return None

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return self._deserialize(data)

    def delete(self, item_id: UUID) -> None:
        """Delete a knowledge item by its ID."""
        path = self._path(item_id)

        if path.exists():
            path.unlink()

    def list_all(self) -> list[KnowledgeItem]:
        """Return all stored knowledge items."""
        items: list[KnowledgeItem] = []

        for path in sorted(self.root.glob("*.json")):
            with path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            items.append(self._deserialize(data))

        return items