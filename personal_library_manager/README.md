# Personal Library Manager v2.0 — To-Be (After) System
## Software Re-Engineering Project | SMIU | 2025-26

---

## How to Run in VS Code

1. **Open the folder** in VS Code:
   ```
   File → Open Folder → select `personal_library_manager/`
   ```

2. **No dependencies required** — uses Python standard library only.
   Requires Python 3.8+.

3. **Run the app:**
   - Open the integrated terminal: `` Ctrl+` ``
   - Execute:
     ```bash
     python main.py
     ```

4. **Data is saved automatically** in `data/books_data.json`
   A backup is created at `data/books_backup.json` on every write.

---

## Project Structure

```
personal_library_manager/
├── main.py                          # Entry point — run this
├── models/
│   └── book.py                      # Book data class (Model Layer)
├── utils/
│   └── validators.py                # Input validation helpers
├── storage/
│   └── json_repository.py           # JSON file read/write (Data Layer)
├── controllers/
│   └── library_controller.py        # Business logic (Controller Layer)
├── views/
│   └── cli_view.py                  # Terminal UI (View Layer)
└── data/                            # Auto-created on first run
    ├── books_data.json
    └── books_backup.json
```

---

## Architecture: Layered MVC

| Layer       | File                          | Responsibility                          |
|-------------|-------------------------------|-----------------------------------------|
| Model       | models/book.py                | Book data class, serialization          |
| View        | views/cli_view.py             | All terminal I/O, no business logic     |
| Controller  | controllers/library_controller.py | CRUD, search, sort, filter, stats   |
| Storage     | storage/json_repository.py    | JSON persistence + backup               |
| Utilities   | utils/validators.py           | Reusable input validation functions     |

---

## Features (improvements over As-Is)

| Feature                  | As-Is (Before)        | To-Be (After)              |
|--------------------------|-----------------------|----------------------------|
| Input validation         | None                  | Full — all fields checked  |
| Year type                | Stored as string      | Stored as integer          |
| Duplicate detection      | None                  | Title + Author check       |
| Delete confirmation      | Immediate, no prompt  | Confirmation dialog        |
| Search logic             | Always searches both  | Respects user choice       |
| Data backup              | None                  | Auto-backup on every save  |
| Sorting                  | None                  | By title/author/year/genre |
| Filtering                | None                  | Read / Unread filter       |
| Statistics               | Single percentage     | Full breakdown + genres    |
| Architecture             | Monolithic 1 class    | Layered MVC 6 files        |
