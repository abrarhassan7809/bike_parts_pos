# show_data_windows/add_invoice_window.py
from datetime import datetime
import os
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit, QTableWidget, QPushButton,
    QMessageBox, QTableWidgetItem, QGridLayout, QHBoxLayout, QHeaderView, QDateEdit
)

from add_data_windows.product_selection_dialog import ProductSelectionDialog
from add_data_windows.save_invoice_pdf import save_invoice_as_pdf
from db_config.db_operations import (
    insert_invoice, get_product_by_name, get_total_counts, update_invoice
)


class CreateInvoiceWindow(QWidget):
    signal_created = Signal()

    def __init__(self, invoice=None, parent=None):
        super().__init__(parent)
        self.invoice = invoice
        self.selected_product_stock = None
        self.init_ui()
        self.setup_shortcuts()
        self.load_data()

        if self.invoice is not None:
            self.load_invoice_data()

        self.product_selection_dialog = ProductSelectionDialog(self)
        self.product_selection_dialog.product_selected.connect(self.fill_product_fields)

    def setup_shortcuts(self):
        for key in (Qt.Key_Return, Qt.Key_Enter):
            shortcut = QShortcut(QKeySequence(key), self)
            shortcut.setContext(Qt.WidgetWithChildrenShortcut)
            shortcut.activated.connect(self._handle_enter_key)

    def _submit_invoice_action(self):
        if self.invoice is not None:
            self.update_invoice()
        else:
            self.save_invoice()

    def _handle_enter_key(self):
        # Only submit when products are already in the table
        if self.products_input.rowCount() <= 0:
            return
        self._submit_invoice_action()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        grid_layout = QGridLayout()

        self.select_product_btn = QPushButton("Select Product", self)
        self.select_product_btn.clicked.connect(self.open_product_selection_dialog)

        self.product_name_input = QLineEdit(self)
        self.product_name_input.setPlaceholderText("Product Name")
        self.product_name_input.textChanged.connect(self.fill_product_data_by_name)

        self.company_input = QLineEdit(self)
        self.company_input.setPlaceholderText("Company")

        self.quantity_input = QLineEdit(self)
        self.quantity_input.setPlaceholderText("Quantity")
        self.quantity_input.textChanged.connect(self.update_total_price)

        self.customer_name_input = QLineEdit(self)
        self.customer_name_input.setPlaceholderText("Select Customer")

        self.price_input = QLineEdit(self)
        self.price_input.setPlaceholderText("Product Price")
        self.price_input.textChanged.connect(self.update_total_price)

        self.total_input = QLineEdit(self)
        self.total_input.setPlaceholderText("Total")
        self.total_input.setReadOnly(True)

        self.discount_input = QLineEdit(self)
        self.discount_input.setPlaceholderText("Discount")
        self.discount_input.textChanged.connect(self.update_remaining_amount)

        self.current_date_input = QDateEdit(self)
        self.current_date_input.setCalendarPopup(True)
        self.current_date_input.setDate(datetime.today())

        self.receiving_amount_input = QLineEdit(self)
        self.receiving_amount_input.setPlaceholderText("Receiving Amount")
        self.receiving_amount_input.textChanged.connect(self.update_remaining_amount)

        self.remaining_amount_input = QLineEdit(self)
        self.remaining_amount_input.setPlaceholderText("Remaining Amount")
        self.remaining_amount_input.setReadOnly(True)

        self.grand_total_input = QLineEdit(self)
        self.grand_total_input.setPlaceholderText("Grand Total")
        self.grand_total_input.setReadOnly(True)

        self.total_products_input = QLineEdit(self)
        self.total_products_input.setPlaceholderText("Total Products")
        self.total_products_input.setReadOnly(True)

        self.total_customers_input = QLineEdit(self)
        self.total_customers_input.setPlaceholderText("Total Customers")
        self.total_customers_input.setReadOnly(True)

        self.total_invoices_input = QLineEdit(self)
        self.total_invoices_input.setPlaceholderText("Total Invoices")
        self.total_invoices_input.setReadOnly(True)

        self.add_item_btn = QPushButton("Add Item", self)
        self.add_item_btn.clicked.connect(self.add_item)

        self.create_btn = QPushButton("Create Invoice", self)
        if self.invoice is not None:
            self.create_btn.setText("Update Invoice")
            self.create_btn.clicked.connect(self.update_invoice)
        else:
            self.create_btn.setText("Create Invoice")
            self.create_btn.clicked.connect(self.save_invoice)

        self.clear_btn = QPushButton("Clear", self)
        self.clear_btn.clicked.connect(self.clear_invoice)

        self.products_input = QTableWidget(self)
        self.products_input.setAlternatingRowColors(True)
        self.products_input.verticalHeader().setVisible(False)
        self.products_input.verticalHeader().setDefaultSectionSize(44)
        self.products_input.setColumnCount(6)
        self.products_input.setHorizontalHeaderLabels(
            ["Product", "Company", "Quantity", "Price", "Total", "Remove"]
        )

        header = self.products_input.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

        grid_layout.addWidget(QLabel("Product:"), 0, 0)
        grid_layout.addWidget(self.select_product_btn, 0, 1)

        grid_layout.addWidget(QLabel("Product Name:"), 1, 0)
        grid_layout.addWidget(self.product_name_input, 1, 1)

        grid_layout.addWidget(QLabel("Company:"), 2, 0)
        grid_layout.addWidget(self.company_input, 2, 1)

        grid_layout.addWidget(QLabel("Quantity:"), 3, 0)
        grid_layout.addWidget(self.quantity_input, 3, 1)

        grid_layout.addWidget(QLabel("Customer:"), 0, 2)
        grid_layout.addWidget(self.customer_name_input, 0, 3)

        grid_layout.addWidget(QLabel("Product Price:"), 1, 2)
        grid_layout.addWidget(self.price_input, 1, 3)

        grid_layout.addWidget(QLabel("Total:"), 2, 2)
        grid_layout.addWidget(self.total_input, 2, 3)

        grid_layout.addWidget(QLabel("Discount:"), 3, 2)
        grid_layout.addWidget(self.discount_input, 3, 3)

        grid_layout.addWidget(QLabel("Select Date:"), 0, 4)
        grid_layout.addWidget(self.current_date_input, 0, 5)

        grid_layout.addWidget(QLabel("Receiving Amount:"), 1, 4)
        grid_layout.addWidget(self.receiving_amount_input, 1, 5)

        grid_layout.addWidget(QLabel("Remaining Amount:"), 2, 4)
        grid_layout.addWidget(self.remaining_amount_input, 2, 5)

        grid_layout.addWidget(QLabel("Grand Total:"), 3, 4)
        grid_layout.addWidget(self.grand_total_input, 3, 5)

        grid_layout.addWidget(QLabel("Total Pro/Qty:"), 1, 6)
        grid_layout.addWidget(self.total_products_input, 1, 7)

        grid_layout.addWidget(QLabel("Total Customers:"), 2, 6)
        grid_layout.addWidget(self.total_customers_input, 2, 7)

        grid_layout.addWidget(QLabel("Total Invoices:"), 3, 6)
        grid_layout.addWidget(self.total_invoices_input, 3, 7)

        main_layout.addLayout(grid_layout)
        main_layout.addWidget(QLabel("Products:"))
        main_layout.addWidget(self.products_input)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.add_item_btn)
        button_layout.addWidget(self.create_btn)
        button_layout.addWidget(self.clear_btn)

        main_layout.addLayout(button_layout)

    @staticmethod
    def _parse_float(text, default=0.0):
        cleaned = (text or "").strip()
        if not cleaned:
            return default
        return float(cleaned)

    @staticmethod
    def _parse_int(text, default=0):
        cleaned = (text or "").strip()
        if not cleaned:
            return default
        return int(cleaned)

    def _create_remove_button(self):
        remove_btn = QPushButton("Remove")
        remove_btn.setFixedHeight(26)
        remove_btn.setStyleSheet(
            "background-color: #b91c1c; color: #ffffff; border: 1px solid #f87171; border-radius: 4px; padding: 2px 10px; font-size: 12px;"
        )
        remove_btn.clicked.connect(lambda _, btn=remove_btn: self.remove_item(btn))

        container = QWidget(self.products_input)
        container.setStyleSheet("background: transparent;")
        cell_layout = QHBoxLayout(container)
        cell_layout.setContentsMargins(4, 0, 4, 0)
        cell_layout.setSpacing(0)
        cell_layout.setAlignment(Qt.AlignCenter)
        cell_layout.addWidget(remove_btn)
        return container

    def _append_product_row(self, product_name, company, quantity, price, total):
        row_position = self.products_input.rowCount()
        self.products_input.insertRow(row_position)
        self.products_input.setRowHeight(row_position, 44)

        self.products_input.setItem(row_position, 0, QTableWidgetItem(str(product_name)))
        self.products_input.setItem(row_position, 1, QTableWidgetItem(str(company)))
        self.products_input.setItem(row_position, 2, QTableWidgetItem(str(quantity)))
        self.products_input.setItem(row_position, 3, QTableWidgetItem(f"{float(price):.2f}"))
        self.products_input.setItem(row_position, 4, QTableWidgetItem(f"{float(total):.2f}"))
        self.products_input.setCellWidget(row_position, 5, self._create_remove_button())

    def load_data(self):
        totals = get_total_counts() or {}
        self.total_products_input.setText(str(totals.get("total_products", 0)))
        self.total_customers_input.setText(str(totals.get("total_customers", 0)))
        self.total_invoices_input.setText(str(totals.get("total_invoices", 0)))

    def open_product_selection_dialog(self):
        self.product_selection_dialog.load_products()
        self.product_selection_dialog.exec()

    def fill_product_fields(self, product_data):
        self.product_name_input.blockSignals(True)
        try:
            self.product_name_input.setText(str(product_data["name"]))
        finally:
            self.product_name_input.blockSignals(False)

        self.company_input.setText(str(product_data["company"]))
        self.price_input.setText(str(product_data["price"]))
        self.quantity_input.setText("1")
        self.selected_product_stock = self._parse_int(str(product_data.get("quantity", 0)), 0)
        self.total_products_input.setText(str(self.selected_product_stock))
        self.update_total_price()

    def fill_product_data_by_name(self):
        product_name = self.product_name_input.text().strip()
        if not product_name:
            self.selected_product_stock = None
            return

        product = get_product_by_name(product_name)
        if product:
            self.product_name_input.blockSignals(True)
            try:
                self.product_name_input.setText(str(product.name))
            finally:
                self.product_name_input.blockSignals(False)

            self.company_input.setText(str(product.company))
            self.price_input.setText(str(product.sel_price))
            self.quantity_input.setText("1")
            self.selected_product_stock = self._parse_int(str(product.quantity), 0)
            self.total_products_input.setText(str(self.selected_product_stock))
            self.update_total_price()

    def add_item(self):
        product_name = self.product_name_input.text().strip()
        company = self.company_input.text().strip()
        if not product_name or not company:
            QMessageBox.warning(self, "Error", "Please fill in the product name or company.")
            return

        try:
            quantity = self._parse_int(self.quantity_input.text())
            price = self._parse_float(self.price_input.text())
        except ValueError:
            QMessageBox.warning(self, "Error", "Please enter valid numeric values for quantity and price.")
            return

        if quantity <= 0:
            QMessageBox.warning(self, "Error", "Quantity must be greater than zero.")
            return

        if self.selected_product_stock is not None:
            if quantity > self.selected_product_stock:
                QMessageBox.warning(self, "Error", "Quantity not available in stock.")
                return
            self.selected_product_stock -= quantity
            self.total_products_input.setText(str(self.selected_product_stock))

        total = round(price * quantity, 2)
        self._append_product_row(product_name, company, quantity, price, total)
        self.update_grand_total()
        self.products_input.setFocus()

    def update_total_price(self):
        try:
            price = self._parse_float(self.price_input.text(), 0.0)
            quantity = self._parse_int(self.quantity_input.text(), 1)
        except ValueError:
            self.total_input.setText("0.00")
            return
        total = round(price * quantity, 2)
        self.total_input.setText(f"{total:.2f}")

    def update_grand_total(self):
        grand_total = 0.0
        for row in range(self.products_input.rowCount()):
            total_item = self.products_input.item(row, 4)
            if total_item is not None:
                grand_total += self._parse_float(total_item.text(), 0.0)

        grand_total = round(grand_total, 2)
        self.grand_total_input.setText(f"{grand_total:.2f}")
        self.update_remaining_amount()

    def update_remaining_amount(self):
        try:
            grand_total = self._parse_float(self.grand_total_input.text(), 0.0)
            discount = self._parse_float(self.discount_input.text(), 0.0)
            receiving_amount = self._parse_float(self.receiving_amount_input.text(), 0.0)
        except ValueError:
            return
        remaining_amount = round(grand_total - discount - receiving_amount, 2)
        self.remaining_amount_input.setText(f"{remaining_amount:.2f}")

    def remove_item(self, btn):
        for row in range(self.products_input.rowCount()):
            cell_widget = self.products_input.cellWidget(row, 5)
            if cell_widget is btn or (cell_widget is not None and btn in cell_widget.findChildren(QPushButton)):
                self.products_input.removeRow(row)
                self.update_grand_total()
                break

    def clear_invoice(self):
        self.customer_name_input.clear()
        self.product_name_input.clear()
        self.company_input.clear()
        self.price_input.clear()
        self.quantity_input.clear()
        self.total_input.clear()
        self.discount_input.clear()
        self.receiving_amount_input.clear()
        self.grand_total_input.clear()
        self.remaining_amount_input.clear()
        self.selected_product_stock = None
        self.products_input.setRowCount(0)

    def _build_invoice_data(self, include_id=False):
        invoice_items = []
        for row in range(self.products_input.rowCount()):
            name_item = self.products_input.item(row, 0)
            company_item = self.products_input.item(row, 1)
            qty_item = self.products_input.item(row, 2)
            price_item = self.products_input.item(row, 3)
            total_item = self.products_input.item(row, 4)
            if not all([name_item, company_item, qty_item, price_item, total_item]):
                continue

            quantity = self._parse_int(qty_item.text())
            price = round(self._parse_float(price_item.text()), 2)
            total = round(self._parse_float(total_item.text()), 2)
            invoice_items.append({
                "product_name": name_item.text().strip(),
                "company": company_item.text().strip(),
                "quantity": quantity,
                "sell_price": price,
                "total_price": total,
            })

        grand_total = round(self._parse_float(self.grand_total_input.text(), 0.0), 2)
        if not invoice_items or grand_total <= 0:
            return None

        customer_name = self.customer_name_input.text().strip() or "N/N"
        invoice_date = self.current_date_input.date().toString("yyyy-MM-dd")
        discount = round(self._parse_float(self.discount_input.text(), 0.0), 2)
        receiving_amount = round(self._parse_float(self.receiving_amount_input.text(), 0.0), 2)
        remaining_amount = round(grand_total - discount - receiving_amount, 2)

        data = {
            "customer_name": customer_name,
            "current_date": invoice_date,
            "grand_total": grand_total,
            "discount": discount,
            "receiving_amount": receiving_amount,
            "remaining_amount": remaining_amount,
            "items": invoice_items,
        }
        if include_id and self.invoice is not None:
            data["id"] = self.invoice.id
        return data

    def save_invoice(self):
        try:
            invoice_data = self._build_invoice_data(include_id=False)
        except ValueError:
            QMessageBox.warning(self, "Error", "Please check numeric fields (discount, receiving amount).")
            return

        if not invoice_data:
            QMessageBox.warning(self, "Error", "Please add at least one product item before saving.")
            return

        reply = QMessageBox.question(
            self,
            "Save Invoice",
            "Want to create invoice!",
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            insert_invoice(invoice_data)
            self.save_invoice_pdf(invoice_data)
            self.clear_invoice()
            self.signal_created.emit()

    def save_invoice_pdf(self, invoice_data):
        output_dir = "pdf_invoices"
        os.makedirs(output_dir, exist_ok=True)
        reply = QMessageBox.question(
            self,
            "Save PDF",
            "Do you want to save this invoice as a PDF?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            try:
                save_invoice_as_pdf(invoice_data, output_dir)
                QMessageBox.information(self, "PDF Saved", "Invoice saved as PDF successfully.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to save PDF: {e}")

    def load_invoice_data(self):
        self.customer_name_input.setText(str(self.invoice.customer_name))
        if isinstance(self.invoice.current_date, str):
            invoice_date = datetime.strptime(self.invoice.current_date, "%Y-%m-%d").date()
            self.current_date_input.setDate(invoice_date)
        elif isinstance(self.invoice.current_date, datetime):
            self.current_date_input.setDate(self.invoice.current_date.date())

        self.discount_input.setText(str(self.invoice.discount))
        self.receiving_amount_input.setText(str(self.invoice.receiving_amount))
        self.grand_total_input.setText(str(self.invoice.grand_total))
        self.remaining_amount_input.setText(str(self.invoice.remaining_amount))

        self.products_input.setRowCount(0)
        for item in self.invoice.invoice_with_item:
            self._append_product_row(
                item.product_name,
                item.company,
                item.quantity,
                item.sell_price,
                item.total_price,
            )

        self.update_grand_total()

    def update_invoice(self):
        try:
            updated_invoice_data = self._build_invoice_data(include_id=True)
        except ValueError:
            QMessageBox.warning(self, "Error", "Please check numeric fields (discount, receiving amount).")
            return

        if not updated_invoice_data:
            QMessageBox.warning(self, "Error", "Please add at least one product item before updating.")
            return

        reply = QMessageBox.question(
            self,
            "Update Invoice",
            "You want to update this invoice?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            update_invoice(updated_invoice_data)
            self.save_invoice_pdf(updated_invoice_data)
            self.signal_created.emit()
            self.clear_invoice()