# views/cli_view.py  --  Presentation Layer (CLI Interface)
# Personal Library Manager v2.0  |  To-Be System

from utils.validators import (validate_non_empty, validate_year,
                               validate_read_status, prompt_validated)

SEP        = '-' * 68
BOX_BORDER = '+' + '-' * 52 + '+'


class CLIView:
    """
    Handles all terminal input and output.
    Contains NO business logic — only collects input and displays results.
    """

    # ------------------------------------------------------------------
    # Main menu
    # ------------------------------------------------------------------
    def show_main_menu(self) -> str:
        print(f'\n{BOX_BORDER}')
        print('|  Personal Library Manager  v2.0                   |')
        print(BOX_BORDER)
        print('|  [1] Add New Book                                  |')
        print('|  [2] Remove Book                                   |')
        print('|  [3] Search Books  (Title / Author / Both)         |')
        print('|  [4] Update Book Details                           |')
        print('|  [5] View All Books  [Sort] [Filter]               |')
        print('|  [6] Reading Statistics                            |')
        print('|  [7] Exit                                          |')
        print(BOX_BORDER)
        return input('  Select option (1-7): ').strip()

    # ------------------------------------------------------------------
    # Input forms  (with inline validation via prompt_validated)
    # ------------------------------------------------------------------
    def get_new_book_input(self) -> dict:
        print('\n--- Add New Book ---')
        title  = prompt_validated('  Title   : ', validate_non_empty, 'Title')
        author = prompt_validated('  Author  : ', validate_non_empty, 'Author')
        year   = prompt_validated('  Year    : ', validate_year)
        genre  = input('  Genre   : (press Enter for Unknown) ').strip() or 'Unknown'
        read   = prompt_validated('  Read?   : (yes/no) ', validate_read_status)
        return {'title': title, 'author': author,
                'year': year, 'genre': genre, 'read': read}

    def get_search_input(self) -> tuple:
        print('\n  Search by:  [1] Title   [2] Author   [3] Both')
        stype = input('  Choice: ').strip()
        if stype not in ('1', '2', '3'):
            stype = '3'
        term = input('  Search term: ').strip()
        return stype, term

    def confirm(self, message: str) -> bool:
        """Show a yes/no confirmation prompt; return True if user enters 'yes'."""
        return input(f'  {message} (yes/no): ').strip().lower() == 'yes'

    def get_sort_preference(self) -> str:
        print('  Sort by: [1] Title  [2] Author  [3] Year  [4] Genre')
        choice = input('  Choice (default=1): ').strip()
        return {'1': 'title', '2': 'author',
                '3': 'year',  '4': 'genre'}.get(choice, 'title')

    # ------------------------------------------------------------------
    # Display
    # ------------------------------------------------------------------
    def display_books(self, books: list) -> None:
        if not books:
            print('  No books to display.')
            return
        print(f'\n{SEP}')
        print(f"  {'ID':<4} {'Title':<26} {'Author':<18} {'Year':<6} Status")
        print(SEP)
        for b in books:
            status = '\u2713 Read  ' if b.read else '\u25CB Unread'
            title_col  = b.title[:25].ljust(26)
            author_col = b.author[:17].ljust(18)
            print(f'  {b.book_id:<4} {title_col} {author_col} {b.year:<6} {status}')
        print(SEP)

    def display_statistics(self, stats: dict) -> None:
        print(f'\n{SEP}')
        print('  Reading Statistics')
        print(SEP)
        print(f"  Total Books : {stats['total']}")
        print(f"  Read        : {stats['read']}  ({stats['pct_read']}%)")
        print(f"  Unread      : {stats['unread']}")
        if stats['genres']:
            print('\n  Genre Breakdown:')
            for genre, count in sorted(stats['genres'].items()):
                print(f'    {genre:<22} {count} book(s)')
        print(SEP)

    def show_message(self, msg: str) -> None:
        print(f'  >> {msg}')
