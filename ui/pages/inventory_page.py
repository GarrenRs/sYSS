import sqlite3
import os
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                               QTableWidget, QTableWidgetItem, QLineEdit, QHeaderView,
                               QMessageBox)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont
import qtawesome as qta

class InventoryPage(QWidget):
    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        title_container = QWidget()
        title_layout = QHBoxLayout(title_container)
        title_layout.setContentsMargins(0, 0, 0, 0)
        title_layout.setDirection(QHBoxLayout.Direction.RightToLeft)

        title = QLabel("المخزون")
        title_font = QFont("Cairo", 16)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignRight)
        title_layout.addWidget(title)
        title_layout.addStretch()

        main_layout.addWidget(title_container)

        top_bar = QHBoxLayout()
        top_bar.setDirection(QHBoxLayout.Direction.RightToLeft)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("بحث في المخزون...")
        self.search_input.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.search_input.setAlignment(Qt.AlignmentFlag.AlignRight)
        search_font = QFont("Cairo", 11)
        self.search_input.setFont(search_font)
        self.search_input.textChanged.connect(self.search_inventory)

        refresh_btn = QPushButton("  تحديث")
        refresh_btn.setIcon(qta.icon('fa5s.sync', color='white'))
        refresh_btn.setIconSize(QSize(16, 16))
        refresh_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        refresh_btn_font = QFont("Cairo", 11)
        refresh_btn_font.setBold(True)
        refresh_btn.setFont(refresh_btn_font)
        refresh_btn.clicked.connect(self.load_inventory)

        top_bar.addWidget(self.search_input)
        top_bar.addWidget(refresh_btn)
        main_layout.addLayout(top_bar)

        self.table = QTableWidget()
        self.table.setColumnCount(7)
        # عكس ترتيب العناوين للتوافق مع RTL
        self.table.setHorizontalHeaderLabels([
            "التاريخ", "الملاحظات", "النوع", "الكمية بعد", "الكمية قبل", "المنتج", "ID"
        ])
        self.table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.table.horizontalHeader().setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        # تطبيق خط Cairo على الجدول
        table_font = QFont("Cairo", 11)
        self.table.setFont(table_font)
        self.table.horizontalHeader().setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)

        main_layout.addWidget(self.table)

        self.db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "database", "inventory.db"))

    def showEvent(self, event):
        super().showEvent(event)
        self.load_inventory()

    def load_inventory(self, search_term=""):
        self.table.setRowCount(0)
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            if search_term:
                cursor.execute("""
                    SELECT id, name, barcode, quantity, min_alert, last_update 
                    FROM products 
                    WHERE name LIKE ? OR barcode LIKE ?
                    ORDER BY quantity ASC
                """, (f'%{search_term}%', f'%{search_term}%'))
            else:
                cursor.execute("""
                    SELECT id, name, barcode, quantity, min_alert, last_update 
                    FROM products 
                    ORDER BY quantity ASC
                """)

            products = cursor.fetchall()

            for product in products:
                row = self.table.rowCount()
                self.table.insertRow(row)

                product_id, name, barcode, quantity, min_alert, last_update = product

                # تم عكس ترتيب العناصر لتتوافق مع العناوين المعكوسة
                self.table.setItem(row, 6, QTableWidgetItem(str(product_id)))
                self.table.setItem(row, 5, QTableWidgetItem(name))
                self.table.setItem(row, 4, QTableWidgetItem(barcode if barcode else ""))

                qty_item = QTableWidgetItem(str(quantity))
                qty_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                if quantity <= min_alert:
                    qty_item.setBackground(Qt.GlobalColor.yellow)
                self.table.setItem(row, 3, qty_item)

                alert_item = QTableWidgetItem(str(min_alert))
                alert_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row, 2, alert_item)

                status = "منخفض" if quantity <= min_alert else "متوفر"
                status_item = QTableWidgetItem(status)
                status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                if quantity <= min_alert:
                    status_item.setBackground(Qt.GlobalColor.red)
                    status_item.setForeground(Qt.GlobalColor.white)
                else:
                    status_item.setBackground(Qt.GlobalColor.green)
                    status_item.setForeground(Qt.GlobalColor.white)
                self.table.setItem(row, 1, status_item)

                update_item = QTableWidgetItem(last_update if last_update else "")
                update_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row, 0, update_item)

            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تحميل المخزون: {str(e)}")

    def search_inventory(self):
        search_term = self.search_input.text().strip()
        self.load_inventory(search_term)