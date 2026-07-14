from dataclasses import dataclass


@dataclass
class Book:
    name: str
    author: str
    genre: str
    year: int


def older_book(book1: Book, book2: Book) -> None:
    if book1.year == book2.year:
        print(f"{book1.name} and {book2.name} were published in {book1.year}")
        return

    older = book1 if book1.year < book2.year else book2
    print(f"{older.name} is older, it was published in {older.year}")
