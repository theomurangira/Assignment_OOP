import pytest
from library import Media, Book, Library

def test_book_inheritance():
    b = Book("1984", "123", "George Orwell")
    assert b.title == "1984"
    assert b.is_available is True

def test_book_string_representation():
    b = Book("The Hobbit", "978", "J.R.R. Tolkien")
    assert str(b) == "The Hobbit by J.R.R. Tolkien (ID: 978)"

def test_check_out_return():
    m = Media("Interstellar", "DVD-001")
    m.check_out()
    assert m.is_available is False
    m.return_item()
    assert m.is_available is True

def test_library_management():
    lib = Library()
    b1 = Book("Python Crash Course", "P1", "Eric Matthes")
    b2 = Book("Clean Code", "P2", "Robert Martin")
    
    lib.add_item(b1)
    lib.add_item(b2)
    
    assert len(lib.items) == 2
    assert lib.find_by_id("P1").title == "Python Crash Course"
    
    b1.check_out()
    available = lib.get_available_items()
    assert len(available) == 1
    assert available[0].identifier == "P2"