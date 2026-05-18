import os
import re
import sys
from datetime import datetime
from PyQt6.QtWidgets import (QApplication, QMainWindow, QListWidget, 
                             QFileDialog, QMessageBox, QStatusBar)
from PyQt6.QtGui import QAction

class LogSearchApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.log_filename = "script18.log"
        self.dir_pattern = r'[a-zA-Z]:\\[^\\/:*?"<>|\r\n]+(?:\\[^\\/:*?"<>|\r\n]+)*'
        
        self.init_ui()
        self.check_log_file()

    def init_ui(self):
        self.setWindowTitle("Поиск директорий Windows в файлах")
        self.setGeometry(100, 100, 750, 500)

        # Главный виджет списка занимает всю область окна
        self.list_widget = QListWidget()
        self.setCentralWidget(self.list_widget)

        # Создаю меню
        menubar = self.menuBar()
        
        # Меню Файл
        file_menu = menubar.addMenu("Файл")
        open_action = QAction("Открыть...", self)
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)

        # Меню Лог
        log_menu = menubar.addMenu("Лог")
        
        export_action = QAction("Экспорт...", self)
        export_action.triggered.connect(self.export_list)
        
        add_log_action = QAction("Добавить в лог", self)
        add_log_action.triggered.connect(self.add_to_log)
        
        view_log_action = QAction("Просмотр", self)
        view_log_action.triggered.connect(self.view_log)
        
        log_menu.addActions([export_action, add_log_action, view_log_action])

        # Создаю статусбар с двумя полями (60% и 40%)
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        
        # В PyQt6 статусбар делится через постоянные (permanent) или временные виджеты.
        # Для простоты управляем выводом сообщения через форматированную строку или отдельные лейблы.
        self.update_status("Готов к работе", "")

    def check_log_file(self):
        # Проверяю наличие лога при старте
        if not os.path.exists(self.log_filename):
            QMessageBox.information(
                self, 
                "Информация", 
                "Файл лога не найден. Файл будет создан автоматически",
                QMessageBox.StandardButton.Ok
            )
            # Создаю пустой файл
            with open(self.log_filename, 'w', encoding='utf-8') as f:
                pass

    def update_status(self, action_text, size_bytes_str):
        # Вывожу данные в статусбар в формате "Действие | Размер"
        if size_bytes_str:
            self.status_bar.showMessage(f"{action_text:<100} | {size_bytes_str}")
        else:
            self.status_bar.showMessage(action_text)

    def format_size(self, size_bytes):
        # Форматирую число с пробелами между степенями тысяч (1234567 -> 1 234 567)
        return f"{size_bytes:,} байт".replace(",", " ")

    def open_file(self):
        # Стандартное диалоговое окно открытия
        file_path, _ = QFileDialog.getOpenFileName(self, "Открыть файл", "", "Текстовые файлы (*.txt);;Все файлы (*)")
        
        if file_path:
            file_size = os.path.getsize(file_path)
            formatted_size = self.format_size(file_size)
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    
                    for line_num, line in enumerate(f, 1):
                        for match in re.finditer(self.dir_pattern, line):
                            position = match.start() + 1
                            found_text = match.group()
                            
                            # Формирую строку для списка с датой и временем
                            result_str = f"[{current_time}] Строка {line_num}, позиция {position} : найдено '{found_text}'"
                            self.list_widget.addItem(result_str)
                
                # Обновляю статусбар
                self.update_status(f"Обработан файл {file_path}", formatted_size)
                
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось прочитать файл:\n{str(e)}")

    def export_list(self):
        # Стандартное окно сохранения файла
        file_path, _ = QFileDialog.getSaveFileName(self, "Экспорт списка", "", "Текстовые файлы (*.txt);;Все файлы (*)")
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    for i in range(self.list_widget.count()):
                        f.write(self.list_widget.item(i).text() + '\n')
                QMessageBox.information(self, "Успех", "Данные успешно экспортированы!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить файл:\n{str(e)}")

    def add_to_log(self):
        # Дописываю текущий список в конец script18.log
        try:
            with open(self.log_filename, 'a', encoding='utf-8') as f:
                for i in range(self.list_widget.count()):
                    f.write(self.list_widget.item(i).text() + '\n')
            QMessageBox.information(self, "Успех", "Данные добавлены в лог!")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось записать в лог:\n{str(e)}")

    def view_log(self):
        # Диалог-предупреждение перед затиранием списка
        reply = QMessageBox.question(
            self,
            "Предупреждение",
            "Вы действительно хотите открыть лог? Данные последних поисков будут потеряны!",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.list_widget.clear()
            try:
                if os.path.exists(self.log_filename):
                    with open(self.log_filename, 'r', encoding='utf-8') as f:
                        for line in f:
                            cleaned_line = line.strip()
                            if cleaned_line:
                                self.list_widget.addItem(cleaned_line)
                    
                    # Обновляю статусбар для лога (размер файла лога)
                    log_size = os.path.getsize(self.log_filename)
                    self.update_status("Открыт лог", self.format_size(log_size))
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось прочитать лог:\n{str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LogSearchApp()
    window.show()
    sys.exit(app.exec())
