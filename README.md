# Contact Management System
**Week 3 Project — Functions & Dictionaries**

A comprehensive command-line contact manager built in Python, demonstrating functions, dictionaries, file I/O, input validation, and string methods.

---

## Features

| Feature | Details |
|---|---|
| Add contacts | Name, phone, email, address, group with full validation |
| Search by name | Partial, case-insensitive matching |
| Search by phone | Digit-based matching across formats |
| Update contacts | Change any field; timestamp auto-updates |
| Delete contacts | Confirmation prompt before removal |
| View all | Sorted, formatted display |
| Save / Load | Auto-saved to `contacts_data.json`; loaded on startup |
| Backup | Previous save backed up as `.bak` on each write |
| Export to CSV | One-click export to `contacts_export.csv` |
| Statistics | Totals by group, recently updated count |

---

## Project Structure

```
week3-contact-manager/
├── contacts_manager.py   ← Main program
├── test_contacts.py      ← Unit tests (25 tests, all passing)
├── contacts_data.json    ← Auto-created on first save
├── README.md
├── requirements.txt
└── .gitignore
```

---

## How to Run

```bash
# Navigate to project folder
cd week3-contact-manager

# Run the program
python contacts_manager.py

# Run tests
python test_contacts.py
```

No external libraries needed — only Python standard library (`json`, `re`, `csv`, `datetime`).

---

## Data Structure

```python
contacts = {
    "John Doe": {
        "phone":      "12345678900",      # digits only, 10–15 chars
        "email":      "john@example.com", # None if not provided
        "address":    "123 Main St",      # None if not provided
        "group":      "Friends",          # Friends / Work / Family / Other
        "created_at": "2025-01-15T10:30:00",
        "updated_at": "2025-01-15T10:30:00"
    }
}
```

---

## Sample Session

```
==================================================
      CONTACT MANAGEMENT SYSTEM
==================================================
✅ No existing contacts file found. Starting fresh.

==============================
          MAIN MENU
==============================
1. Add New Contact
2. Search Contact (by name)
3. Search Contact (by phone)
4. Update Contact
5. Delete Contact
6. View All Contacts
7. Export to CSV
8. View Statistics
9. Exit
==============================
Enter your choice (1-9): 1

--- ADD NEW CONTACT ---
Enter contact name: John Doe
Enter phone number: +1 (234) 567-8900
Enter email (optional — press Enter to skip): john@example.com
Enter address (optional): 123 Main Street
Groups: Friends / Work / Family / Other
Enter group: Friends
✅ Contact 'John Doe' added successfully!
✅ Contacts saved to contacts_data.json
```

---

## What I Learned

- **Functions** — Breaking logic into single-responsibility blocks (`add_contact`, `validate_phone`, `save_to_file`, etc.)
- **Dictionaries** — Nested key-value structures for rich contact records
- **String methods** — `.strip()`, `.lower()`, `.title()`, `re.sub()` for cleaning and formatting input
- **File I/O** — Reading/writing JSON with error handling; automatic backup on save
- **Input validation** — Regex for phone and email; loop-until-valid pattern
- **Error handling** — `try/except` for missing or corrupted files; graceful fallbacks
- **`datetime` module** — Timestamping records and computing recency for statistics

---

## Challenges & Solutions

**Duplicate contact names** — Detected on add; user is offered the option to update the existing record instead.

**Phone number formats** — Regex strips all non-digits, then validates length (10–15 digits). Accepts `+1 (234) 567-8900`, `09876543210`, `+447911123456`, etc.

**Partial search** — Used dictionary comprehension with `.lower()` on both the query and the key for case-insensitive partial matching.

**Data persistence** — Used `json.dump` / `json.load` with `try/except` for `FileNotFoundError` and `json.JSONDecodeError`. A `.bak` file is written before each save as a safety net.

---

## Requirements

```
# requirements.txt
# No external dependencies — standard library only
```
