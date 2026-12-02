#add_data_windows/insert_supplier_window.py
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


class InsertSupplierDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Supplier")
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
        self.name_input.setPlaceholderText("Enter supplier name")

        self.company_input = QLineEdit(self)
        self.company_input.setFixedHeight(36)
        self.company_input.setPlaceholderText("Enter company name")

        self.phone_input = QLineEdit(self)
        self.phone_input.setFixedHeight(36)
        self.phone_input.setPlaceholderText("Enter phone number")

        self.email_input = QLineEdit(self)
        self.email_input.setFixedHeight(36)
        self.email_input.setPlaceholderText("Enter email address")

        self.address_input = QLineEdit(self)
        self.address_input.setFixedHeight(36)
        self.address_input.setPlaceholderText("Enter address")

        # Row 0: Name | Company
        left_box_0 = QVBoxLayout()
        left_box_0.setSpacing(4)
        left_lbl_0 = QLabel("Name:", self)
        left_lbl_0.setStyleSheet(LABEL_STYLE)
        left_box_0.addWidget(left_lbl_0)
        left_box_0.addWidget(self.name_input)

        right_box_0 = QVBoxLayout()
        right_box_0.setSpacing(4)
        right_lbl_0 = QLabel("Company:", self)
        right_lbl_0.setStyleSheet(LABEL_STYLE)
        right_box_0.addWidget(right_lbl_0)
        right_box_0.addWidget(self.company_input)

        grid_layout.addLayout(left_box_0, 0, 0)
        grid_layout.addLayout(right_box_0, 0, 1)

        # Row 1: Phone Number | Email
        left_box_1 = QVBoxLayout()
        left_box_1.setSpacing(4)
        left_lbl_1 = QLabel("Phone Number:", self)
        left_lbl_1.setStyleSheet(LABEL_STYLE)
        left_box_1.addWidget(left_lbl_1)
        left_box_1.addWidget(self.phone_input)

        right_box_1 = QVBoxLayout()
        right_box_1.setSpacing(4)
        right_lbl_1 = QLabel("Email:", self)
        right_lbl_1.setStyleSheet(LABEL_STYLE)
        right_box_1.addWidget(right_lbl_1)
        right_box_1.addWidget(self.email_input)

        grid_layout.addLayout(left_box_1, 1, 0)
        grid_layout.addLayout(right_box_1, 1, 1)

        # Row 2: Address across full width
        address_box = QVBoxLayout()
        address_box.setSpacing(4)
        address_lbl = QLabel("Address:", self)
        address_lbl.setStyleSheet(LABEL_STYLE)
        address_box.addWidget(address_lbl)
        address_box.addWidget(self.address_input)

        grid_layout.addLayout(address_box, 2, 0, 1, 2)

        main_layout.addLayout(grid_layout)
        main_layout.addStretch()

        submit_button = QPushButton("Add Supplier", self)
        submit_button.setFixedHeight(38)
        submit_button.setStyleSheet(
            "background-color: #0369a1; color: #ffffff; border: 1px solid #38bdf8; border-radius: 6px; padding: 6px 16px;"
        )
        submit_button.clicked.connect(self.validate_fields)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(submit_button)

        main_layout.addLayout(button_layout)

    def get_supplier_data(self):
        return {
            "name": self.name_input.text(),
            "company": self.company_input.text(),
            "phone_num": self.phone_input.text(),
            "email": self.email_input.text(),
            "address": self.address_input.text()
        }

    def validate_fields(self):
        if not self.name_input.text().strip() or not self.company_input.text().strip():
            QMessageBox.warning(self, "Validation Error", "Supplier name and Number fields required.")
        else:
            self.accept()
