import re

class StringFormatter:
    def __init__(self, text, separators=" "):
        self.text = text
        # Экранирую разделители, чтобы спецсимволы регулярных выражений (например, '.') не сломали логику
        self.separators = separators
        # Шаблон для re.split: превращаю строку разделителей в группу, например, "[ ,.]"
        self._sep_pattern = f"[{re.escape(separators)}]+"

    def remove_short_words(self, n):
        """Удаляю из строки все слова, длина которых меньше n букв."""
        # Разбиваю строку на слова по заданным разделителям
        words = re.split(self._sep_pattern, self.text)
        # Фильтрую и склеиваю обратно через первый указанный разделитель
        filtered_words = [word for word in words if len(word) >= n or word == ""]
        return self.separators[0].join(filtered_words)

    def replace_digits(self):
        """Заменяю все цифры в строке на знак '*'."""
        return re.sub(r'\d', '*', self.text)

    def insert_spaces(self):
        """Вставляю по одному пробелу между абсолютно всеми символами в строке."""
        return " ".join(list(self.text))

    def sort_by_size(self):
        """Сортирую слова по их размеру (длине)."""
        words = [word for word in re.split(self._sep_pattern, self.text) if word]
        # Использую стабильную сортировку Python по длине (len)
        sorted_words = sorted(words, key=len)
        return self.separators[0].join(sorted_words)

    def sort_lexicographically(self):
        """Сортирую слова в лексикографическом (алфавитном) порядке."""
        words = [word for word in re.split(self._sep_pattern, self.text) if word]
        # Стандартный sorted сортирует строки по алфавиту (с учетом регистра)
        sorted_words = sorted(words)
        return self.separators[0].join(sorted_words)


# --- Демонстрация работы класса ---
if __name__ == "__main__":
    # Тест 1: С разделителем по умолчанию (пробел)
    formatter = StringFormatter("Текст из 5 слов и 23 цифр")
    
    print("Исходная строка:", formatter.text)
    print("Удаление слов меньше 4 букв:", formatter.remove_short_words(4))
    print("Замена цифр:", formatter.replace_digits())
    print("Пробелы между символами:", formatter.insert_spaces())
    print("Сортировка по размеру слов:", formatter.sort_by_size())
    print("Сортировка по алфавиту:", formatter.sort_lexicographically())

    print("\n" + "-"*40 + "\n")

    # Тест 2: С кастомными разделителями (пробел, запятая, точка)
    custom_formatter = StringFormatter("яблоко,груша.слива арбуз", separators=" ,.")
    print("Исходная строка (кастомные разделители):", custom_formatter.text)
    print("Сортировка по размеру:", custom_formatter.sort_by_size())