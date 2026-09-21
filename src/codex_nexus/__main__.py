"""
Codex Nexus

Application entry point.
"""

from pathlib import Path

from .core.application import Application
from .storage import JsonStorageProvider


def main() -> None:
    """Start the Codex Nexus application."""
    storage = JsonStorageProvider(Path("data"))
    app = Application(storage)
    app.start()


if __name__ == "__main__":
    main()