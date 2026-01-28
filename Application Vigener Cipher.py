from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel, QAction, QMessageBox, QDialog, QVBoxLayout,
                             QWidget, QGridLayout)
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5 import QtCore
import ctypes
import sys
import os

from DecryptDialog import DecryptDialog
from EncryptDialog import EncryptDialog

myappid = 'mycompany.myproduct.subproduct.version'
ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)


def resource_path(relative_path):
    """Получает абсолютный путь к ресурсам."""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(__file__), relative_path)


class CryptoApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.centralWidget = QWidget()
        self.centralWidget.setObjectName("centralWidget")
        self.setCentralWidget(self.centralWidget)

        self.setWindowTitle("Шифр Виженера")
        self.setGeometry(100, 100, 720, 480)
        self.setWindowIcon(QIcon(resource_path('icon/ANO.png')))

        # Устанавливаем картинку в центральное окно
        self.picture = QLabel(self)
        self.picture.setPixmap(QPixmap(resource_path('icon/CATMAIN.jpg')))
        self.picture.setScaledContents(True)

        # Создаем строку меню
        menu_bar = self.menuBar()

        # Меню "Файл"
        file_menu = menu_bar.addMenu("&Файл")
        exit_action = QAction(QIcon(resource_path('icon/exit.png')), "Выход", self)
        exit_action.triggered.connect(self.close_application)
        exit_action.setShortcut("Alt+F4")
        file_menu.addAction(exit_action)

        # Меню "Режим работы"
        mode_menu = menu_bar.addMenu("Режим работы")

        hide_msg_action = QAction(QIcon(resource_path('icon/sec.png')), "Зашифровать сообщение", self)
        hide_msg_action.triggered.connect(self.hide_message_mode)
        hide_msg_action.setShortcut("Alt+F5")
        mode_menu.addAction(hide_msg_action)
        mode_menu.addSeparator()

        extract_msg_action = QAction(QIcon(resource_path('icon/no_sec.png')), "Расшифровать сообщение", self)
        extract_msg_action.triggered.connect(self.extract_message_mode)
        extract_msg_action.setShortcut("Alt+F9")
        mode_menu.addAction(extract_msg_action)

        # Меню "Справка"
        help_menu = menu_bar.addMenu("Справка")
        about_action = QAction(QIcon(resource_path('icon/ab.png')), "О программе", self)
        about_action.triggered.connect(self.show_about_dialog)
        about_action.setShortcut("Alt+F1")
        help_menu.addAction(about_action)
        help_menu.addSeparator()

        guide_action = QAction(QIcon(resource_path('icon/help.png')), "Помощь", self)
        guide_action.triggered.connect(self.show_guide_dialog)
        guide_action.setShortcut("Alt+F2")
        help_menu.addAction(guide_action)

        self.layout = QGridLayout(self.centralWidget)
        self.layout.addWidget(self.picture, 0, 0, 4, 1)

    def close_application(self):
        self.close()

    def show_about_dialog(self):
        about_dialog = QMessageBox()
        about_dialog.setWindowIcon(QIcon(resource_path('icon/ab.png')))
        about_dialog.setWindowTitle("О программе")
        about_dialog.setText("Шифр Виженера\nВерсия 1.0\nН.")
        about_dialog.setIcon(QMessageBox.Icon.Information)
        about_dialog.exec()

    def show_guide_dialog(self):
        guide_dialog = QDialog()
        guide_dialog.setWindowFlags(guide_dialog.windowFlags() & (~QtCore.Qt.WindowContextHelpButtonHint))
        guide_dialog.setWindowTitle("Как пользоваться")
        guide_dialog.setWindowIcon(QIcon(resource_path('icon/help.png')))

        guide_text = ("""
            <html><body>
            <h2>Руководство пользователя</h2>
            <p>Программа предназначена для шифрования и дешифрования файлов с использованием шифра Виженера.</p>
            <p>Для этого в меню режимов работы выберите соответствующий режим.</p>
            
            <p><b>1. Зашифровать сообщение:</b></p>
            <ul>
            <li>Выберите файл для шифрования с помощью кнопки <i>'Выбрать файл'</i>.</li>
            <li>Введите пароль или сгенерируйте его автоматически.</li>
            <li>При необходимости настройте параметры генерации пароля, развернув дополнительные настройки.</li>
            <li>Нажмите кнопку <i>'Зашифровать'</i>, чтобы сохранить файл с расширением .enc.</li>
            </ul>
            
            <p><b>2. Расшифрование сообщение:</b></p>
            <ul>
            <li>Выберите файл с расширением .enc с помощью кнопки <i>'Выбрать файл'</i>.</li>
            <li>Введите пароль, использованный при шифровании.</li>
            <li>Нажмите кнопку <i>'Расшифровать'</i>, чтобы сохранить восстановленный файл.</li>
            </ul>
            
            <p><b>3. Генерация паролей:</b></p>
            <ul>
            <li>Можно автоматически сгенерировать пароль с использованием различных параметров (длина, символы).</li>
            <li>Установите флажок <i>'Настройки генерации пароля'</i>, чтобы открыть параметры генерации.</li>
            <li>Выберите, включать ли буквы, цифры и специальные символы.</li>
            </ul>
            
            <p>В случае возникновения проблем или вопросов обратитесь к разработчику.</p>
            </body></html>
            """)

        # Устанавливаем текст в QLabel
        label = QLabel(guide_text, guide_dialog)
        label.setWordWrap(True)

        # Создаем layout для размещения виджетов
        layout = QVBoxLayout()
        layout.addWidget(label)

        guide_dialog.setLayout(layout)

        # Задаем минимальный размер и делаем окно изменяемым
        guide_dialog.setMinimumSize(500, 300)
        guide_dialog.setMaximumSize(700, 450)
        guide_dialog.setSizeGripEnabled(True)

        guide_dialog.exec()

    def hide_message_mode(self):
        dialog = EncryptDialog(self)
        dialog.exec()

    def extract_message_mode(self):
        dialog = DecryptDialog(self)
        dialog.exec()


try:
    if __name__ == "__main__":
        app = QApplication(sys.argv)
        app.setStyle("Fusion")
        window = CryptoApp()
        window.show()
        sys.exit(app.exec())
except Exception as e:
    print("Exception: " + str(e))
