import sqlite3
import os
from datetime import datetime, timedelta
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                               QTableWidget, QTableWidgetItem, QHeaderView,
                               QMessageBox, QComboBox, QGroupBox)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont
import qtawesome as qta

class ReportsPage(QWidget):
    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        title = QLabel("التقارير والإحصائيات")
        title_font = QFont("Cairo", 18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignRight)
        title.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        main_layout.addWidget(title)

        filter_layout = QHBoxLayout()
        filter_layout.setDirection(QHBoxLayout.Direction.RightToLeft)
        filter_label = QLabel("الفترة الزمنية:")
        filter_label.setFont(QFont("Cairo", 12))
        filter_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        filter_layout.addWidget(filter_label)
        self.period_combo = QComboBox()
        self.period_combo.setMinimumWidth(180)
        self.period_combo.addItems([
            "اليوم", "آخر 7 أيام", "آخر 30 يوم", "آخر سنة", "الكل"
        ])
        self.period_combo.currentIndexChanged.connect(self.load_reports)
        filter_layout.addWidget(self.period_combo)
        filter_layout.addStretch()

        refresh_btn = QPushButton("  تحديث")
        refresh_btn.setIcon(qta.icon('fa5s.sync', color='white'))
        refresh_btn.setIconSize(QSize(16, 16))
        refresh_btn.clicked.connect(self.load_reports)
        filter_layout.addWidget(refresh_btn)
        main_layout.addLayout(filter_layout)

        summary_group = QGroupBox("ملخص الفترة")
        summary_layout = QHBoxLayout(summary_group)

        self.total_sales_label = QLabel("إجمالي المبيعات: 0.00")
        self.total_sales_label.setFont(QFont("Cairo", 13, QFont.Weight.Bold))
        self.total_sales_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.total_profit_label = QLabel("إجمالي الأرباح: 0.00")
        self.total_profit_label.setFont(QFont("Cairo", 13, QFont.Weight.Bold))
        self.total_profit_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.sales_count_label = QLabel("عدد الفواتير: 0")
        self.sales_count_label.setFont(QFont("Cairo", 13, QFont.Weight.Bold))
        self.sales_count_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        summary_layout.addWidget(self.total_sales_label)
        summary_layout.addWidget(self.total_profit_label)
        summary_layout.addWidget(self.sales_count_label)
        summary_layout.addStretch()
        main_layout.addWidget(summary_group)

        top_products_group = QGroupBox("أكثر المنتجات مبيعاً")
        top_products_layout = QVBoxLayout(top_products_group)

        self.top_products_table = QTableWidget()
        self.top_products_table.setColumnCount(4)
        self.top_products_table.setHorizontalHeaderLabels([
            "الربح", "إجمالي المبيعات", "الكمية المباعة", "اسم المنتج"
        ])
        self.top_products_table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.top_products_table.horizontalHeader().setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.top_products_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.top_products_table.setAlternatingRowColors(True)
        self.top_products_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.top_products_table.setMaximumHeight(250)
        top_products_layout.addWidget(self.top_products_table)
        main_layout.addWidget(top_products_group)

        daily_sales_group = QGroupBox("المبيعات اليومية")
        daily_sales_layout = QVBoxLayout(daily_sales_group)

        self.daily_sales_table = QTableWidget()
        self.daily_sales_table.setColumnCount(4)
        self.daily_sales_table.setHorizontalHeaderLabels([
            "الربح", "إجمالي المبيعات", "عدد الفواتير", "التاريخ"
        ])
        self.daily_sales_table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.daily_sales_table.horizontalHeader().setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.daily_sales_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.daily_sales_table.setAlternatingRowColors(True)
        self.daily_sales_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        daily_sales_layout.addWidget(self.daily_sales_table)
        main_layout.addWidget(daily_sales_group)

        self.db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "database", "inventory.db"))

    def showEvent(self, event):
        super().showEvent(event)
        self.load_reports()

    def get_date_filter(self):
        period = self.period_combo.currentText()
        today = datetime.now().date()

        if period == "اليوم":
            return today.strftime('%Y-%m-%d'), today.strftime('%Y-%m-%d')
        elif period == "آخر 7 أيام":
            start_date = (today - timedelta(days=7)).strftime('%Y-%m-%d')
            return start_date, today.strftime('%Y-%m-%d')
        elif period == "آخر 30 يوم":
            start_date = (today - timedelta(days=30)).strftime('%Y-%m-%d')
            return start_date, today.strftime('%Y-%m-%d')
        elif period == "آخر سنة":
            start_date = (today - timedelta(days=365)).strftime('%Y-%m-%d')
            return start_date, today.strftime('%Y-%m-%d')
        else:
            return None, None

    def load_reports(self):
        start_date, end_date = self.get_date_filter()

        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            if start_date and end_date:
                cursor.execute("""
                    SELECT COUNT(*), SUM(net_total), SUM(profit)
                    FROM sales
                    WHERE DATE(date) BETWEEN ? AND ?
                """, (start_date, end_date))
            else:
                cursor.execute("""
                    SELECT COUNT(*), SUM(net_total), SUM(profit)
                    FROM sales
                """)

            summary = cursor.fetchone()
            count = summary[0] if summary[0] else 0
            total_sales = summary[1] if summary[1] else 0
            total_profit = summary[2] if summary[2] else 0

            self.sales_count_label.setText(f"عدد الفواتير: {count}")
            self.total_sales_label.setText(f"إجمالي المبيعات: {total_sales:.2f}")
            self.total_profit_label.setText(f"إجمالي الأرباح: {total_profit:.2f}")

            self.top_products_table.setRowCount(0)
            if start_date and end_date:
                cursor.execute("""
                    SELECT p.name, SUM(si.quantity), SUM(si.subtotal), SUM(si.profit)
                    FROM sale_items si
                    JOIN products p ON si.product_id = p.id
                    JOIN sales s ON si.sale_id = s.id
                    WHERE DATE(s.date) BETWEEN ? AND ?
                    GROUP BY p.name
                    ORDER BY SUM(si.quantity) DESC
                    LIMIT 10
                """, (start_date, end_date))
            else:
                cursor.execute("""
                    SELECT p.name, SUM(si.quantity), SUM(si.subtotal), SUM(si.profit)
                    FROM sale_items si
                    JOIN products p ON si.product_id = p.id
                    GROUP BY p.name
                    ORDER BY SUM(si.quantity) DESC
                    LIMIT 10
                """)

            top_products = cursor.fetchall()
            for product in top_products:
                row = self.top_products_table.rowCount()
                self.top_products_table.insertRow(row)

                # Adjusting item insertion order to match reversed headers
                name_item = QTableWidgetItem(product[0])
                name_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.top_products_table.setItem(row, 3, name_item) # Last column

                quantity_item = QTableWidgetItem(str(int(product[1])))
                quantity_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.top_products_table.setItem(row, 2, quantity_item) # Second to last column

                subtotal_item = QTableWidgetItem(f"{product[2]:.2f}")
                subtotal_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.top_products_table.setItem(row, 1, subtotal_item) # Second column

                profit_item = QTableWidgetItem(f"{product[3]:.2f}")
                profit_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.top_products_table.setItem(row, 0, profit_item) # First column


            self.daily_sales_table.setRowCount(0)
            if start_date and end_date:
                cursor.execute("""
                    SELECT DATE(date), COUNT(*), SUM(net_total), SUM(profit)
                    FROM sales
                    WHERE DATE(date) BETWEEN ? AND ?
                    GROUP BY DATE(date)
                    ORDER BY DATE(date) DESC
                """, (start_date, end_date))
            else:
                cursor.execute("""
                    SELECT DATE(date), COUNT(*), SUM(net_total), SUM(profit)
                    FROM sales
                    GROUP BY DATE(date)
                    ORDER BY DATE(date) DESC
                    LIMIT 30
                """)

            daily_sales = cursor.fetchall()
            for sale in daily_sales:
                row = self.daily_sales_table.rowCount()
                self.daily_sales_table.insertRow(row)

                # Adjusting item insertion order to match reversed headers
                date_item = QTableWidgetItem(sale[0])
                date_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.daily_sales_table.setItem(row, 3, date_item) # Last column

                count_item = QTableWidgetItem(str(sale[1]))
                count_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.daily_sales_table.setItem(row, 2, count_item) # Second to last column

                total_item = QTableWidgetItem(f"{sale[2]:.2f}")
                total_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.daily_sales_table.setItem(row, 1, total_item) # Second column

                profit_item = QTableWidgetItem(f"{sale[3]:.2f}")
                profit_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.daily_sales_table.setItem(row, 0, profit_item) # First column


            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تحميل التقارير: {str(e)}")