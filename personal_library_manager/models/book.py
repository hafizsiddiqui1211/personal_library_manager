# models/book.py  --  Book data class (Model Layer)
# Personal Library Manager v2.0  |  To-Be System


class Book:
    """Represents a single book record with type-safe attributes."""

    def __init__(self, book_id: int, title: str, author: str,
                 year: int, genre: str, read: bool = False):
        self.book_id = book_id   # unique integer primary key
        self.title   = title
        self.author  = author
        self.year    = year      # stored as integer (fixed from As-Is string bug)
        self.genre   = genre
        self.read    = read

    def to_dict(self) -> dict:
        """Serialize to a plain dictionary for JSON storage."""
        return {
            'id':     self.book_id,
            'title':  self.title,
            'author': self.author,
            'year':   self.year,
            'genre':  self.genre,
            'read':   self.read,
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Book':
        """Deserialize from a plain dictionary (loaded from JSON)."""
        return cls(
            book_id=int(data.get('id', 0)),
            title=data.get('title', ''),
            author=data.get('author', ''),
            year=int(data.get('year', 0)),
            genre=data.get('genre', 'Unknown'),
            read=bool(data.get('read', False)),
        )

    def __repr__(self):
        status = 'Read' if self.read else 'Unread'
        return (f'[{self.book_id}] "{self.title}" by {self.author}'
                f' ({self.year}) | {self.genre} | {status}')
