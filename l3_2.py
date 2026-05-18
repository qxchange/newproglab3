from abc import ABC, abstractmethod

class Taggable(ABC):
    @abstractmethod
    def tag(self):
        pass

class Book(Taggable):
    # Статический член класса для автоинкремента ID книг
    _current_id = 1

    def __init__(self, author, title):
        if not title or not title.strip():
            raise ValueError("Название книги не может быть пустым!")
        
        self.author = author
        self.title = title
        self.code = None # Код изначально пустой, присвоится в библиотеке

    def tag(self):
        # Разбиваю название на слова и беру те, что с большой буквы
        words = self.title.split()
        return [word.strip(".,!?;:()\"'") for word in words if word and word[0].isupper()]

    def __str__(self):
        # Форматирую имя автора (Leo Tolstoi -> L.Tolstoi)
        author_parts = self.author.split()
        if len(author_parts) >= 2:
            short_author = f"{author_parts[0][0]}.{author_parts[1]}"
        else:
            short_author = self.author
            
        return f"[{self.code}] {short_author} ‘{self.title}’"


class Library:
    def __init__(self, number, address):
        self.number = number
        self.address = address
        self.books = []
        self._iter_index = 0 # Для поддержки итерации

    def __iadd__(self, other):
        # Проверяю, что добавляем именно книгу
        if isinstance(other, Book):
            # Назначаю книге код из статического счётчика и инкрементирую его
            other.code = Book._current_id
            Book._current_id += 1
            
            self.books.append(other)
            return self
        return NotImplemented

    # --- Реализация интерфейса итератора ---
    def __iter__(self):
        self._iter_index = 0
        return self

    def __next__(self):
        if self._iter_index < len(self.books):
            book = self.books[self._iter_index]
            self._iter_index += 1
            return book
        else:
            raise StopIteration


# --- Тестирование из условия задачи ---
try:
    lib = Library(1, '51 Some str., NY')
    lib += Book('Leo Tolstoi', 'War and Peace')
    lib += Book('Charles Dickens', 'David Copperfield')

    for book in lib:
        # Вывод в виде: [1] L.Tolstoi ‘War and Peace’
        print(book)
        # Вывод в виде: [‘War’, ‘Peace’]
        print(book.tag())

except ValueError as e:
    print(f"Ошибка: {e}")
