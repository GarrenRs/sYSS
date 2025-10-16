import sqlite3
import os
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                               QTableWidget, QTableWidgetItem, QLineEdit, QDialog,
                               QFormLayout, QMessageBox, QHeaderView, QDoubleSpinBox, QSpinBox)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont
import qtawesome as qta

class ProductDialog(QDialog):
    def __init__(self, parent=None, product_data=None):
        super().__init__(parent)
        self.setWindowTitle("إضافة منتج" if product_data is None else "تعديل منتج")
        self.setMinimumWidth(400)
        self.product_data = product_data

        layout = QFormLayout(self)

        self.name_input = QLineEdit()
        self.barcode_input = QLineEdit()
        self.buy_price_input = QDoubleSpinBox()
        self.buy_price_input.setMaximum(999999.99)
        self.buy_price_input.setDecimals(2)
        self.sell_price_input = QDoubleSpinBox()
        self.sell_price_input.setMaximum(999999.99)
        self.sell_price_input.setDecimals(2)
        self.quantity_input = QSpinBox()
        self.quantity_input.setMaximum(999999)
        self.min_alert_input = QSpinBox()
        self.min_alert_input.setMaximum(999999)
        self.min_alert_input.setValue(5)

        if product_data:
            self.name_input.setText(product_data.get('name', ''))
            self.barcode_input.setText(product_data.get('barcode', ''))
            self.buy_price_input.setValue(product_data.get('buy_price', 0))
            self.sell_price_input.setValue(product_data.get('sell_price', 0))
            self.quantity_input.setValue(product_data.get('quantity', 0))
            self.min_alert_input.setValue(product_data.get('min_alert', 5))

        layout.addRow("اسم المنتج:", self.name_input)
        layout.addRow("الباركود:", self.barcode_input)
        layout.addRow("سعر الشراء:", self.buy_price_input)
        layout.addRow("سعر البيع:", self.sell_price_input)
        layout.addRow("الكمية:", self.quantity_input)
        layout.addRow("حد التنبيه:", self.min_alert_input)

        btn_layout = QHBoxLayout()
        save_btn = QPushButton("  حفظ")
        save_btn.setIcon(qta.icon('fa5s.save', color='#4CAF50'))
        cancel_btn = QPushButton("  إلغاء")
        cancel_btn.setIcon(qta.icon('fa5s.times', color='#f44336'))
        save_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(save_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addRow(btn_layout)

    def get_data(self):
        return {
            'name': self.name_input.text().strip(),
            'barcode': self.barcode_input.text().strip(),
            'buy_price': self.buy_price_input.value(),
            'sell_price': self.sell_price_input.value(),
            'quantity': self.quantity_input.value(),
            'min_alert': self.min_alert_input.value()
        }

class ProductsPage(QWidget):
    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        title = QLabel("إدارة المنتجات")
        title_font = QFont("Cairo", 18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignRight)
        title.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        main_layout.addWidget(title)

        top_bar = QHBoxLayout()
        top_bar.setDirection(QHBoxLayout.Direction.RightToLeft)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("بحث عن منتج...")
        self.search_input.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.search_input.setAlignment(Qt.AlignmentFlag.AlignRight)
        search_font = QFont("Cairo", 11)
        self.search_input.setFont(search_font)
        self.search_input.textChanged.connect(self.search_products)

        add_btn = QPushButton("  إضافة منتج جديد")
        add_btn.setIcon(qta.icon('fa5s.plus-circle', color='white'))
        add_btn.setIconSize(QSize(18, 18))
        add_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        add_btn_font = QFont("Cairo", 11)
        add_btn_font.setBold(True)
        add_btn.setFont(add_btn_font)
        add_btn.clicked.connect(self.add_product)

        top_bar.addWidget(self.search_input)
        top_bar.addWidget(add_btn)
        main_layout.addLayout(top_bar)

        self.table = QTableWidget()
        self.table.setColumnCount(8)
        # عكس ترتيب العناوين للتوافق مع RTL
        self.table.setHorizontalHeaderLabels([
            "الإجراءات", "المورد", "حد التنبيه", "الكمية", "سعر البيع",
            "سعر الشراء", "الباركود", "الاسم", "ID"
        ])
        self.table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.table.horizontalHeader().setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        # تطبيق خط Cairo على الجدول
        table_font = QFont("Cairo", 11)
        self.table.setFont(table_font)
        self.table.horizontalHeader().setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        self.table.setColumnWidth(0, 80)
        self.table.setColumnWidth(2, 150)
        self.table.setColumnWidth(3, 120)
        self.table.setColumnWidth(4, 120)
        self.table.setColumnWidth(5, 100)
        self.table.setColumnWidth(6, 120)
        self.table.setColumnWidth(7, 180)
        self.table.verticalHeader().setDefaultSectionSize(55)
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)

        main_layout.addWidget(self.table)

        self.db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "database", "inventory.db"))

    def showEvent(self, event):
        super().showEvent(event)
        self.load_products()

    def load_products(self, search_term=""):
        self.table.setRowCount(0)
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            if search_term:
                cursor.execute("""
                    SELECT id, name, barcode, buy_price, sell_price, quantity, min_alert 
                    FROM products 
                    WHERE name LIKE ? OR barcode LIKE ?
                    ORDER BY id DESC
                """, (f'%{search_term}%', f'%{search_term}%'))
            else:
                cursor.execute("""
                    SELECT id, name, barcode, buy_price, sell_price, quantity, min_alert 
                    FROM products 
                    ORDER BY id DESC
                """)

            products = cursor.fetchall()

            # عكس ترتيب البيانات لتتوافق مع العناوين المعكوسة
            products = products[::-1]


            for product in products:
                row = self.table.rowCount()
                self.table.insertRow(row)

                # ترتيب البيانات لإدخالها في الجدول بالترتيب الجديد
                ordered_product_data = [
                    product[7] if len(product) > 7 else "", # الإجراءات (سيتم إضافتها كـ widget)
                    "", # المورد (غير موجود في قاعدة البيانات الحالية)
                    product[6], # حد التنبيه
                    product[5], # الكمية
                    product[4], # سعر البيع
                    product[3], # سعر الشراء
                    product[2], # الباركود
                    product[1], # اسم المنتج
                    product[0]  # ID
                ]

                for col, value in enumerate(ordered_product_data):
                    if col == 0: # عمود الإجراءات
                        btn_widget = QWidget()
                        btn_layout = QHBoxLayout(btn_widget)
                        btn_layout.setContentsMargins(2, 2, 2, 2)
                        btn_layout.setSpacing(5)
                        btn_layout.setDirection(QHBoxLayout.Direction.RightToLeft)

                        edit_btn = QPushButton("تعديل  ")
                        edit_btn.setIcon(qta.icon('fa5s.edit', color='#2196F3'))
                        edit_btn.setIconSize(QSize(16, 16))
                        edit_btn.setMinimumWidth(80)
                        edit_btn.setMinimumHeight(40)
                        edit_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

                        delete_btn = QPushButton("حذف  ")
                        delete_btn.setIcon(qta.icon('fa5s.trash', color='#f44336'))
                        delete_btn.setIconSize(QSize(16, 16))
                        delete_btn.setMinimumWidth(70)
                        delete_btn.setMinimumHeight(40)
                        delete_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

                        edit_btn.clicked.connect(lambda checked, p_id=product[0]: self.edit_product(p_id))
                        delete_btn.clicked.connect(lambda checked, p_id=product[0]: self.delete_product(p_id))

                        btn_layout.addWidget(edit_btn)
                        btn_layout.addWidget(delete_btn)
                        self.table.setCellWidget(row, col, btn_widget)
                    else:
                        item = QTableWidgetItem(str(value))
                        if col == 7:  # اسم المنتج (العمود السابع الآن)
                            item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                        else:
                            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                        self.table.setItem(row, col, item)


            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تحميل المنتجات: {str(e)}")

    def search_products(self):
        search_term = self.search_input.text().strip()
        self.load_products(search_term)

    def add_product(self):
        dialog = ProductDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            if not data['name']:
                QMessageBox.warning(self, "تحذير", "يجب إدخال اسم المنتج")
                return

            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO products (name, barcode, buy_price, sell_price, quantity, min_alert)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (data['name'], data['barcode'], data['buy_price'], 
                      data['sell_price'], data['quantity'], data['min_alert']))
                conn.commit()
                conn.close()
                self.load_products()
                QMessageBox.information(self, "نجح", "تمت إضافة المنتج بنجاح")
            except sqlite3.IntegrityError:
                QMessageBox.warning(self, "تحذير", "الباركود مستخدم من قبل")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل إضافة المنتج: {str(e)}")

    def edit_product(self, product_id):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
            product = cursor.fetchone()
            conn.close()

            if not product:
                return

            product_data = {
                'name': product[1],
                'barcode': product[2],
                'buy_price': product[3],
                'sell_price': product[4],
                'quantity': product[5],
                'min_alert': product[6]
            }

            dialog = ProductDialog(self, product_data)
            if dialog.exec() == QDialog.DialogCode.Accepted:
                data = dialog.get_data()
                if not data['name']:
                    QMessageBox.warning(self, "تحذير", "يجب إدخال اسم المنتج")
                    return

                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE products 
                    SET name=?, barcode=?, buy_price=?, sell_price=?, quantity=?, min_alert=?
                    WHERE id=?
                """, (data['name'], data['barcode'], data['buy_price'], 
                      data['sell_price'], data['quantity'], data['min_alert'], product_id))
                conn.commit()
                conn.close()
                self.load_products()
                QMessageBox.information(self, "نجح", "تم تحديث المنتج بنجاح")
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تعديل المنتج: {str(e)}")

    def delete_product(self, product_id):
        reply = QMessageBox.question(self, "تأكيد الحذف", 
                                      "هل أنت متأكد من حذف هذا المنتج؟",
                                      QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
                conn.commit()
                conn.close()
                self.load_products()
                QMessageBox.information(self, "نجح", "تم حذف المنتج بنجاح")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل حذف المنتج: {str(e)}")