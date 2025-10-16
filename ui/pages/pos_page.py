import sqlite3
import os
from datetime import datetime
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                               QTableWidget, QTableWidgetItem, QLineEdit, QMessageBox,
                               QHeaderView, QDoubleSpinBox, QSpinBox, QComboBox)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont
import qtawesome as qta

class POSPage(QWidget):
    def __init__(self):
        super().__init__()
        
        self.db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "database", "inventory.db"))
        self.cart_items = []
        
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        left_panel = QVBoxLayout()
        
        title = QLabel("نقطة البيع")
        title_font = QFont("Cairo", 18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignRight)
        title.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        left_panel.addWidget(title)
        
        search_layout = QHBoxLayout()
        search_layout.setDirection(QHBoxLayout.Direction.RightToLeft)
        
        self.barcode_input = QLineEdit()
        self.barcode_input.setPlaceholderText("أدخل الباركود أو ابحث عن منتج...")
        self.barcode_input.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.barcode_input.setAlignment(Qt.AlignmentFlag.AlignRight)
        barcode_font = QFont("Cairo", 11)
        self.barcode_input.setFont(barcode_font)
        self.barcode_input.returnPressed.connect(self.add_item_by_barcode)
        
        self.product_combo = QComboBox()
        self.product_combo.setEditable(True)
        self.product_combo.setMinimumHeight(35)
        self.product_combo.setMinimumWidth(250)
        self.product_combo.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        combo_font = QFont("Cairo", 11)
        self.product_combo.setFont(combo_font)
        # تطبيق الخط على QLineEdit الداخلي للـ ComboBox
        if self.product_combo.lineEdit():
            self.product_combo.lineEdit().setFont(combo_font)
            self.product_combo.lineEdit().setLayoutDirection(Qt.LayoutDirection.RightToLeft)
            self.product_combo.lineEdit().setAlignment(Qt.AlignmentFlag.AlignRight)
        self.load_products_to_combo()
        
        add_btn = QPushButton("  إضافة")
        add_btn.setIcon(qta.icon('fa5s.plus', color='white'))
        add_btn.setIconSize(QSize(16, 16))
        add_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        add_btn_font = QFont("Cairo", 11)
        add_btn_font.setBold(True)
        add_btn.setFont(add_btn_font)
        add_btn.clicked.connect(self.add_item_from_combo)
        
        barcode_label = QLabel("الباركود:")
        barcode_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        barcode_label_font = QFont("Cairo", 11)
        barcode_label.setFont(barcode_label_font)
        
        product_label = QLabel("المنتج:")
        product_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        product_label_font = QFont("Cairo", 11)
        product_label.setFont(product_label_font)
        
        search_layout.addWidget(barcode_label)
        search_layout.addWidget(self.barcode_input)
        search_layout.addWidget(product_label)
        search_layout.addWidget(self.product_combo)
        search_layout.addWidget(add_btn)
        left_panel.addLayout(search_layout)
        
        self.cart_table = QTableWidget()
        self.cart_table.setColumnCount(6)
        # عكس ترتيب العناوين للتوافق مع RTL
        self.cart_table.setHorizontalHeaderLabels([
            "حذف", "الربح", "المجموع", "الكمية", "سعر البيع", "المنتج"
        ])
        self.cart_table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.cart_table.horizontalHeader().setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.cart_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        # تطبيق خط Cairo على الجدول
        table_font = QFont("Cairo", 11)
        self.cart_table.setFont(table_font)
        self.cart_table.horizontalHeader().setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        self.cart_table.setAlternatingRowColors(True)
        self.cart_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        left_panel.addWidget(self.cart_table)
        
        main_layout.addLayout(left_panel, 3)
        
        right_panel = QVBoxLayout()
        
        summary_label = QLabel("ملخص الفاتورة")
        summary_label.setFont(title_font)
        summary_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_panel.addWidget(summary_label)
        
        self.total_label = QLabel("الإجمالي: 0.00")
        self.total_label.setFont(QFont("Cairo", 15, QFont.Weight.Bold))
        self.total_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.total_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        right_panel.addWidget(self.total_label)
        
        discount_layout = QHBoxLayout()
        discount_layout.setDirection(QHBoxLayout.Direction.RightToLeft)
        
        discount_label = QLabel("الخصم:")
        discount_label.setFont(QFont("Cairo", 12))
        discount_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        discount_layout.addWidget(discount_label)
        
        self.discount_input = QDoubleSpinBox()
        self.discount_input.setMaximum(999999.99)
        self.discount_input.setDecimals(2)
        self.discount_input.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.discount_input.setAlignment(Qt.AlignmentFlag.AlignRight)
        discount_input_font = QFont("Cairo", 11)
        self.discount_input.setFont(discount_input_font)
        self.discount_input.valueChanged.connect(self.update_totals)
        discount_layout.addWidget(self.discount_input)
        right_panel.addLayout(discount_layout)
        
        self.net_total_label = QLabel("الصافي: 0.00")
        self.net_total_label.setFont(QFont("Cairo", 18, QFont.Weight.Bold))
        self.net_total_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_panel.addWidget(self.net_total_label)
        
        self.profit_label = QLabel("الربح: 0.00")
        self.profit_label.setFont(QFont("Cairo", 15))
        self.profit_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_panel.addWidget(self.profit_label)
        
        right_panel.addStretch()
        
        complete_btn = QPushButton("  إتمام البيع")
        complete_btn.setMinimumHeight(55)
        complete_btn_font = QFont("Cairo", 15)
        complete_btn_font.setBold(True)
        complete_btn.setFont(complete_btn_font)
        complete_btn.setIcon(qta.icon('fa5s.check-circle', color='white'))
        complete_btn.setIconSize(QSize(24, 24))
        complete_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        complete_btn.clicked.connect(self.complete_sale)
        right_panel.addWidget(complete_btn)
        
        clear_btn = QPushButton("  مسح الكل")
        clear_btn.setMinimumHeight(45)
        clear_btn.setIcon(qta.icon('fa5s.eraser', color='white'))
        clear_btn.setIconSize(QSize(18, 18))
        clear_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        clear_btn.clicked.connect(self.clear_cart)
        right_panel.addWidget(clear_btn)
        
        main_layout.addLayout(right_panel, 1)
    
    def load_products_to_combo(self):
        self.product_combo.clear()
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT id, name FROM products ORDER BY name")
            products = cursor.fetchall()
            for pid, name in products:
                self.product_combo.addItem(name, pid)
            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تحميل المنتجات: {str(e)}")
    
    def add_item_by_barcode(self):
        barcode = self.barcode_input.text().strip()
        if not barcode:
            return
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, sell_price, buy_price, quantity FROM products WHERE barcode = ?", (barcode,))
            product = cursor.fetchone()
            conn.close()
            
            if product:
                if product[4] <= 0:
                    QMessageBox.warning(self, "تحذير", "المنتج غير متوفر في المخزون")
                    return
                self.add_to_cart(product[0], product[1], product[2], product[3], product[4])
                self.barcode_input.clear()
            else:
                QMessageBox.warning(self, "تحذير", "المنتج غير موجود")
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل البحث: {str(e)}")
    
    def add_item_from_combo(self):
        product_id = self.product_combo.currentData()
        if not product_id:
            return
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, sell_price, buy_price, quantity FROM products WHERE id = ?", (product_id,))
            product = cursor.fetchone()
            conn.close()
            
            if product:
                if product[4] <= 0:
                    QMessageBox.warning(self, "تحذير", "المنتج غير متوفر في المخزون")
                    return
                self.add_to_cart(product[0], product[1], product[2], product[3], product[4])
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل إضافة المنتج: {str(e)}")
    
    def add_to_cart(self, product_id, name, sell_price, buy_price, available_qty):
        for item in self.cart_items:
            if item['id'] == product_id:
                if item['quantity'] < available_qty:
                    item['quantity'] += 1
                    self.refresh_cart_table()
                    return
                else:
                    QMessageBox.warning(self, "تحذير", "الكمية المطلوبة غير متوفرة في المخزون")
                    return
        
        self.cart_items.append({
            'id': product_id,
            'name': name,
            'sell_price': sell_price,
            'buy_price': buy_price,
            'quantity': 1,
            'available_qty': available_qty
        })
        self.refresh_cart_table()
    
    def refresh_cart_table(self):
        self.cart_table.setRowCount(0)
        for item in self.cart_items:
            row = self.cart_table.rowCount()
            self.cart_table.insertRow(row)
            
            subtotal = item['sell_price'] * item['quantity']
            profit = (item['sell_price'] - item['buy_price']) * item['quantity']
            
            name_item = QTableWidgetItem(item['name'])
            name_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            self.cart_table.setItem(row, 0, name_item)
            
            price_item = QTableWidgetItem(f"{item['sell_price']:.2f}")
            price_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.cart_table.setItem(row, 1, price_item)
            
            qty_spinbox = QSpinBox()
            qty_spinbox.setMinimum(1)
            qty_spinbox.setMaximum(item['available_qty'])
            qty_spinbox.setValue(item['quantity'])
            qty_spinbox.valueChanged.connect(lambda val, idx=row: self.update_quantity(idx, val))
            self.cart_table.setCellWidget(row, 2, qty_spinbox)
            
            self.cart_table.setItem(row, 3, QTableWidgetItem(f"{subtotal:.2f}"))
            self.cart_table.setItem(row, 4, QTableWidgetItem(f"{profit:.2f}"))
            
            del_btn = QPushButton("  حذف")
            del_btn.setIcon(qta.icon('fa5s.trash', color='#f44336'))
            del_btn.setIconSize(QSize(14, 14))
            del_btn.clicked.connect(lambda checked, idx=row: self.remove_from_cart(idx))
            self.cart_table.setCellWidget(row, 5, del_btn)
        
        self.update_totals()
    
    def update_quantity(self, row, quantity):
        if row < len(self.cart_items):
            self.cart_items[row]['quantity'] = quantity
            subtotal = self.cart_items[row]['sell_price'] * quantity
            profit = (self.cart_items[row]['sell_price'] - self.cart_items[row]['buy_price']) * quantity
            self.cart_table.setItem(row, 3, QTableWidgetItem(f"{subtotal:.2f}"))
            self.cart_table.setItem(row, 4, QTableWidgetItem(f"{profit:.2f}"))
            self.update_totals()
    
    def remove_from_cart(self, row):
        if row < len(self.cart_items):
            del self.cart_items[row]
            self.refresh_cart_table()
    
    def update_totals(self):
        total = sum(item['sell_price'] * item['quantity'] for item in self.cart_items)
        discount = self.discount_input.value()
        net_total = max(0, total - discount)
        profit = sum((item['sell_price'] - item['buy_price']) * item['quantity'] for item in self.cart_items)
        
        self.total_label.setText(f"الإجمالي: {total:.2f}")
        self.net_total_label.setText(f"الصافي: {net_total:.2f}")
        self.profit_label.setText(f"الربح: {profit:.2f}")
    
    def complete_sale(self):
        if not self.cart_items:
            QMessageBox.warning(self, "تحذير", "السلة فارغة")
            return
        
        total = sum(item['sell_price'] * item['quantity'] for item in self.cart_items)
        discount = self.discount_input.value()
        net_total = max(0, total - discount)
        profit = sum((item['sell_price'] - item['buy_price']) * item['quantity'] for item in self.cart_items)
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO sales (total, discount, net_total, profit)
                VALUES (?, ?, ?, ?)
            """, (total, discount, net_total, profit))
            
            sale_id = cursor.lastrowid
            
            for item in self.cart_items:
                item_subtotal = item['sell_price'] * item['quantity']
                item_profit = (item['sell_price'] - item['buy_price']) * item['quantity']
                
                cursor.execute("""
                    INSERT INTO sale_items (sale_id, product_id, quantity, price, subtotal, profit)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (sale_id, item['id'], item['quantity'], item['sell_price'], item_subtotal, item_profit))
                
                cursor.execute("""
                    UPDATE products SET quantity = quantity - ? WHERE id = ?
                """, (item['quantity'], item['id']))
            
            conn.commit()
            conn.close()
            
            QMessageBox.information(self, "نجح", f"تمت عملية البيع بنجاح\nالإجمالي: {net_total:.2f}")
            self.clear_cart()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل إتمام البيع: {str(e)}")
    
    def clear_cart(self):
        self.cart_items.clear()
        self.discount_input.setValue(0)
        self.refresh_cart_table()
    
    def showEvent(self, event):
        super().showEvent(event)
        self.load_products_to_combo()
