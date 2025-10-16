import sqlite3
import os
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                               QTableWidget, QTableWidgetItem, QLineEdit, QHeaderView,
                               QMessageBox, QDialog, QTextEdit)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont
import qtawesome as qta

class SaleDetailsDialog(QDialog):
    def __init__(self, sale_id, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"تفاصيل فاتورة رقم {sale_id}")
        self.setMinimumSize(600, 400)
        self.sale_id = sale_id

        layout = QVBoxLayout(self)

        self.db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "database", "inventory.db"))

        info_label = QLabel()
        info_label.setFont(QFont("Cairo", 12))
        info_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        layout.addWidget(info_label)

        items_table = QTableWidget()
        items_table.setColumnCount(5)
        items_table.setHorizontalHeaderLabels([
            "المنتج", "السعر", "الكمية", "المجموع", "الربح"
        ])
        items_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        items_table.setAlternatingRowColors(True)
        items_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        layout.addWidget(items_table)

        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            cursor.execute("""
                SELECT date, total, discount, net_total, profit 
                FROM sales WHERE id = ?
            """, (sale_id,))
            sale = cursor.fetchone()

            if sale:
                info_label.setText(
                    f"التاريخ: {sale[0]}\n"
                    f"الإجمالي: {sale[1]:.2f}\n"
                    f"الخصم: {sale[2]:.2f}\n"
                    f"الصافي: {sale[3]:.2f}\n"
                    f"الربح: {sale[4]:.2f}"
                )

            cursor.execute("""
                SELECT p.name, si.price, si.quantity, si.subtotal, si.profit
                FROM sale_items si
                JOIN products p ON si.product_id = p.id
                WHERE si.sale_id = ?
            """, (sale_id,))
            items = cursor.fetchall()

            for item in items:
                row = items_table.rowCount()
                items_table.insertRow(row)
                for col, value in enumerate(item):
                    cell = QTableWidgetItem(str(value))
                    cell.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    items_table.setItem(row, col, cell)

            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تحميل التفاصيل: {str(e)}")

        close_btn = QPushButton("  إغلاق")
        close_btn.setIcon(qta.icon('fa5s.times', color='#f44336'))
        close_btn.setIconSize(QSize(16, 16))
        close_btn.clicked.connect(self.close)
        layout.addWidget(close_btn)

class SalesPage(QWidget):
    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        title_container = QWidget()
        title_layout = QHBoxLayout(title_container)
        title_layout.setContentsMargins(0, 0, 0, 0)
        title_layout.setDirection(QHBoxLayout.Direction.RightToLeft)

        title = QLabel("سجل المبيعات")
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
        self.search_input.setPlaceholderText("بحث برقم الفاتورة...")
        self.search_input.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.search_input.setAlignment(Qt.AlignmentFlag.AlignRight)
        search_font = QFont("Cairo", 11)
        self.search_input.setFont(search_font)
        self.search_input.textChanged.connect(self.search_sales)

        refresh_btn = QPushButton("  تحديث")
        refresh_btn.setIcon(qta.icon('fa5s.sync', color='white'))
        refresh_btn.setIconSize(QSize(16, 16))
        refresh_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        refresh_btn_font = QFont("Cairo", 11)
        refresh_btn_font.setBold(True)
        refresh_btn.setFont(refresh_btn_font)
        refresh_btn.clicked.connect(self.load_sales)

        top_bar.addWidget(self.search_input)
        top_bar.addWidget(refresh_btn)
        main_layout.addLayout(top_bar)

        self.table = QTableWidget()
        self.table.setColumnCount(7)
        # عكس ترتيب العناوين للتوافق مع RTL
        self.table.setHorizontalHeaderLabels([
            "التفاصيل", "الربح", "الصافي", "الخصم", "الإجمالي", "التاريخ", "ID"
        ])
        self.table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.table.horizontalHeader().setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        # تطبيق خط Cairo على الجدول
        table_font = QFont("Cairo", 11)
        self.table.setFont(table_font)
        self.table.horizontalHeader().setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        self.table.setColumnWidth(0, 150) # Adjusted width for "التفاصيل"
        self.table.setColumnWidth(1, 120) # Adjusted width for "الربح"
        self.table.setColumnWidth(2, 120) # Adjusted width for "الصافي"
        self.table.setColumnWidth(3, 100) # Adjusted width for "الخصم"
        self.table.setColumnWidth(4, 120) # Adjusted width for "الإجمالي"
        self.table.setColumnWidth(5, 120) # Adjusted width for "التاريخ"
        self.table.setColumnWidth(6, 120) # Adjusted width for "ID"
        self.table.verticalHeader().setDefaultSectionSize(55)
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)

        main_layout.addWidget(self.table)

        self.db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "database", "inventory.db"))

    def showEvent(self, event):
        super().showEvent(event)
        self.load_sales()

    def load_sales(self, search_term=""):
        self.table.setRowCount(0)
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            if search_term:
                cursor.execute("""
                    SELECT id, date, total, discount, net_total, profit 
                    FROM sales 
                    WHERE id LIKE ?
                    ORDER BY id DESC
                """, (f'%{search_term}%',))
            else:
                cursor.execute("""
                    SELECT id, date, total, discount, net_total, profit 
                    FROM sales 
                    ORDER BY id DESC
                """)

            sales = cursor.fetchall()

            for sale in sales:
                row = self.table.rowCount()
                self.table.insertRow(row)

                # Populate cells in the correct order according to the reversed header
                # Sale tuple: (id, date, total, discount, net_total, profit)
                # Header order: ("التفاصيل", "الربح", "الصافي", "الخصم", "الإجمالي", "التاريخ", "ID")
                
                # ID
                item_id = QTableWidgetItem(str(sale[0]))
                item_id.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row, 6, item_id) # Column 6 for ID

                # Date
                item_date = QTableWidgetItem(str(sale[1]))
                item_date.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row, 5, item_date) # Column 5 for Date

                # Total
                item_total = QTableWidgetItem(f"{sale[2]:.2f}")
                item_total.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row, 4, item_total) # Column 4 for Total

                # Discount
                item_discount = QTableWidgetItem(f"{sale[3]:.2f}")
                item_discount.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row, 3, item_discount) # Column 3 for Discount

                # Net Total
                item_net_total = QTableWidgetItem(f"{sale[4]:.2f}")
                item_net_total.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row, 2, item_net_total) # Column 2 for Net Total

                # Profit
                item_profit = QTableWidgetItem(f"{sale[5]:.2f}")
                item_profit.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row, 1, item_profit) # Column 1 for Profit

                btn_widget = QWidget()
                btn_layout = QHBoxLayout(btn_widget)
                btn_layout.setContentsMargins(2, 2, 2, 2)
                btn_layout.setSpacing(5)
                btn_layout.setDirection(QHBoxLayout.Direction.RightToLeft)

                details_btn = QPushButton("التفاصيل  ")
                details_btn.setIcon(qta.icon('fa5s.info-circle', color='#2196F3'))
                details_btn.setIconSize(QSize(16, 16))
                details_btn.setMinimumWidth(110)
                details_btn.setMinimumHeight(40)
                details_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
                details_btn.clicked.connect(lambda checked, s_id=sale[0]: self.show_details(s_id))

                btn_layout.addWidget(details_btn)
                self.table.setCellWidget(row, 0, btn_widget) # Column 0 for Details button

            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تحميل المبيعات: {str(e)}")

    def search_sales(self):
        search_term = self.search_input.text().strip()
        self.load_sales(search_term)

    def show_details(self, sale_id):
        dialog = SaleDetailsDialog(sale_id, self)
        dialog.exec()