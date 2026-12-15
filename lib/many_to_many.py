class Author:
    # Class attribute storing all Author instances (Single Source of Truth)
    all = []

    def __init__(self, name):
        self.name = name
        Author.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and len(value.strip()) > 0:
            self._name = value
        else:
            raise ValueError("Author name must be a non-empty string.")

    def contracts(self):
        """Return a list of all Contract instances associated with this author."""
        return [contract for contract in Contract.all if contract.author is self]

    def books(self):
        """Return a unique list of Book instances associated with this author via contracts."""
        return list({contract.book for contract in self.contracts()})

    def sign_contract(self, book, date, royalties):
        """Create and return a new Contract linking this author to a book."""
        return Contract(author=self, book=book, date=date, royalties=royalties)

    # Alias to support both singular (test suite) and plural (lab prompt) naming
    sign_contracts = sign_contract

    def total_royalties(self):
        """Calculate and return the sum of royalties across all of this author's contracts."""
        return sum(contract.royalties for contract in self.contracts())

    def __repr__(self):
        return f"<Author name='{self.name}'>"


class Book:
    # Class attribute storing all Book instances
    all = []

    def __init__(self, title):
        self.title = title
        Book.all.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if isinstance(value, str) and len(value.strip()) > 0:
            self._title = value
        else:
            raise ValueError("Book title must be a non-empty string.")

    def contracts(self):
        """Return a list of all Contract instances associated with this book."""
        return [contract for contract in Contract.all if contract.book is self]

    def authors(self):
        """Return a unique list of Author instances associated with this book via contracts."""
        return list({contract.author for contract in self.contracts()})

    def __repr__(self):
        return f"<Book title='{self.title}'>"


class Contract:
    # Class attribute storing all Contract instances (acts as the join table)
    all = []

    def __init__(self, author, book, date, royalties):
        # Assigning to properties triggers the setter validation automatically
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if isinstance(value, Author):
            self._author = value
        else:
            raise TypeError("author must be an instance of the Author class.")

    @property
    def book(self):
        return self._book

    @book.setter
    def book(self, value):
        if isinstance(value, Book):
            self._book = value
        else:
            raise TypeError("book must be an instance of the Book class.")

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
        if isinstance(value, str):
            self._date = value
        else:
            raise TypeError("date must be a string.")

    @property
    def royalties(self):
        return self._royalties

    @royalties.setter
    def royalties(self, value):
        # Exclude bool since bool is a subclass of int in Python
        if isinstance(value, int) and not isinstance(value, bool):
            self._royalties = value
        else:
            raise TypeError("royalties must be an integer.")

    @classmethod
    def contracts_by_date(cls, date):
        """Return a list of all Contract instances matching the given date string."""
        return [contract for contract in cls.all if contract.date == date]

    def __repr__(self):
        return (
            f"<Contract author='{self.author.name}' book='{self.book.title}' "
            f"date='{self.date}' royalties={self.royalties}>"
        )