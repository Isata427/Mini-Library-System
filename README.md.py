Mini Library Management System
📚 Project Overview
A Python-based Library Management System developed for PROG211 - Object-Oriented Programming 1 at Limkokwing University. This system allows efficient management of books, members, and borrowing operations using Python's core data structures.

🚀 Features
📖 Book Management
✅ Add new books with unique ISBN validation

✅ Search books by title or author (case-insensitive)

✅ Update book details and available copies

✅ Delete books (only if not currently borrowed)

👥 Member Management
✅ Register new members with unique ID validation

✅ Update member information

✅ Delete members (only if no borrowed books)

🔄 Borrowing System
✅ Borrow books (max 3 books per member)

✅ Return borrowed books

✅ Automatic availability tracking

✅ Validation for borrowing limits

🛡️ Data Validation
✅ ISBN uniqueness enforcement

✅ Genre validation against fixed tuple

✅ Borrowing limit enforcement

✅ Prevent deletion of borrowed items

🏗️ System Architecture
Data Structures Used:
Dictionary → Books storage (ISBN as key)

List of Dictionaries → Members storage

Tuple → Fixed genre categories

Core Components:
operations.py - All main functions and data structures

demo.py - Complete system demonstration

tests.py - Unit tests with assert statements

⚡ Quick Start
Prerequisites
Python 3.6 or higher

No external libraries required

Running the System
Clone or download the project files

Run the demo to see the system in action:

bash
python demo.py
Run tests to verify functionality:

bash
python tests.py
Use in your own code:

python
from operations import *

# Add a book
add_book("978-0134685991", "Effective Java", "Joshua Bloch", "Non-Fiction", 5)

# Add a member
add_member("M100", "John Doe", "john@email.com")

# Search books
results = search_books("java")

# Borrow a book
borrow_book("M100", "978-0134685991")
📁 Project Structure
text
LibraryManagementSystem/
│
├── operations.py          # Core functions and data structures
├── demo.py               # Complete system demonstration
├── tests.py              # Unit tests (5+ test cases)
├── README.md             # This file - project documentation
├── UML_Diagram.png       # System architecture diagram
└── DesignRationale.pdf   # Design decisions explanation
🎯 Key Functions
Book Operations
add_book(isbn, title, author, genre, total_copies)

search_books(query)

update_book(isbn, **updates)

delete_book(isbn)

Member Operations
add_member(member_id, name, email)

update_member(member_id, **updates)

delete_member(member_id)

Borrowing Operations
borrow_book(member_id, isbn)

return_book(member_id, isbn)

Helper Functions
find_member_by_id(member_id)

count_borrowed_copies(isbn)

get_library_status()

🧪 Testing
The system includes comprehensive tests covering:

✅ Book addition and validation

✅ Member management

✅ Borrowing limits (max 3 books)

✅ Book availability checks

✅ Search functionality

Run tests:

bash
python tests.py
Expected output:

text
🧪 RUNNING ALL TESTS
==================================================
✅ test_add_book: PASSED
✅ test_borrow_limits: PASSED
✅ test_book_availability: PASSED
✅ test_member_operations: PASSED
✅ test_search_functionality: PASSED
✅ test_return_book_functionality: PASSED
==================================================
🎉 ALL TESTS PASSED! - 6/6 tests successful
📊 Sample Demo Output
When running demo.py, you'll see:

text
🚀 MINI LIBRARY MANAGEMENT SYSTEM DEMO
==================================================
📚 1. ADDING ICT BOOKS
------------------------------
👥 2. ADDING MEMBERS (Sierra Leone Names)
------------------------------
🔍 3. SEARCHING ICT BOOKS
------------------------------
📖 4. BORROWING BOOKS
------------------------------
⚠️  5. TESTING BORROWING LIMIT
------------------------------
↩️  6. RETURNING A BOOK
------------------------------
📊 8. LIBRARY STATUS
------------------------------
🇸🇪 Sierra Leonean students are now enjoying ICT books! 📚
🎓 Assignment Requirements Met
Requirement	Status
Dictionary for books	✅ Implemented
List of dictionaries for members	✅ Implemented
Tuple for genres	✅ Implemented
CRUD operations	✅ Fully functional
Borrow/return system	✅ With validation
5+ unit tests	✅ 6 comprehensive tests
UML diagram	✅ Included
Design rationale	✅ Documented


👨‍💻 Developer Information
Student: MOMOH KANU
Student ID: [905005349]
Course: PROG211 - Object-Oriented Programming 1
University: Limkokwing University, Sierra Leone
Examiner: Amadus Coker
Submission Date: [21/10/2025]

📄 Documentation
UML Diagram: UML_Diagram.png - System architecture overview

Design Rationale: DesignRationale.pdf - Detailed explanation of design choices

Source Code: Well-commented and organized for easy understanding

🔧 Technical Details
Language: Python 3.x

Data Structures: Dictionary, List, Tuple

Validation: Comprehensive input and business rule validation

Error Handling: Consistent return patterns (success, message)

Testing: Assert-based unit tests

📞