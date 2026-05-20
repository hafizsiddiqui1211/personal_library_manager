# main.py  --  Application Entry Point
# Personal Library Manager v2.0  |  To-Be (After) System
#
# Run from the project root:
#   python main.py
#
# Folder structure:
#   personal_library_manager/
#   ├── main.py
#   ├── models/
#   │   └── book.py
#   ├── utils/
#   │   └── validators.py
#   ├── storage/
#   │   └── json_repository.py
#   ├── controllers/
#   │   └── library_controller.py
#   ├── views/
#   │   └── cli_view.py
#   └── data/                   <-- created automatically on first run
#       ├── books_data.json
#       └── books_backup.json

from controllers.library_controller import LibraryController
from storage.json_repository import JsonRepository
from views.cli_view import CLIView
from models.book import Book


def run():
    repo       = JsonRepository()
    controller = LibraryController(repo)
    view       = CLIView()

    while True:
        choice = view.show_main_menu()

        # ── [1] Add Book ─────────────────────────────────────────────
        if choice == '1':
            data   = view.get_new_book_input()
            result = controller.add_book(**data)
            if result == 'DUPLICATE':
                view.show_message(f'"{data["title"]}" already exists in library.')
                if view.confirm('Add anyway (different edition)?'):
                    controller.books.append(
                        Book(controller._next_id(), **data))
                    repo.save(controller.books)
                    view.show_message('Book added.')
            else:
                view.show_message('Book added successfully!')

        # ── [2] Remove Book ──────────────────────────────────────────
        elif choice == '2':
            title = input('  Enter book title to remove: ').strip()
            book  = controller.get_book_by_title(title)
            if not book:
                view.show_message(f'"{title}" not found.')
            else:
                view.display_books([book])
                if view.confirm('Confirm deletion?'):
                    controller.delete_book(book)
                    view.show_message('Book deleted.')
                else:
                    view.show_message('Deletion cancelled.')

        # ── [3] Search ───────────────────────────────────────────────
        elif choice == '3':
            stype, term = view.get_search_input()
            results = controller.search_books(stype, term)
            view.display_books(results)
            if not results:
                view.show_message('No matching books found.')

        # ── [4] Update Book ──────────────────────────────────────────
        elif choice == '4':
            title = input('  Enter title of book to update: ').strip()
            book  = controller.get_book_by_title(title)
            if not book:
                view.show_message(f'"{title}" not found.')
            else:
                print(f'  Current: {book}')
                new_title  = input(f'  New title  [{book.title}]: ').strip() or None
                new_author = input(f'  New author [{book.author}]: ').strip() or None
                year_in    = input(f'  New year   [{book.year}]: ').strip()
                new_year   = int(year_in) if year_in.isdigit() else None
                new_genre  = input(f'  New genre  [{book.genre}]: ').strip() or None
                read_in    = input('  Read? (yes/no/skip): ').strip().lower()
                new_read   = (read_in == 'yes') if read_in in ('yes', 'no') else None
                controller.update_book(book, new_title, new_author,
                                       new_year, new_genre, new_read)
                view.show_message('Book updated.')

        # ── [5] View All Books ───────────────────────────────────────
        elif choice == '5':
            print('  Filter:  [1] All   [2] Read only   [3] Unread only')
            filt = input('  Choice: ').strip()
            if filt == '2':
                books = controller.get_filtered(True)
            elif filt == '3':
                books = controller.get_filtered(False)
            else:
                sort_key = view.get_sort_preference()
                books    = controller.get_sorted(sort_key)
            view.display_books(books)

        # ── [6] Reading Statistics ───────────────────────────────────
        elif choice == '6':
            view.display_statistics(controller.get_statistics())

        # ── [7] Exit ─────────────────────────────────────────────────
        elif choice == '7':
            view.show_message('Goodbye!')
            break

        else:
            view.show_message('Invalid choice. Please enter 1-7.')


if __name__ == '__main__':
    run()
