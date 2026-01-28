from PyQt5.QtWidgets import (QDialog, QTabWidget, QVBoxLayout, QHBoxLayout, QCheckBox, QLabel, QLineEdit,
                             QPushButton, QRadioButton, QFileDialog, QWidget, QTextEdit, QProgressBar, QSpinBox, QMessageBox)
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5.QtCore import Qt, QThread, pyqtSignal

from PyQt5 import QtCore
import random
import string
import time
import sys
import os


from WidgetCipher import encrypt_file

def resource_path(relative_path):
    """Получает абсолютный путь к ресурсам."""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(__file__), relative_path)


class EncryptThread(QThread):
    finish_signal = pyqtSignal(float, str)  # Сигнал для передачи времени завершения

    def __init__(self, encrptDlg):
        super().__init__()
        self.encrptDlg = encrptDlg

    def run(self):
        start_time = time.time()

        NotError = encrypt_file(self.encrptDlg)

        elapsed_time = time.time() - start_time
        self.finish_signal.emit(elapsed_time, NotError)


class EncryptDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.TextName = None
        self.SaveFileName = None

        self.setWindowFlags(self.windowFlags() & (~QtCore.Qt.WindowContextHelpButtonHint))

        self.setWindowTitle("Зашифровать сообщение")
        self.setWindowIcon(QIcon(resource_path('icon/sec.png')))
        self.setGeometry(300, 300, 600, 400)

        main_layout = QVBoxLayout()

        # Ввод сообщения: выбрать файл или ввести текст
        self.message_file_radio = QRadioButton("Выбрать файл", self)
        self.message_input_radio = QRadioButton("Ввести текст", self)
        self.message_input_radio.setChecked(True)

        self.text_input = QTextEdit(self)
        self.text_input.setPlaceholderText("Введите текст здесь")

        self.file_label = QLabel("Файл не выбран", self)

        self.message_file_radio.toggled.connect(self.select_text_file)
        self.message_input_radio.toggled.connect(self.toggle_text_input)

        main_layout.addWidget(self.message_file_radio)
        main_layout.addWidget(self.message_input_radio)
        main_layout.addWidget(self.text_input)
        main_layout.addWidget(self.file_label)

        # Поле для пароля и кнопка-глаз — скрытые по умолчанию
        self.password_widget = QWidget()
        password_layout = QVBoxLayout()

        # Чекбокс для настройки генерации пароля
        self.password_settings_checkbox = QCheckBox("Настроить генерацию пароля", self)
        self.password_settings_checkbox.toggled.connect(self.toggle_password_settings)
        password_layout.addWidget(self.password_settings_checkbox)

        # Скрытый блок с настройками генерации пароля
        self.password_settings_widget = QWidget(self)
        password_settings_layout = QVBoxLayout()

        # Поле для выбора длины пароля
        self.length_label = QLabel("Длина пароля:", self)
        self.length_spinbox = QSpinBox(self)
        self.length_spinbox.setMinimum(8)  # Минимальная длина
        self.length_spinbox.setMaximum(100000)  # Максимальная длина
        self.length_spinbox.setValue(16)  # Значение по умолчанию
        password_settings_layout.addWidget(self.length_label)
        password_settings_layout.addWidget(self.length_spinbox)

        # Чекбоксы для выбора символов в пароле
        self.russian_letters_checkbox = QCheckBox("Русские буквы", self)
        self.uppercase_checkbox = QCheckBox("Заглавные буквы", self)
        self.lowercase_checkbox = QCheckBox("Строчные буквы", self)
        self.digits_checkbox = QCheckBox("Цифры", self)
        self.symbols_checkbox = QCheckBox("Специальные символы", self)

        # Хотя бы один чекбокс выбран
        self.russian_letters_checkbox.setChecked(True)
        self.uppercase_checkbox.setChecked(True)
        self.lowercase_checkbox.setChecked(True)
        self.digits_checkbox.setChecked(True)
        self.symbols_checkbox.setChecked(True)

        password_settings_layout.addWidget(self.russian_letters_checkbox)
        password_settings_layout.addWidget(self.uppercase_checkbox)
        password_settings_layout.addWidget(self.lowercase_checkbox)
        password_settings_layout.addWidget(self.digits_checkbox)
        password_settings_layout.addWidget(self.symbols_checkbox)

        self.password_settings_widget.setLayout(password_settings_layout)
        self.password_settings_widget.setVisible(False)  # Скрыто по умолчанию

        password_layout.addWidget(self.password_settings_widget)

        # Кнопка для генерации пароля
        self.generate_password_button = QPushButton("Сгенерировать пароль", self)
        self.generate_password_button.clicked.connect(self.generate_password)
        password_layout.addWidget(self.generate_password_button)

        # Поле для ввода пароля и кнопка-глаз
        password_input_layout = QHBoxLayout()
        self.password_input = QLineEdit(self)
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText("Введите пароль или сгенерируйте")
        self.password_button = QPushButton("👁", self)
        self.password_button.setCheckable(True)
        self.password_button.toggled.connect(self.toggle_password_visibility)

        password_input_layout.addWidget(self.password_input)
        password_input_layout.addWidget(self.password_button)

        password_layout.addLayout(password_input_layout)
        self.password_widget.setLayout(password_layout)

        # Поле для повторного ввода пароля
        repeat_password_input_layout = QHBoxLayout()
        self.repeat_password_input = QLineEdit(self)
        self.repeat_password_input.setEchoMode(QLineEdit.Password)
        self.repeat_password_input.setPlaceholderText("Повторите пароль")
        self.repeat_password_button = QPushButton("👁", self)
        self.repeat_password_button.setCheckable(True)
        self.repeat_password_button.toggled.connect(self.toggle_repeat_password_visibility)

        repeat_password_input_layout.addWidget(self.repeat_password_input)
        repeat_password_input_layout.addWidget(self.repeat_password_button)

        password_layout.addLayout(repeat_password_input_layout)

        self.password_widget.setLayout(repeat_password_input_layout)

        main_layout.addWidget(self.password_widget)

        # Кнопка для шифрования
        self.encrypt_button = QPushButton("Зашифровать", self)
        self.encrypt_button.clicked.connect(self.start_encryption)
        main_layout.addWidget(self.encrypt_button)

        # Прогресс-бар и лейбл времени выполнения
        self.progress_bar = QProgressBar(self)  # Прогресс-бар
        self.progress_bar.setMaximum(1)  # Без анимация
        self.progress_bar.setVisible(False)  # Прогресс-бар будет виден только при запуске шифрования
        main_layout.addWidget(self.progress_bar)

        self.progress_label = QLabel("", self)
        self.progress_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.progress_label)

        self.setLayout(main_layout)

    def toggle_password_visibility(self, checked):
        if checked:
            self.password_input.setEchoMode(QLineEdit.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.Password)

    def toggle_repeat_password_visibility(self, checked):
        if checked:
            self.repeat_password_input.setEchoMode(QLineEdit.Normal)
        else:
            self.repeat_password_input.setEchoMode(QLineEdit.Password)

    def toggle_text_input(self):
        # Включаем поле для ввода текста, если радиокнопка активна
        self.text_input.setEnabled(self.message_input_radio.isChecked())

    def select_text_file(self):
        if self.message_file_radio.isChecked():
            self.TextName, _ = QFileDialog.getOpenFileName(self, "Выбрать файл")
            if self.TextName:
                self.file_label.setText(f"Файл: {self.TextName.split('/')[-1]}")
            else:
                self.message_input_radio.setChecked(True)

    def clear_text_selection(self):
        if self.message_input_radio.isChecked():
            self.file_label.setText("Файл не выбран")

    def generate_password(self):  # Генерация пароля
        length = self.length_spinbox.value()

        # Собираем список доступных символов в зависимости от выбранных чекбоксов
        characters = ""
        if self.uppercase_checkbox.isChecked():
            characters += string.ascii_uppercase
        if self.lowercase_checkbox.isChecked():
            characters += string.ascii_lowercase
        if self.digits_checkbox.isChecked():
            characters += string.digits
        if self.symbols_checkbox.isChecked():
            characters += string.punctuation
        if self.russian_letters_checkbox.isChecked():
            if self.lowercase_checkbox.isChecked():
                characters += "абвдеёжзийклмнопрстуфхцчшщьюя"
            if self.uppercase_checkbox.isChecked():
                characters += "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЮЯ"
        if not characters:
            QMessageBox.warning(self, "Ошибка", "Не выбраны символы для генерации пароля!")
            return

        password = ''.join(random.choice(characters) for _ in range(length))
        self.password_input.setText(password)
        self.repeat_password_input.setText(password)

    def toggle_password_settings(self, checked):
        # Раскрываем или скрываем блок с настройками генерации пароля
        self.password_settings_widget.setVisible(checked)

    def start_encryption(self):
        self.progress_label.setText("")

        if not (self.message_file_radio.isChecked() or self.message_input_radio.isChecked()):
            self.progress_label.setText(f"Сообщение не введено")
            return

        if self.password_input.text() != self.repeat_password_input.text():
            self.progress_label.setText(f"Пароли не совпадают!")
            return

        if len(self.password_input.text()) <= 8:
            self.progress_label.setText(f"Пароль должен быть не менее 8 символов")
            return

        if self.message_file_radio.isChecked():
            self.SaveFileName, _ = QFileDialog.getSaveFileName(self, "Сохранить сообщение",
                                                               f"{'.'.join(self.TextName.split('.')[:-1])}.enc")
        else:
            self.SaveFileName, _ = QFileDialog.getSaveFileName(self, "Сохранить сообщение", "Message.enc")
        if self.SaveFileName:
            # Запуск шифрования в отдельном потоке
            self.progress_bar.setVisible(True)
            self.progress_bar.setMaximum(0)
            self.progress_label.setText("Выполняется шифрование...")
            self.encrypt_thread = EncryptThread(self)
            self.encrypt_thread.finish_signal.connect(self.encryption_finished)
            self.encrypt_thread.start()

    def encryption_finished(self, elapsed_time, NF=''):
        # По завершении шифрования
        self.progress_bar.setMaximum(1)  # Остановка анимации полоски прогресса
        self.progress_bar.setVisible(False)
        if NF == '':
            self.progress_label.setText(f"Шифрование завершено! Время выполнения: {elapsed_time:.2f} секунд")
        else:
            self.progress_label.setText(NF)
