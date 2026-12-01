import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit,
    QComboBox, QPushButton, QMessageBox, QVBoxLayout, QHBoxLayout
)
from PyQt6.QtCore import Qt

def check_data(login, password):
    conn = sqlite3.connect("bank.db")
    crs = conn.cursor()
    sql = "SELECT id, balance FROM users WHERE login = ? AND password = ?"
    crs.execute(sql, (login, password))
    result = crs.fetchone()
    conn.close()
    if result != None:
        return result[0], result[1]
    return None, None

def save_transactions(user_id, operation, amount, new_balance):
    conn = sqlite3.connect("bank.db")
    crs = conn.cursor()
    sql_insert = "INSERT INTO transactions (user_id, operation_type, amount) VALUES(?, ?, ?)"
    crs.execute(sql_insert, (user_id, operation, amount))
    sql_update = "UPDATE users SET balance = ? WHERE id = ?"
    crs.execute(sql_update, (new_balance, user_id))
    conn.commit()
    conn.close()


class BankWindow(QMainWindow):
    def __init__(self, user_id, balance):
        super().__init__()

        self.user_id = user_id
        self.balance = balance

        self.setWindowTitle("Bank Terminal")
        self.setFixedSize(420, 380)

        self.setStyleSheet(open("style.qss", encoding="utf-8").read())

        self.create_widgets()
        self.create_layout()

    def create_widgets(self):
        self.title_label = QLabel("Pinky Bank")
        self.title_label.setObjectName("title")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.hint_label = QLabel("Выберите операцию и введите сумму")
        self.hint_label.setObjectName("hint")
        self.hint_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.balance_label = QLabel("Баланс: " + str(self.balance) + " руб.")
        self.balance_label.setObjectName("баланс")
        self.balance_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.operation_box = QComboBox()
        self.operation_box.addItem("Пополнить")
        self.operation_box.addItem("Снять")

        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Введите сумму")

        self.run_button = QPushButton("Выполнить")
        self.run_button.clicked.connect(self.do_operation)

    def create_layout(self):
        row_layout = QHBoxLayout()
        row_layout.addWidget(self.operation_box)
        row_layout.addWidget(self.amount_input)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(15)
        main_layout.addWidget(self.title_label)
        main_layout.addWidget(self.hint_label)
        main_layout.addWidget(self.balance_label)
        main_layout.addLayout(row_layout)
        main_layout.addWidget(self.run_button)

        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def show_error(self, text):
        QMessageBox.warning(self, "Ошибка", text)

    def do_operation(self):
        text = self.amount_input.text().strip()

        if text == "":
            self.show_error("Вы ничего не ввели. Введите сумму.")
            return

        if text.startswith("-"):
            self.show_error("Сумма не может быть отрицательной.")
            return

        if not text.isdigit():
            self.show_error("Сумма должна состоять только из цифр.")
            return

        amount = int(text)

        if amount == 0:
            self.show_error("Сумма должна быть больше нуля.")
            return

        operation = self.operation_box.currentText()

        if operation == "Пополнить":
            self.balance = self.balance + amount
            QMessageBox.information(self, "Успех", "Счёт пополнен на " + str(amount) + " руб.")
        else:
            if amount > self.balance:
                self.show_error("Недостаточно средств на счёте.")
                return
            self.balance = self.balance - amount
            QMessageBox.information(self, "Успех", "Вы сняли " + str(amount) + " руб.")

        save_transactions(self.user_id, operation, amount, self.balance)

        self.balance_label.setText("Баланс: " + str(self.balance) + " руб.")
        self.amount_input.clear()

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Вход в Pinky Bank")
        self.setFixedSize(300, 200)

        layout = QVBoxLayout()

        self.login = QLineEdit()
        self.login.setPlaceholderText("Логин")
        layout.addWidget(self.login)

        self.password = QLineEdit()
        self.password.setPlaceholderText("Пароль")
        layout.addWidget(self.password)

        self.login_button = QPushButton("Войти")
        self.login_button.clicked.connect(self.do_login)
        layout.addWidget(self.login_button)
        
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)


    def do_login(self):
        user_login = self.login.text().strip()
        user_password = self.password.text().strip()
        user_id, balance = check_data(user_login, user_password)
        if user_id is not None:
            self.bank_window = BankWindow(user_id, balance)
            self.bank_window.show()
            self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "Неверный логин или пароль!")


app = QApplication(sys.argv)
app.setStyle("Fusion") 
window = LoginWindow()
window.show()
sys.exit(app.exec())