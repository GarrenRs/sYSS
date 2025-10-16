import sqlite3
import os
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QTableWidget, QTableWidgetItem, QHeaderView
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

class StatCard(QFrame):
    """A custom widget to display a statistic in a card-like frame."""
    def __init__(self, title, value="0", object_name="StatCard"):
        super().__init__()
        self.setObjectName(object_name)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        
        layout = QVBoxLayout(self)
        
        self.title_label = QLabel(title)
        self.title_label.setObjectName("StatCardTitle")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.value_label = QLabel(value)
        self.value_label.setObjectName("StatCardValue")
        self.value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        layout.addWidget(self.title_label)
        layout.addWidget(self.value_label)

class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(25)
        
        # --- Page Title ---
        title = QLabel("لوحة التحكم")
        title_font = QFont("Cairo", 18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignRight)
        title.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        main_layout.addWidget(title)

        # --- Top Stats Cards ---
        stats_layout = QHBoxLayout()
        stats_layout.setDirection(QHBoxLayout.Direction.RightToLeft)
        stats_layout.setSpacing(20)

        self.sales_card = StatCard("إجمالي المبيعات اليومية", "0.00", "SalesCard")
        self.profit_card = StatCard("الأرباح الصافية اليومية", "0.00", "ProfitCard")
        self.low_stock_card = StatCard("منتجات منخفضة الكمية", "0", "LowStockCard")

        stats_layout.addWidget(self.sales_card)
        stats_layout.addWidget(self.profit_card)
        stats_layout.addWidget(self.low_stock_card)
        
        main_layout.addLayout(stats_layout)

        # --- Low Stock Table ---
        table_title = QLabel("المنتجات التي أوشكت على النفاد")
        table_title.setObjectName("DashboardTableTitle")
        table_title.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        table_title.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        
        self.low_stock_table = QTableWidget()
        self.low_stock_table.setColumnCount(3)
        # عكس ترتيب العناوين للتوافق مع RTL
        self.low_stock_table.setHorizontalHeaderLabels(["حد التنبيه", "الكمية الحالية", "اسم المنتج"])
        self.low_stock_table.setAlternatingRowColors(True)
        self.low_stock_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.low_stock_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.low_stock_table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.low_stock_table.horizontalHeader().setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.low_stock_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        
        main_layout.addWidget(table_title)
        main_layout.addWidget(self.low_stock_table)

    def refresh_data(self):
        """Fetches data from the database and updates the dashboard."""
        db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "database", "inventory.db"))
        currency = " $" # Default, should be loaded from settings
        
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()

            # Get currency from settings
            cursor.execute("SELECT currency FROM settings WHERE id = 1")
            res = cursor.fetchone()
            if res: currency = f" {res[0]}"

            # 1. Daily Sales and Profit
            cursor.execute("SELECT SUM(net_total), SUM(profit) FROM sales WHERE DATE(date) = DATE('now', 'localtime')")
            daily_stats = cursor.fetchone()
            daily_sales = daily_stats[0] if daily_stats and daily_stats[0] is not None else 0
            daily_profit = daily_stats[1] if daily_stats and daily_stats[1] is not None else 0
            self.sales_card.value_label.setText(f"{daily_sales:.2f}{currency}")
            self.profit_card.value_label.setText(f"{daily_profit:.2f}{currency}")

            # 2. Low Stock Count
            cursor.execute("SELECT COUNT(*) FROM products WHERE quantity <= min_alert")
            low_stock_count = cursor.fetchone()[0]
            self.low_stock_card.value_label.setText(str(low_stock_count))

            # 3. Low Stock Products Table
            self.low_stock_table.setRowCount(0)
            cursor.execute("SELECT name, quantity, min_alert FROM products WHERE quantity <= min_alert ORDER BY quantity ASC")
            low_stock_products = cursor.fetchall()
            
            for product in low_stock_products:
                row = self.low_stock_table.rowCount()
                self.low_stock_table.insertRow(row)
                
                # حد التنبيه - العمود 0
                alert_item = QTableWidgetItem(str(product[2]))
                alert_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.low_stock_table.setItem(row, 0, alert_item)
                
                # الكمية الحالية - العمود 1
                qty_item = QTableWidgetItem(str(product[1]))
                qty_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.low_stock_table.setItem(row, 1, qty_item)
                
                # اسم المنتج - العمود 2 (سيظهر في أقصى اليمين)
                name_item = QTableWidgetItem(str(product[0]))
                name_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.low_stock_table.setItem(row, 2, name_item)


            conn.close()
        except Exception as e:
            print(f"Error refreshing dashboard data: {e}")
            # Reset to defaults on error
            self.sales_card.value_label.setText(f"0.00{currency}")
            self.profit_card.value_label.setText(f"0.00{currency}")
            self.low_stock_card.value_label.setText("0")
            self.low_stock_table.setRowCount(0)

    def showEvent(self, event):
        """Override showEvent to refresh data every time the page is shown."""
        super().showEvent(event)
        self.refresh_data()
