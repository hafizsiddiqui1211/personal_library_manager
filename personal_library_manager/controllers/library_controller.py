# controllers/library_controller.py  --  Business Logic (Controller Layer)
# Personal Library Manager v2.0  |  To-Be System

from models.book import Book
from storage.json_repository import JsonRepository


class LibraryController:
    """
    Handles all book-management operations.
    Validates input, enforces business rules, and coordinates persistence.
    Fully decoupled from the View (CLIView) and Storage (JsonRepository).
    """

    def __init__(self, repository: JsonRepository):
        self.repo  = repository
        self.books = self.repo.load()

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------
    def _next_id(self) -> int:
        """Return the next available integer ID."""
        return max((b.book_id for b in self.books), default=0) + 1

    # ------------------------------------------------------------------
    # Add
    # ------------------------------------------------------------------
    def add_book(self, title: str, author: str, year: int,
                 genre: str, read: bool) -> str:
        """
        Add a book after checking for duplicates (same title + author,
        case-insensitive).
        Returns 'DUPLICATE' if a match exists, 'OK' on success.
        """
        for b in self.books:
            if (b.title.lower()  == title.lower() and
                    b.author.lower() == author.lower()):
                return 'DUPLICATE'
        new_book = Book(self._next_id(), title, author, year, genre, read)
        self.books.append(new_book)
        self.repo.save(self.books)
        return 'OK'

    # ------------------------------------------------------------------
    # Retrieve
    # ------------------------------------------------------------------
    def get_book_by_title(self, title: str):
        """Return the first Book whose title matches (case-insensitive), or None."""
        for b in self.books:
            if b.title.lower() == title.lower():
                return b
        return None

    # ------------------------------------------------------------------
    # Delete
    # ------------------------------------------------------------------
    def delete_book(self, book: Book) -> None:
        """Remove the given Book object and persist."""
        self.books.remove(book)
        self.repo.save(self.books)

    # ------------------------------------------------------------------
    # Search  (bug fixed: As-Is always searched both fields regardless of choice)
    # ------------------------------------------------------------------
    def search_books(self, search_type: str, term: str) -> list:
        """
        search_type: '1' = title only, '2' = author only, '3' = both.
        """
        t = term.lower()
        if search_type == '1':
            return [b for b in self.books if t in b.title.lower()]
        elif search_type == '2':
            return [b for b in self.books if t in b.author.lower()]
        else:
            return [b for b in self.books
                    if t in b.title.lower() or t in b.author.lower()]

    # ------------------------------------------------------------------
    # Update  (only updates fields that are explicitly provided)
    # ------------------------------------------------------------------
    def update_book(self, book: Book,
                    title=None, author=None,
                    year=None, genre=None, read=None) -> None:
        """Update only the supplied fields; persist immediately."""
        if title  is not None: book.title  = title
        if author is not None: book.author = author
        if year   is not None: book.year   = year
        if genre  is not None: book.genre  = genre
        if read   is not None: book.read   = read
        self.repo.save(self.books)

    # ------------------------------------------------------------------
    # Sort & Filter  (new features not present in As-Is)
    # ------------------------------------------------------------------
    def get_sorted(self, key: str = 'title', reverse: bool = False) -> list:
        """Return the book list sorted by title / author / year / genre."""
        key_map = {
            'title':  lambda b: b.title.lower(),
            'author': lambda b: b.author.lower(),
            'year':   lambda b: b.year,
            'genre':  lambda b: b.genre.lower(),
        }
        return sorted(self.books,
                      key=key_map.get(key, key_map['title']),
                      reverse=reverse)

    def get_filtered(self, read_status: bool) -> list:
        """Return only books whose read flag matches read_status."""
        return [b for b in self.books if b.read == read_status]

    # ------------------------------------------------------------------
    # Statistics  (enhanced from As-Is single-percentage output)
    # ------------------------------------------------------------------
    def get_statistics(self) -> dict:
        total    = len(self.books)
        read_cnt = sum(1 for b in self.books if b.read)
        genres: dict = {}
        for b in self.books:
            genres[b.genre] = genres.get(b.genre, 0) + 1
        return {
            'total':    total,
            'read':     read_cnt,
            'unread':   total - read_cnt,
            'pct_read': round((read_cnt / total * 100), 1) if total else 0.0,
            'genres':   genres,
        }
