#add_data_windows/insert_product_dialog.py
from datetime import datetime
from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QGridLayout, QLineEdit, QDoubleSpinBox, QSpinBox,
    QLabel, QPushButton, QHBoxLayout, QMessageBox
)
from add_data_windows.import_product_dialog import ImportProductDialog

DIALOG_INPUT_STYLE = """
QLineEdit, QDoubleSpinBox, QSpinBox {
    background-color: #1e293b;
    color: #f8fafc;
    border: 1px solid #475569;
    border-radius: 6px;
    padding: 6px 10px;
}

QLineEdit:focus, QDoubleSpinBox:focus, QSpinBox:focus {
    border: 1px solid #60a5fa;
}
"""

LABEL_STYLE = "font-size: 13px; font-weight: 600; color: #cbd5e1;"


class InsertProductDialog(QDialog):
    signal_created = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Product")
        self.setFixedSize(560, 360)
        self.setStyleSheet(DIALOG_INPUT_STYLE)
        self.date_time = datetime.today().strftime('%Y-%m-%d')

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(14)

        grid_layout = QGridLayout()
        grid_layout.setHorizontalSpacing(14)
        grid_layout.setVerticalSpacing(12)

        # Input fields
        self.name_input = QLineEdit(self)
        self.name_input.setFixedHeight(36)
        self.name_input.setPlaceholderText("Enter product name")

        self.company_input = QLineEdit(self)
        self.company_input.setFixedHeight(36)
        self.company_input.setPlaceholderText("Enter company name")

        self.rank_num_input = QLineEdit(self)
        self.rank_num_input.setFixedHeight(36)
        self.rank_num_input.setPlaceholderText("Enter rack / rank number")

        self.quantity_input = QSpinBox(self)
        self.quantity_input.setFixedHeight(36)
        self.quantity_input.setRange(1, 9999)

        self.pur_price_input = QDoubleSpinBox(self)
        self.pur_price_input.setFixedHeight(36)
        self.pur_price_input.setRange(1, 999999)
        self.pur_price_input.setDecimals(2)

        self.sel_price_input = QDoubleSpinBox(self)
        self.sel_price_input.setFixedHeight(36)
        self.sel_price_input.setRange(2, 999999)
        self.sel_price_input.setDecimals(2)

        # 2 fields per row (label above each field)
        pairs = [
            (0, 0, "Product Name:", self.name_input, "Company:", self.company_input),
            (1, 0, "Rank Number:", self.rank_num_input, "Quantity:", self.quantity_input),
            (2, 0, "Purchase Price:", self.pur_price_input, "Selling Price:", self.sel_price_input),
        ]

        for row_idx, _, left_label, left_field, right_label, right_field in pairs:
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

        self.import_button = QPushButton("Import File", self)
        self.import_button.setFixedHeight(38)
        self.import_button.setStyleSheet(
            "background-color: #334155; color: #f8fafc; border: 1px solid #64748b; border-radius: 6px; padding: 6px 14px;"
        )
        self.import_button.clicked.connect(self.open_import_dialog)

        self.submit_button = QPushButton("Add Product", self)
        self.submit_button.setFixedHeight(38)
        self.submit_button.setStyleSheet(
            "background-color: #0369a1; color: #ffffff; border: 1px solid #38bdf8; border-radius: 6px; padding: 6px 14px;"
        )
        self.submit_button.clicked.connect(self.validate_fields)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)
        button_layout.addStretch()
        button_layout.addWidget(self.import_button)
        button_layout.addWidget(self.submit_button)

        main_layout.addLayout(button_layout)

    def get_product_data(self):
        return {
            'name': self.name_input.text(),
            'company': self.company_input.text(),
            'rank_number': self.rank_num_input.text(),
            'pur_price': self.pur_price_input.value(),
            'sel_price': self.sel_price_input.value(),
            'quantity': self.quantity_input.value(),
            'current_date': self.date_time,
        }

    def validate_fields(self):
        name = self.name_input.text().strip()
        company = self.company_input.text().strip()
        pur_price = self.pur_price_input.value()
        sel_price = self.sel_price_input.value()
        quantity = self.quantity_input.value()

        if not name or not sel_price or not company:
            QMessageBox.warning(self, "Validation Error", "All fields required.")
            return

        if pur_price <= 0 or sel_price <= 0 or quantity <= 0:
            QMessageBox.warning(self, "Validation Error", "Price and quantity must be greater than zero.")
            return

        if pur_price > sel_price:
            QMessageBox.warning(self, "Validation Error", "Sell Price must be greater than purchase price.")
            return

        self.accept()

    def open_import_dialog(self):
        dialog = ImportProductDialog(self)
        if dialog.exec() == QDialog.Accepted:
            QMessageBox.information(self, "Import", "Products imported successfully.")
            self.signal_created.emit()