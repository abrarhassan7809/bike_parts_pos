# app_theme.py

from PySide6.QtWidgets import QHeaderView, QPushButton, QTableWidget

APP_STYLESHEET = """
QMainWindow, QWidget {
    background-color: #f4f7f9;
    color: #0f172a;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 12pt;
}

QToolBar {
    background-color: #ffffff;
    border-bottom: 1px solid #cbd5e1;
    spacing: 8px;
    padding: 6px 10px;
}

QPushButton {
    background-color: #1e3a5f;
    color: #ffffff;
    border: none;
    border-radius: 6px;
    padding: 6px 14px;
    font-size: 12pt;
    font-weight: 600;
}

QPushButton:hover {
    background-color: #2b507e;
}

QPushButton:pressed {
    background-color: #152943;
}

QComboBox, QLineEdit, QDateEdit, QLabel {
    font-size: 12pt;
}

QComboBox, QLineEdit, QDateEdit {
    background-color: #ffffff;
    color: #0f172a;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 6px 10px;
}

QComboBox:focus, QLineEdit:focus, QDateEdit:focus {
    border: 1.5px solid #1e3a5f;
}

QComboBox QAbstractItemView {
    background-color: #ffffff;
    color: #0f172a;
    font-size: 12pt;
    selection-background-color: #dbeafe;
    selection-color: #0f172a;
}

/* Tables & Table Data */
QTableWidget {
    background-color: #ffffff;
    alternate-background-color: #f8fafc;
    color: #0f172a;
    gridline-color: #cbd5e1;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    font-size: 12pt;
    selection-background-color: #dbeafe;
    selection-color: #0f172a;
}

QTableWidget::item {
    color: #0f172a;
    padding: 6px 8px;
    font-size: 12pt;
}

QTableWidget::item:selected {
    background-color: #dbeafe;
    color: #0f172a;
}

/* Buttons inside Table Cells */
QTableWidget QPushButton {
    background-color: #1e3a5f;
    color: #ffffff;
    border: none;
    border-radius: 4px;
    padding: 2px 8px;
    margin: 0px 3px;
    font-size: 11pt;
    font-weight: 600;
    min-width: 60px;
    min-height: 24px;
    max-height: 26px;
}

QTableWidget QPushButton:hover {
    background-color: #2b507e;
}

QTableWidget QPushButton:pressed {
    background-color: #152943;
}

QHeaderView::section {
    background-color: #1e3a5f;
    color: #ffffff;
    font-size: 12pt;
    font-weight: bold;
    padding: 8px;
    border: none;
    border-right: 1px solid #335580;
}
"""

TABLE_STYLESHEET = """
QTableWidget {
    background-color: #ffffff;
    alternate-background-color: #f8fafc;
    color: #0f172a;
    gridline-color: #cbd5e1;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    font-size: 12pt;
    selection-background-color: #dbeafe;
    selection-color: #0f172a;
}

QTableWidget::item {
    color: #0f172a;
    padding: 6px 8px;
    font-size: 12pt;
}

QTableWidget::item:selected {
    background-color: #dbeafe;
    color: #0f172a;
}

QTableWidget QPushButton {
    background-color: #1e3a5f;
    color: #ffffff;
    border: none;
    border-radius: 4px;
    padding: 2px 8px;
    margin: 0px 3px;
    font-size: 11pt;
    font-weight: 600;
    min-width: 60px;
    min-height: 24px;
    max-height: 26px;
}

QTableWidget QPushButton:hover {
    background-color: #2b507e;
}

QTableWidget QPushButton:pressed {
    background-color: #152943;
}

QHeaderView::section {
    background-color: #1e3a5f;
    color: #ffffff;
    font-size: 12pt;
    font-weight: bold;
    padding: 8px;
    border: none;
    border-right: 1px solid #335580;
}
"""


def configure_table(table: QTableWidget, row_height: int = 36, button_height: int = 24, stretch_columns: bool = True):
    table.setAlternatingRowColors(True)

    v_header = table.verticalHeader()
    v_header.setMinimumSectionSize(row_height)
    v_header.setDefaultSectionSize(row_height)

    table.setSizeAdjustPolicy(QTableWidget.AdjustToContents)

    h_header = table.horizontalHeader()
    h_header.setStretchLastSection(True)
    if stretch_columns:
        h_header.setSectionResizeMode(QHeaderView.Stretch)

    for row in range(table.rowCount()):
        table.setRowHeight(row, row_height)
        for col in range(table.columnCount()):
            widget = table.cellWidget(row, col)
            if isinstance(widget, QPushButton):
                widget.setFixedHeight(button_height)