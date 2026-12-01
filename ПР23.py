import sys
from PyQt5.QtWidgets import QApplication, QWidget, QMessageBox
from PyQt5 import uic

class RegistrationApp(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi('main.ui', self)
        self.setMinimumSize(400, 500)
        self.setMaximumSize(800, 800)
        self.btn_submit.clicked.connect(self.submit_form)
        self.btn_clear.clicked.connect(self.clear_form)

    def submit_form(self):
        name = self.name_input.text()
        email = self.email_input.text()
        password = self.pass_input.text()
        age = self.age_input.text()
        if not name or not email or not password or not age:
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля!')
            return
        try:
            age_val = int(age)
            if age_val < 18:
                QMessageBox.warning(self, 'Ошибка', 'Возраст должен быть больше 18 лет!')
                return
        except ValueError:
            QMessageBox.critical(self, 'Ошибка', 'Возраст должен быть числом!')
            return
        if not self.cb_agree.isChecked():
            QMessageBox.warning(self, 'Ошибка', 'Необходимо согласиться с условиями!')
            return
        gender = 'Мужской' if self.rb_male.isChecked() else 'Женский'
        result_text = f"Имя: {name}\nEmail: {email}\nВозраст: {age}\nПол: {gender}"
        self.log_output.setText(result_text)
        QMessageBox.information(self, 'Успех', 'Данные успешно отправлены!')

    def clear_form(self):
        self.name_input.clear()
        self.email_input.clear()
        self.pass_input.clear()
        self.age_input.clear()
        self.cb_agree.setChecked(False)
        self.log_output.clear()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = RegistrationApp()
    ex.show()
    sys.exit(app.exec_())