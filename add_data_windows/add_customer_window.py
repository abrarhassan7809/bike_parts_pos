#add_data_windows/insert_customer_window.py
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QGridLayout, QLineEdit, QLabel, QPushButton,
    QHBoxLayout, QMessageBox
)

DIALOG_INPUT_STYLE = """
QLineEdit {
    background-color: #1e293b;
    color: #f8fafc;
    border: 1px solid #475569;
    border-radius: 6px;
    padding: 6px 10px;
}

QLineEdit:focus {
    border: 1px solid #60a5fa;
}
"""

LABEL_STYLE = "font-size: 13px; font-weight: 600; color: #cbd5e1;"


class InsertCustomerDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Customer")
        self.setFixedSize(560, 360)
        self.setStyleSheet(DIALOG_INPUT_STYLE)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(14)

        grid_layout = QGridLayout()
        grid_layout.setHorizontalSpacing(14)
        grid_layout.setVerticalSpacing(12)

        self.name_input = QLineEdit(self)
        self.name_input.setFixedHeight(36)
        self.name_input.setPlaceholderText("Enter customer name")

        self.company_input = QLineEdit(self)
        self.company_input.setFixedHeight(36)
        self.company_input.setPlaceholderText("Enter company name")

        self.phone_input = QLineEdit(self)
        self.phone_input.setFixedHeight(36)
        self.phone_input.setPlaceholderText("Enter phone number")

        self.email_input = QLineEdit(self)
        self.email_input.setFixedHeight(36)
        self.email_input.setPlaceholderText("Enter email address")

        self.city_input = QLineEdit(self)
        self.city_input.setFixedHeight(36)
        self.city_input.setPlaceholderText("Enter city")

        self.address_input = QLineEdit(self)
        self.address_input.setFixedHeight(36)
        self.address_input.setPlaceholderText("Enter address")

        # 2 fields per row (label above each field)
        pairs = [
            (0, "Name:", self.name_input, "Company:", self.company_input),
            (1, "Phone Number:", self.phone_input, "Email:", self.email_input),
            (2, "City:", self.city_input, "Address:", self.address_input),
        ]

        for row_idx, left_label, left_field, right_label, right_field in pairs:
            left_box = QVBoxLayout()
            left_box.setSpacing(4)
            left_lbl = QLabel(left_label, self)
            left_lbl.setStyleSheet(LABEL_STYLE)
            left_box.addWidget(left_lbl)
            left_box.addWidget(left_field)

            right_box = QVBoxLayout()
            right_box.setSpacing(4)
            right_lbl = QLabel(right_label, self)
            right_lbl.setStyleSheet(LABEL_STYLE)
            right_box.addWidget(right_lbl)
            right_box.addWidget(right_field)

            grid_layout.addLayout(left_box, row_idx, 0)
            grid_layout.addLayout(right_box, row_idx, 1)

        main_layout.addLayout(grid_layout)
        main_layout.addStretch()

        submit_button = QPushButton("Add Customer", self)
        submit_button.setFixedHeight(38)
        submit_button.setStyleSheet(
            "background-color: #0369a1; color: #ffffff; border: 1px solid #38bdf8; border-radius: 6px; padding: 6px 16px;"
        )
        submit_button.clicked.connect(self.validate_fields)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(submit_button)

        main_layout.addLayout(button_layout)

    def get_customer_data(self):
        return {
            "name": self.name_input.text(),
            "company": self.company_input.text(),
            "phone_num": self.phone_input.text(),
            "email": self.email_input.text(),
            "city": self.city_input.text(),
            "address": self.address_input.text()
        }

    def validate_fields(self):
        if not self.name_input.text().strip() or not self.phone_input.text().strip():
            QMessageBox.warning(self, "Validation Error", "Customer name and Number fields required.")
        else:
            self.accept()
