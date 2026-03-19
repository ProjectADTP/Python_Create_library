def book_list_view(current_library):
    if not current_library:
        print("Библиотека пуста!")
    else:
        print("В библиотеке имеются следующие книги: " + ", ".join(book for book in current_library.keys()))

library = {
    "Преступление и наказание": {
        "author": "Фёдор Достоевский",
        "year": 1866,
        "available": True,
    },
    "Война и мир": {
        "author": "Лев Толстой",
        "year": 1869,
        "available": True,
    },
    "Мастер и Маргарита": {
        "author": "Михаил Булгаков",
        "year": 1967,
        "available": False,
    },
    "1984": {
        "author": "Джордж Оруэлл",
        "year": 1949,
        "available": True,
    },
    "Гарри Поттер и философский камень": {
        "author": "Дж. К. Роулинг",
        "year": 1997,
        "available": True,
    },
    "Властелин колец": {
        "author": "Дж. Р. Р. Толкин",
        "year": 1954,
        "available": False,
    },
}

book_list_view(library)