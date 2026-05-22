import sys
import os
from PyQt5 import QtWidgets, QtCore
import PyQt5

os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = os.path.join(
    os.path.dirname(PyQt5.__file__), 'Qt5', 'plugins', 'platforms'
)


class TrackerApp(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):

        self.setWindowTitle('Авторизация')
        self.resize(400, 250)


        self.label = QtWidgets.QLabel('Введите данные о себе:', self)
        self.lastname_input = QtWidgets.QLineEdit(self)
        self.lastname_input.setPlaceholderText('Фамилия')

        self.name_input = QtWidgets.QLineEdit(self)
        self.name_input.setPlaceholderText('Имя')

        self.login_input = QtWidgets.QLineEdit(self)
        self.login_input.setPlaceholderText('Логин')

        self.pass_input = QtWidgets.QLineEdit(self)
        self.pass_input.setPlaceholderText('Пароль')
        self.pass_input.setEchoMode(QtWidgets.QLineEdit.Password)

        self.btn = QtWidgets.QPushButton('Войти', self)

        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.lastname_input)
        layout.addWidget(self.name_input)
        layout.addWidget(self.login_input)
        layout.addWidget(self.pass_input)
        layout.addWidget(self.btn)
        self.setLayout(layout)

        self.btn.clicked.connect(self.login_action)

    def login_action(self):
        login = self.login_input.text()
        password = self.pass_input.text()
        if login == "0000" and password == "000":
            QtWidgets.QMessageBox.information(self, 'Успешно', 'Добро пожаловать!')
        else:
            QtWidgets.QMessageBox.warning(self, 'Ошибка', 'Неверный логин или пароль!')
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    ex = TrackerApp()
    ex.show()
    sys.exit(app.exec_())
