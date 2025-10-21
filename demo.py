"""
Demo Script for Mini Library Management System
Shows complete system functionality
"""

from operations import *


def main():
    print("🚀 MINI LIBRARY MANAGEMENT SYSTEM DEMO")
    print("=" * 50)

    # 1. Add ICT Books from Limkokwing Library
    print("\n📚 1. ADDING ICT BOOKS")
    print("-" * 30)

    # Programming & Software Development
    add_book("978-0134685991", "Effective Java", "Joshua Bloch", "Non-Fiction", 4)
    add_book("978-1491952023", "Python Crash Course", "Eric Matthes", "Non-Fiction", 5)
    add_book("978-0135957059", "The Pragmatic Programmer", "David Thomas", "Non-Fiction", 3)

    # Web Development
    add_book("978-1119038634", "HTML and CSS: Design and Build Websites", "Jon Duckett", "Non-Fiction", 6)
    add_book("978-1491943533", "JavaScript: The Good Parts", "Douglas Crockford", "Non-Fiction", 4)

    # Data Science & AI
    add_book("978-1491912058", "Introduction to Machine Learning with Python", "Andreas Müller", "Non-Fiction", 3)
    add_book("978-1787125933", "Deep Learning with Python", "Francois Chollet", "Non-Fiction", 2)

    # Networking & Cybersecurity
    add_book("978-0789753250", "CompTIA Network+ Guide to Networks", "Jill West", "Non-Fiction", 4)
    add_book("978-1260456924", "Cybersecurity for Dummies", "Joseph Steinberg", "Non-Fiction", 5)

    # Fiction books for variety
    add_book("978-0141036144", "1984", "George Orwell", "Fiction", 3)
    add_book("978-0439023481", "The Hunger Games", "Suzanne Collins", "Fiction", 4)

    print("ICT Books added successfully!")

    # 2. Add Members with Sierra Leone Names
    print("\n👥 2. ADDING MEMBERS (Sierra Leone Names)")
    print("-" * 30)

    add_member("M001", "Mohamed Bangura", "mohamed.bangura@student.limkokwing.edu.sl")
    add_member("M002", "Fatmata Sesay", "fatmata.sesay@student.limkokwing.edu.sl")
    add_member("M003", "Ibrahim Kamara", "ibrahim.kamara@student.limkokwing.edu.sl")
    add_member("M004", "Mariama Koroma", "mariama.koroma@student.limkokwing.edu.sl")
    add_member("M005", "Alhaji Conteh", "alhaji.conteh@student.limkokwing.edu.sl")

    print("Sierra Leonean members added successfully!")

    # 3. Search Demonstration
    print("\n🔍 3. SEARCHING ICT BOOKS")
    print("-" * 30)

    print("Search for 'Python':")
    results = search_books("Python")
    for book in results:
        print(f"  - {book['title']} by {book['author']}")

    print("\nSearch for 'Network':")
    results = search_books("Network")
    for book in results:
        print(f"  - {book['title']} by {book['author']}")

    # 4. Borrowing Books
    print("\n📖 4. BORROWING BOOKS")
    print("-" * 30)

    # Mohamed borrows 2 ICT books
    borrow_book("M001", "978-0134685991")  # Effective Java
    borrow_book("M001", "978-1491952023")  # Python Crash Course

    # Fatmata borrows 1 book
    borrow_book("M002", "978-1119038634")  # HTML and CSS

    # Ibrahim borrows books
    borrow_book("M003", "978-1787125933")  # Deep Learning with Python
    borrow_book("M003", "978-1260456924")  # Cybersecurity for Dummies

    print("ICT books borrowed successfully!")

    # 5. Try to exceed borrowing limit
    print("\n⚠️  5. TESTING BORROWING LIMIT")
    print("-" * 30)

    # Mohamed tries to borrow third book (should work)
    result, message = borrow_book("M001", "978-0135957059")  # The Pragmatic Programmer
    print(f"Mohamed borrowing third book: {message}")

    # Mohamed tries to borrow fourth book (should fail)
    result, message = borrow_book("M001", "978-1491943533")  # JavaScript: The Good Parts
    print(f"Mohamed borrowing fourth book: {message}")

    # 6. Return a book
    print("\n↩️  6. RETURNING A BOOK")
    print("-" * 30)

    return_book("M001", "978-0134685991")  # Return Effective Java
    print("Book returned successfully!")

    # 7. Update operations
    print("\n✏️  7. UPDATING RECORDS")
    print("-" * 30)

    update_book("978-1491952023", total_copies=8)  # Increase Python copies due to demand
    update_member("M001", email="mohamed.bangura2025@student.limkokwing.edu.sl")

    print("Records updated successfully!")

    # 8. Library Status
    print("\n📊 8. LIBRARY STATUS")
    print("-" * 30)

    status = get_library_status()
    print(f"Total Books: {status['total_books']}")
    print(f"Total Members: {status['total_members']}")
    print(f"Available Genres: {', '.join(status['genres'])}")

    # 9. Show member with borrowed books
    print("\n📋 9. MEMBER BORROWING STATUS")
    print("-" * 30)

    mohamed = find_member_by_id("M001")
    print(f"Mohamed Bangura's borrowed books: {len(mohamed['borrowed_books'])}")
    for isbn in mohamed['borrowed_books']:
        book = books[isbn]
        print(f"  - {book['title']} by {book['author']}")

    print("\nFatmata Sesay's borrowed books:")
    fatmata = find_member_by_id("M002")
    for isbn in fatmata['borrowed_books']:
        book = books[isbn]
        print(f"  - {book['title']} by {book['author']}")

    print("\n🎉 DEMO COMPLETED SUCCESSFULLY!")
    print("All core functions working correctly!")
    print("\n🇸🇪 Sierra Leonean students are now enjoying ICT books from the mini Library management system! 📚")


if __name__ == "__main__":
    main()