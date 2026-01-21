TRACEABILITY MATRIX

This document shows how each user requirement is linked to code
implementation, unit tests, and sprint releases.

--------------------------------------------------
SPRINT 1 – BOOK REGISTRATION
--------------------------------------------------

User Story:
US-1: As a librarian, I want to add books so that the library records
are maintained correctly.

| User Story | Feature | Code Reference | Test Case | Release |
|-----------|--------|---------------|----------|---------|
| US-1 | Add new book | add_book() | test_add_book_success | v0.1 |
| US-1 | Reject duplicate book ID | add_book() validation | test_duplicate_book_error | v0.1 |

--------------------------------------------------
SPRINT 2 – BORROW AND RETURN
--------------------------------------------------

User Stories:
US-2: As a librarian, I want to borrow a book so that its availability
status is updated.

US-3: As a librarian, I want to return a book so that it becomes
available again.

| User Story | Feature | Code Reference | Test Case | Release |
|-----------|--------|---------------|----------|---------|
| US-2 | Borrow book | borrow_book() | test_borrow_book | v0.2 |
| US-2 | Prevent double borrowing | borrow_book() validation | test_borrow_unavailable_book | v0.2 |
| US-3 | Return book | return_book() | test_return_book | v0.2 |

--------------------------------------------------
SPRINT 3 – LIBRARY REPORT
--------------------------------------------------

User Story:
US-4: As a librarian, I want to generate a report showing all books
and their current status.

| User Story | Feature | Code Reference | Test Case | Release |
|-----------|--------|---------------|----------|---------|
| US-4 | Generate library report | generate_report() | test_report_header | v0.3 |
| US-4 | Report includes book data | generate_report() | test_report_contains_book | v0.3 |

