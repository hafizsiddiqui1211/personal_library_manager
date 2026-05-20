# storage/json_repository.py  --  Data Access Layer
# Personal Library Manager v2.0  |  To-Be System

import json
import os
import shutil

from models.book import Book


class JsonRepository:
    """
    Loads and persists the book collection to/from a JSON file.
    Creates an automatic backup (books_backup.json) on every save.
    """

    def __init__(self,
                 data_path: str = 'data/books_data.json',
                 backup_path: str = 'data/books_backup.json'):
        self.data_path   = data_path
        self.backup_path = backup_path
        # Ensure the data/ folder exists
        os.makedirs(os.path.dirname(data_path), exist_ok=True)

    def load(self) -> list:
        """Return a list of Book objects from the JSON file."""
        try:
            with open(self.data_path, 'r') as f:
                raw = json.load(f)
            return [Book.from_dict(d) for d in raw]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save(self, books: list) -> None:
        """Backup existing data file, then write the updated list."""
        if os.path.exists(self.data_path):
            shutil.copy(self.data_path, self.backup_path)
        with open(self.data_path, 'w') as f:
            json.dump([b.to_dict() for b in books], f, indent=4)
