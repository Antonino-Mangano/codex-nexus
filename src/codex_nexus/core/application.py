"""
Core application definitions.
"""

from codex_nexus.interfaces import StorageProvider


class Application:
    """Represents the Codex Nexus application."""

    def __init__(self, storage: StorageProvider) -> None:
        """Initialize the application with a storage provider."""
        self.storage = storage

    def start(self) -> None:
        """Start the Codex Nexus application."""
        print("Application started.")
        print(f"Storage provider: {type(self.storage).__name__}")
