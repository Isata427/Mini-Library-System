"""
Unit Tests for Mini Library Management System
Using assert statements as required
"""

from operations import *


def setup_test_environment():
    """Reset data structures for testing"""
    global books, members
    books.clear()
    members.clear()

    # Add test data
    add_book("TEST-001", "Test Book 1", "Author One", "Fiction", 2)
    add_book("TEST-002", "Test Book 2", "Author Two", "Sci-Fi", 1)
    add_member("T001", "Test Member One", "test1@email.com")
    add_member("T002", "Test Member Two", "test2@email.com")


def test_add_book():
    """Test adding books with validation"""
    setup_test_environment()

    # Test 1: Add valid book
    success, message = add_book("TEST-003", "New Book", "New Author", "Mystery", 3)
    assert success == True, "Should add valid book"
    assert "TEST-003" in books, "Book should be in dictionary"

    # Test 2: Reject duplicate ISBN
    success, message = add_book("TEST-001", "Duplicate", "Author", "Fiction", 1)
    assert success == False, "Should reject duplicate ISBN"
    assert "already exists" in message

    # Test 3: Reject invalid genre
    success, message = add_book("TEST-004", "Invalid Genre", "Author", "Invalid", 1)
    assert success == False, "Should reject invalid genre"
    assert "Invalid genre" in message

    print("✅ test_add_book: PASSED")


def test_borrow_limits():
    """Test borrowing limits and availability"""
    setup_test_environment()

    # Test 1: Member can borrow up to 3 books
    borrow_book("T001", "TEST-001")  # First book
    borrow_book("T001", "TEST-002")  # Second book

    # Add more test books for borrowing
    add_book("TEST-003", "Book Three", "Author Three", "Fiction", 1)
    add_book("TEST-004", "Book Four", "Author Four", "Fiction", 1)

    # Borrow third book (should work)
    success, message = borrow_book("T001", "TEST-003")
    assert success == True, "Should allow third book"

    # Try to borrow fourth book (should fail)
    success, message = borrow_book("T001", "TEST-004")
    assert success == False, "Should reject fourth book"
    assert "borrowing limit" in message

    print("✅ test_borrow_limits: PASSED")


def test_book_availability():
    """Test book availability checks"""
    setup_test_environment()

    # Test: Borrow all copies of a book
    borrow_book("T001", "TEST-002")  # Only 1 copy available

    # Try to borrow same book (should fail)
    success, message = borrow_book("T002", "TEST-002")
    assert success == False, "Should reject when no copies available"
    assert "no copies" in message or "available" in message

    print("✅ test_book_availability: PASSED")


def test_member_operations():
    """Test member CRUD operations"""
    setup_test_environment()

    # Test 1: Add member with unique ID
    success, message = add_member("T003", "New Member", "new@email.com")
    assert success == True, "Should add member with unique ID"

    # Test 2: Reject duplicate member ID
    success, message = add_member("T001", "Duplicate", "dup@email.com")
    assert success == False, "Should reject duplicate member ID"

    # Test 3: Delete member without borrowed books
    success, message = delete_member("T003")
    assert success == True, "Should delete member with no borrowed books"

    # Test 4: Prevent deletion of member with borrowed books
    borrow_book("T001", "TEST-001")
    success, message = delete_member("T001")
    assert success == False, "Should prevent deletion with borrowed books"
    assert "borrowed books" in message or "cannot delete" in message

    print("✅ test_member_operations: PASSED")


def test_search_functionality():
    """Test book search functionality"""
    setup_test_environment()

    # Test search by title
    results = search_books("Test Book")
    assert len(results) >= 1, "Should find books by title"

    # Test search by author
    results = search_books("Author One")
    assert len(results) >= 1, "Should find books by author"

    # Test case insensitive search
    results = search_books("test book")
    assert len(results) >= 1, "Search should be case insensitive"

    print("✅ test_search_functionality: PASSED")


def test_return_book_functionality():
    """Test returning borrowed books"""
    setup_test_environment()

    # Borrow a book first
    borrow_book("T001", "TEST-001")

    # Verify member has the book
    member = find_member_by_id("T001")
    assert "TEST-001" in member["borrowed_books"], "Member should have borrowed book"

    # Return the book
    success, message = return_book("T001", "TEST-001")
    assert success == True, "Should return book successfully"

    # Verify book is removed from borrowed list
    member = find_member_by_id("T001")
    assert "TEST-001" not in member["borrowed_books"], "Book should be removed after return"

    print("✅ test_return_book_functionality: PASSED")


def run_all_tests():
    """Run all test cases"""
    print("🧪 RUNNING ALL TESTS")
    print("=" * 50)

    test_add_book()
    test_borrow_limits()
    test_book_availability()
    test_member_operations()
    test_search_functionality()
    test_return_book_functionality()

    print("=" * 50)
    print("🎉 ALL TESTS PASSED! - 6/6 tests successful")


if __name__ == "__main__":
    run_all_tests()