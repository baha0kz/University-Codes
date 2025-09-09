#Baha Imran
#100976804

from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QLineEdit, QPushButton

class CalculatorPyQt5:
    def __init__(self):
        self.app = QApplication([])
        self.window = QWidget()
        self.window.setWindowTitle("Calculator Program")
        self.layout = QVBoxLayout()
        self.window.setLayout(self.layout)
        self.create_widgets()
        self.window.show()

    def create_widgets(self):
        self.label = QLabel("Number 1")
        self.label2 = QLabel("Number 2")
        self.line_edit = QLineEdit()
        self.line_edit2 = QLineEdit()

        self.layout.addWidget(self.label)
        self.layout.addWidget(self.line_edit)
        self.layout.addWidget(self.label2)
        self.layout.addWidget(self.line_edit2)

        self.result_label = QLabel("Result: ")
        self.add_button = QPushButton("Addition")
        self.sub_button = QPushButton("Subtraction")
        
        self.layout.addWidget(self.result_label)
        self.layout.addWidget(self.add_button)
        self.layout.addWidget(self.sub_button)

        self.add_button.clicked.connect(self.add)
        self.sub_button.clicked.connect(self.subtract)

    def add(self):
        num1 = int(self.line_edit.text())
        num2 = int(self.line_edit2.text())
        result = num1 + num2
        self.result_label.setText(f"Result: {result}")

    def subtract(self):
        num1 = int(self.line_edit.text())
        num2 = int(self.line_edit2.text())
        result = num1 - num2
        self.result_label.setText(f"Result: {result}")

# Testing your program
calc_kernel = CalculatorPyQt5()
# app was made an "instance attibute"
calc_kernel.app.exec_()