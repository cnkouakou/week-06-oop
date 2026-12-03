import pytest

from library import Book, Library, Member


def make_library():
    lib = Library()
    lib.add_book(Book("Dune", "Frank Herbert"))
    lib.add_book(Book("Dune Messiah", "Frank Herbert"))
    lib.add_book(Book("The Hobbit", "J.R.R. Tolkien"))
    return lib


def test_book_starts_available():
    book = Book("Dune", "Frank Herbert")
    assert book.title == "Dune"
    assert book.author == "Frank Herbert"
    assert book.is_available is True


def test_member_starts_with_nothing_borrowed():
    member = Member("Ada")
    assert member.name == "Ada"
    assert member.borrowed == []


def test_search_matches_title_case_insensitively():
    lib = make_library()
    results = lib.search("dune")
    assert {book.title for book in results} == {"Dune", "Dune Messiah"}


def test_search_matches_author_case_insensitively():
    lib = make_library()
    results = lib.search("TOLKIEN")
    assert [book.title for book in results] == ["The Hobbit"]


def test_search_with_no_match_returns_empty_list():
    lib = make_library()
    assert lib.search("Asimov") == []


def test_checkout_then_return_book():
    lib = make_library()
    ada = Member("Ada")
    lib.register_member(ada)

    book = lib.checkout(ada, "Dune")
    assert book.title == "Dune"
    assert book.is_available is False
    assert ada.borrowed == [book]

    lib.return_book(ada, "Dune")
    assert book.is_available is True
    assert ada.borrowed == []


def test_checkout_unknown_title_raises():
    lib = make_library()
    with pytest.raises(ValueError):
        lib.checkout(Member("Ada"), "The Silmarillion")


def test_checkout_already_checked_out_raises():
    lib = make_library()
    ada, grace = Member("Ada"), Member("Grace")
    lib.checkout(ada, "Dune")
    with pytest.raises(ValueError):
        lib.checkout(grace, "Dune")


def test_return_book_the_member_does_not_have_raises():
    lib = make_library()
    with pytest.raises(ValueError):
        lib.return_book(Member("Ada"), "Dune")
