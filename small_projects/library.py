from abc import ABC, abstractmethod
class Library(ABC):
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self._is_checked_out = False

    @property
    def is_checked_out(self):
        return self._is_checked_out

    @is_checked_out.setter
    def is_checked_out(self, value):
        if not isinstance(value, bool):
            raise ValueError("value must be True or False.")
        self._is_checked_out = value

    @abstractmethod
    def check_out(self):
        pass

    def return_items(self):
        self._is_checked_out = False
        print(f"{self.title} has been returned.")

class Book(Library):
    def check_out(self):
        if self.is_checked_out:
            print(f"{self.title} is already checked out.")
        else:
            self.is_checked_out = True
            print(f"{self.title} is checked out.")

class EBook(Library):
    def check_out(self):
        print(f"{self.title} is available. (unlimited copies available)")

class Audiobook(Library):
    def __init__(self, title, author, duration_minutes):
        super().__init__(title, author)
        self.duration_minutes = duration_minutes
        self.is_checked_out = True

    def check_out(self):
        if self.is_checked_out:
            print(f"{self.title} is already checked out.")
        else:
            print(f"{self.title} is available for - {self.duration_minutes} minutes.")

c1 = Book("How Great Ideas Happen?", "George Newman")
c1.check_out()

c2 = EBook("Atomic Habits", "James Clear")
c2.check_out()

c3 = Audiobook("The convenience store by sea", "Sonoko Machida", 150)
c3.check_out()