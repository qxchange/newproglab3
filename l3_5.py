import sys
import re
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QCheckBox, QPushButton)

# Подключаю класс StringFormatter из прошлого задания
class StringFormatter:
    def __init__(self, text, separators=" "):
        self.text = text
        self.separators = separators if separators else " "
        self._sep_pattern = f"[{re.escape(self.separators)}]+"

    def remove_short_words(self, n):
        words = re.split(self._sep_pattern, self.text)
        filtered_words = [word for word in words if len(word) >= n or word == ""]
        return self.separators[0].join(filtered_words)

    def replace_digits(self):
        return re.sub(r'\d', '*', self.text)

    def insert_spaces(self):
        return " ".join(list(self.text))

    def sort_by_size(self):
        words = [word for word in re.split(self._sep_pattern, self.text) if word]
        sorted_words = sorted(words, key=len)
        return self.separators[0].join(sorted_words)

    def sort_lexicographically(self):
        words = [word for word in re.split(self._sep_pattern, self.text) if word]
        sorted_words = sorted(words)
        return self.separators[0].join(sorted_words)


class FormatterGui(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Демонстрация работы StringFormatter")
        self.setGeometry(100, 100, 500, 450)

        # Главный вертикальный контейнер
        main_layout = QVBoxLayout()

        # Поле ввода исходной строки
        main_layout.addWidget(QLabel("Исходная строка:"))
        self.input_text = QLineEdit("Текст из 5 слов и 23 цифр.")
        main_layout.addWidget(self.input_text)

        # Строка настройки разделителей
        sep_layout = QHBoxLayout()
        sep_layout.addWidget(QLabel("Разделители слов (по умолчанию пробел):"))
        self.input_sep = QLineEdit(" ")
        self.input_sep.setFixedWidth(80)
        sep_layout.addWidget(self.input_sep)
        sep_layout.addStretch()
        main_layout.addLayout(sep_layout)

        # Чекбоксы для выбора операций
        self.cb_digits = QCheckBox("Заменить все цифры на знак «*»")
        
        # Группирую чекбокс удаления слов и поле для ввода n
        short_words_layout = QHBoxLayout()
        self.cb_short = QCheckBox("Удалить слова меньше заданного количества букв: n = ")
        self.input_n = QLineEdit("4")
        self.input_n.setFixedWidth(40)
        short_words_layout.addWidget(self.cb_short)
        short_words_layout.addWidget(self.input_n)
        short_words_layout.addStretch()

        self.cb_spaces = QCheckBox("Вставить по одному пробелу между всеми символами")
        self.cb_sort_size = QCheckBox("Отсортировать слова по размеру")
        self.cb_sort_lex = QCheckBox("Отсортировать слова в лексикографическом порядке")

        # Добавляю элементы управления в основной лэйаут
        main_layout.addWidget(self.cb_digits)
        main_layout.addLayout(short_words_layout)
        main_layout.addWidget(self.cb_spaces)
        main_layout.addWidget(self.cb_sort_size)
        main_layout.addWidget(self.cb_sort_lex)

        # Кнопка запуска форматирования
        self.btn_format = QPushButton("Форматировать строку")
        self.btn_format.clicked.connect(self.process_formatting)
        main_layout.addWidget(self.btn_format)

        # Поле вывода результата
        main_layout.addWidget(QLabel("Результат форматирования:"))
        self.output_text = QLineEdit()
        self.output_text.setReadOnly(True)  # Только для чтения
        main_layout.addWidget(self.output_text)

        # Фиксирую центральный виджет
        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

    def process_formatting(self):
        # Забираю текущий текст и разделители
        current_text = self.input_text.text()
        separators = self.input_sep.text()

        # Цепочка трансформаций на основе выбранных чекбоксов
        if self.cb_digits.isChecked():
            formatter = StringFormatter(current_text, separators)
            current_text = formatter.replace_digits()

        if self.cb_short.isChecked():
            try:
                n = int(self.input_n.text())
            except ValueError:
                n = 0 # Защита от дурака, если в поле n ввели не число
            formatter = StringFormatter(current_text, separators)
            current_text = formatter.remove_short_words(n)

        if self.cb_sort_size.isChecked():
            formatter = StringFormatter(current_text, separators)
            current_text = formatter.sort_by_size()

        if self.cb_sort_lex.isChecked():
            formatter = StringFormatter(current_text, separators)
            current_text = formatter.sort_lexicographically()

        if self.cb_spaces.isChecked():
            # Пробелы вставляются в самом конце, иначе они сломают логику деления на слова
            formatter = StringFormatter(current_text, separators)
            current_text = formatter.insert_spaces()

        # Вывожу результат в нижнее поле
        self.output_text.setText(current_text)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FormatterGui()
    window.show()
    sys.exit(app.exec())
