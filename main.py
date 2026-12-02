from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication
from show_data_windows.main_window import MainWindow
from db_config.db import engine, Base
import sys

APP_STYLESHEET = """
QWidget {
    background-color: #f4f6f9;
    color: #1e293b;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 13px;
}

QMainWindow {
    background-color: #f4f6f9;
}

QToolBar {
    background-color: #ffffff;
    border-bottom: 1px solid #cbd5e1;
    spacing: 8px;
    padding: 6px 10px;
}

QPushButton {
    background-color: #2563eb;
    color: #ffffff;
    border: none;
    border-radius: 6px;
    padding: 6px 14px;
    font-weight: 600;
}

QPushButton:hover {
    background-color: #1d4ed8;
}

QPushButton:pressed {
    background-color: #1e40af;
}

QComboBox, QLineEdit, QDateEdit {
    background-color: #ffffff;
    color: #0f172a;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 6px 10px;
}

QComboBox:focus, QLineEdit:focus, QDateEdit:focus {
    border: 1px solid #2563eb;
}

QTableWidget {
    background-color: #ffffff;
    alternate-background-color: #f8fafc;
    color: #0f172a;
    gridline-color: #e2e8f0;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    selection-background-color: #dbeafe;
    selection-color: #0f172a;
}

QTableWidget::item {
    padding: 8px 10px;
    border-bottom: 1px solid #e2e8f0;
}

QHeaderView::section {
    background-color: #1e293b;
    color: #ffffff;
    font-weight: 600;
    padding: 8px 10px;
    border: none;
    border-right: 1px solid #334155;
}
"""


def main():
    app = QApplication(sys.argv)

    app_font = QFont("Segoe UI", 10)
    app.setFont(app_font)
    app.setStyleSheet(APP_STYLESHEET)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    main()