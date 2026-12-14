"""
Tests for the KnowledgeService.
"""

import unittest
from tempfile import TemporaryDirectory
from pathlib import Path

from codex_nexus.knowledge import KnowledgeService
from codex_nexus.storage import JsonStorageProvider


class TestKnowledgeService(unittest.TestCase):

    def setUp(self):
        """Create temporary storage for each test."""
        self.temp_dir = TemporaryDirectory()
        storage = JsonStorageProvider(Path(self.temp_dir.name))
        self.service = KnowledgeService(storage)

    def tearDown(self):
        """Clean up temporary storage."""
        self.temp_dir.cleanup()

    def test_create_and_retrieve_item(self):
        item = self.service.create(
            title="Test item",
            content="Codex Nexus is working!"
        )

        retrieved = self.service.get(item.id)

        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.title, "Test item")
        self.assertEqual(retrieved.content, "Codex Nexus is working!")

    def test_list_items(self):
        self.service.create("First item", "First content")
        self.service.create("Second item", "Second content")

        items = self.service.list_all()

        self.assertEqual(len(items), 2)

    def test_update_item(self):
        item = self.service.create("Original title", "Original content")

        updated = self.service.update(
            item.id,
            title="Updated title",
            content="Updated content"
        )

        self.assertEqual(updated.title, "Updated title")
        self.assertEqual(updated.content, "Updated content")

    def test_delete_item(self):
        item = self.service.create("Delete me", "Temporary content")

        self.service.delete(item.id)

        self.assertIsNone(self.service.get(item.id))

    def test_update_missing_item(self):
        from uuid import uuid4

        with self.assertRaises(ValueError):
            self.service.update(uuid4(), title="Missing item")


if __name__ == "__main__":
    unittest.main()
