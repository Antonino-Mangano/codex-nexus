"""
Core application definitions.
"""

from codex_nexus.interfaces import StorageProvider
from codex_nexus.knowledge import KnowledgeService


class Application:
    """Represents the Codex Nexus application."""

    def __init__(self, storage: StorageProvider) -> None:
        """Initialize the application with a storage provider."""
        self.storage = storage
        self.knowledge_service = KnowledgeService(storage)

    def start(self) -> None:
        """Start the Codex Nexus application."""
        print("Application started.")
        print(f"Storage provider: {type(self.storage).__name__}")
        print("Knowledge service: Ready")
