"""Week 6 deliverable: a small library system — Book, Member, Library."""


class Book:
    """A book in the catalogue.

    ``Book(title, author)`` — attributes ``title`` and ``author``,
    plus ``is_available``, which starts as True and becomes False
    while the book is checked out.
    """

    def __init__(self, title, author):
        raise NotImplementedError


class Member:
    """A library member.

    ``Member(name)`` — attributes ``name`` and ``borrowed``, the list
    of Book objects the member currently has checked out (initially
    empty).
    """

    def __init__(self, name):
        raise NotImplementedError


class Library:
    """The library: a catalogue of books and its members.

    - ``add_book(book)`` adds a Book to the catalogue.
    - ``register_member(member)`` registers a Member.
    - ``search(query)`` returns the list of books whose title or
      author contains ``query`` (case-insensitive), whether or not
      they are currently available.
    - ``checkout(member, title)`` lends the book with that exact
      title to the member: the book is marked unavailable and added
      to ``member.borrowed``, and the Book is returned. Raises
      ValueError if the title is unknown or the book is already
      checked out.
    - ``return_book(member, title)`` takes the book back: it is
      marked available and removed from ``member.borrowed``. Raises
      ValueError if the member does not have that book.
    """

    def __init__(self):
        raise NotImplementedError

    def add_book(self, book):
        raise NotImplementedError

    def register_member(self, member):
        raise NotImplementedError

    def search(self, query):
        raise NotImplementedError

    def checkout(self, member, title):
        raise NotImplementedError

    def return_book(self, member, title):
        raise NotImplementedError
