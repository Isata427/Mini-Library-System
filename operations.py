

# ===== DATA STRUCTURES =====
books = {}  # Dictionary: ISBN -> book details
members = []  # List of dictionaries for members
genres = ("Fiction", "Non-Fiction", "Sci-Fi", "Mystery", "Biography")  # Tuple


# ===== BOOK OPERATIONS =====

def add_book(isbn, title, author, genre, total_copies):
    """
    Add a new book to the library
    - ISBN must be unique
    - Genre must be valid
    """
    if isbn in books:
        return False, "Error: Book with this ISBN already exists!"

    if genre not in genres:
        return False, f"Error: Invalid genre. Must be one of: {genres}"

    books[isbn] = {
        "title": title,
        "author": author,
        "genre": genre,
        "total_copies": total_copies
    }
    return True, f"Book '{title}' added successfully!"


def search_books(query):
    """
    Search books by title or author (case-insensitive)
    """
    results = []
    query = query.lower()

    for isbn, book in books.items():
        if (query in book["title"].lower() or
                query in book["author"].lower()):
            results.append({
                "isbn": isbn,
                **book
            })

    return results


def update_book(isbn, title=None, author=None, genre=None, total_copies=None):
    """
    Update book details
    """
    if isbn not in books:
        return False, "Error: Book not found!"

    if genre and genre not in genres:
        return False, f"Error: Invalid genre. Must be one of: {genres}"

    book = books[isbn]
    if title: book["title"] = title
    if author: book["author"] = author
    if genre: book["genre"] = genre
    if total_copies: book["total_copies"] = total_copies

    return True, "Book updated successfully!"


def delete_book(isbn):
    """
    Delete a book only if no copies are currently borrowed
    """
    if isbn not in books:
        return False, "Error: Book not found!"

    # Check if any member has borrowed this book
    for member in members:
        if isbn in member["borrowed_books"]:
            return False, "Error: Cannot delete book - copies are currently borrowed!"

    book_title = books[isbn]["title"]
    del books[isbn]
    return True, f"Book '{book_title}' deleted successfully!"


# ===== MEMBER OPERATIONS =====

def add_member(member_id, name, email):
    """
    Add a new member
    - Member ID must be unique
    """
    # Check if member ID already exists
    for member in members:
        if member["member_id"] == member_id:
            return False, "Error: Member ID already exists!"

    members.append({
        "member_id": member_id,
        "name": name,
        "email": email,
        "borrowed_books": []  # List of ISBNs
    })
    return True, f"Member '{name}' added successfully!"


def update_member(member_id, name=None, email=None):
    """
    Update member details
    """
    member = find_member_by_id(member_id)
    if not member:
        return False, "Error: Member not found!"

    if name: member["name"] = name
    if email: member["email"] = email

    return True, "Member updated successfully!"


def delete_member(member_id):
    """
    Delete a member only if they have no borrowed books
    """
    member = find_member_by_id(member_id)
    if not member:
        return False, "Error: Member not found!"

    if len(member["borrowed_books"]) > 0:
        return False, "Error: Cannot delete member - they have borrowed books!"

    member_name = member["name"]
    members.remove(member)
    return True, f"Member '{member_name}' deleted successfully!"


# ===== BORROW/RETURN OPERATIONS =====

def borrow_book(member_id, isbn):
    """
    Allow a member to borrow a book
    - Member can borrow max 3 books
    - Book must be available
    """
    member = find_member_by_id(member_id)
    if not member:
        return False, "Error: Member not found!"

    if isbn not in books:
        return False, "Error: Book not found!"

    # Check member hasn't reached borrowing limit
    if len(member["borrowed_books"]) >= 3:
        return False, "Error: Member has reached borrowing limit (3 books)!"

    # Check if member already has this book
    if isbn in member["borrowed_books"]:
        return False, "Error: Member has already borrowed this book!"

    # Check book availability
    borrowed_count = count_borrowed_copies(isbn)
    if borrowed_count >= books[isbn]["total_copies"]:
        return False, "Error: No copies of this book available!"

    # All checks passed - borrow the book
    member["borrowed_books"].append(isbn)
    return True, f"Book '{books[isbn]['title']}' borrowed successfully!"


def return_book(member_id, isbn):
    """
    Return a borrowed book
    """
    member = find_member_by_id(member_id)
    if not member:
        return False, "Error: Member not found!"

    if isbn not in member["borrowed_books"]:
        return False, "Error: This book is not borrowed by this member!"

    member["borrowed_books"].remove(isbn)
    return True, f"Book '{books[isbn]['title']}' returned successfully!"


# ===== HELPER FUNCTIONS =====

def find_member_by_id(member_id):
    """Find member by ID"""
    for member in members:
        if member["member_id"] == member_id:
            return member
    return None


def count_borrowed_copies(isbn):
    """Count how many copies of a book are currently borrowed"""
    count = 0
    for member in members:
        if isbn in member["borrowed_books"]:
            count += 1
    return count


def get_library_status():
    """Get current library status"""
    return {
        "total_books": len(books),
        "total_members": len(members),
        "genres": genres
    }