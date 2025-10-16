import sqlite3
import os
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                               QTableWidget, QTableWidgetItem, QLineEdit, QDialog,
                               QFormLayout, QMessageBox, QHeaderView, QTextEdit)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont
import qtawesome as qta

class SupplierDialog(QDialog):
    def __init__(self, parent=None, supplier_data=None):
        super().__init__(parent)
        self.setWindowTitle("إضافة مورد" if supplier_data is None else "تعديل مورد")
        self.setMinimumWidth(400)
        self.supplier_data = supplier_data

        layout = QFormLayout(self)

        self.name_input = QLineEdit()
        self.phone_input = QLineEdit()
        self.email_input = QLineEdit()
        self.address_input = QTextEdit()
        self.address_input.setMaximumHeight(80)

        if supplier_data:
            self.name_input.setText(supplier_data.get('name', ''))
            self.phone_input.setText(supplier_data.get('phone', ''))
            self.email_input.setText(supplier_data.get('email', ''))
            self.address_input.setPlainText(supplier_data.get('address', ''))

        layout.addRow("اسم المورد:", self.name_input)
        layout.addRow("رقم الهاتف:", self.phone_input)
        layout.addRow("البريد الإلكتروني:", self.email_input)
        layout.addRow("العنوان:", self.address_input)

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
            'phone': self.phone_input.text().strip(),
            'email': self.email_input.text().strip(),
            'address': self.address_input.toPlainText().strip()
        }

class SuppliersPage(QWidget):
    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        title = QLabel("إدارة الموردين")
        title_font = QFont("Cairo", 18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignRight)
        title.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        main_layout.addWidget(title)

        top_bar = QHBoxLayout()
        top_bar.setDirection(QHBoxLayout.Direction.RightToLeft)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("بحث عن مورد...")
        self.search_input.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.search_input.setAlignment(Qt.AlignmentFlag.AlignRight)
        search_font = QFont("Cairo", 11)
        self.search_input.setFont(search_font)
        self.search_input.textChanged.connect(self.search_suppliers)

        add_btn = QPushButton("  إضافة مورد جديد")
        add_btn.setIcon(qta.icon('fa5s.plus-circle', color='white'))
        add_btn.setIconSize(QSize(18, 18))
        add_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        add_btn_font = QFont("Cairo", 11)
        add_btn_font.setBold(True)
        add_btn.setFont(add_btn_font)
        add_btn.clicked.connect(self.add_supplier)

        top_bar.addWidget(self.search_input)
        top_bar.addWidget(add_btn)
        main_layout.addLayout(top_bar)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        # عكس ترتيب العناوين للتوافق مع RTL
        self.table.setHorizontalHeaderLabels([
            "الإجراءات", "العنوان", "البريد الإلكتروني", "الهاتف", "الاسم", "ID"
        ])
        self.table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.table.horizontalHeader().setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        # تطبيق خط Cairo على الجدول
        table_font = QFont("Cairo", 11)
        self.table.setFont(table_font)
        self.table.horizontalHeader().setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        self.table.setColumnWidth(0, 80) # كان العمود 5
        self.table.setColumnWidth(1, 200) # كان العمود 4
        self.table.setColumnWidth(2, 200) # كان العمود 3
        self.table.setColumnWidth(3, 150) # كان العمود 2
        self.table.setColumnWidth(4, 80) # كان العمود 1
        self.table.setColumnWidth(5, 180) # كان العمود 0
        self.table.verticalHeader().setDefaultSectionSize(55)
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)

        main_layout.addWidget(self.table)

        self.db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "database", "inventory.db"))

    def showEvent(self, event):
        super().showEvent(event)
        self.load_suppliers()

    def load_suppliers(self, search_term=""):
        self.table.setRowCount(0)
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            if search_term:
                cursor.execute("""
                    SELECT id, name, phone, email, address 
                    FROM suppliers 
                    WHERE name LIKE ? OR phone LIKE ? OR email LIKE ?
                    ORDER BY id DESC
                """, (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%'))
            else:
                cursor.execute("SELECT id, name, phone, email, address FROM suppliers ORDER BY id DESC")

            suppliers = cursor.fetchall()

            for supplier in suppliers:
                row = self.table.rowCount()
                self.table.insertRow(row)

                # عكس ترتيب البيانات في الجدول لتتوافق مع العناوين المعكوسة
                data_to_display = list(supplier)[::-1]

                for col, value in enumerate(data_to_display):
                    item = QTableWidgetItem(str(value) if value else "")
                    # ضبط المحاذاة بناءً على العمود الأصلي (قبل العكس)
                    original_col_index = 5 - col # الحصول على فهرس العمود الأصلي
                    if original_col_index in [1, 4]:  # اسم المورد والعنوان (في الترتيب الأصلي)
                        item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                    else:
                        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    self.table.setItem(row, col, item)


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

                edit_btn.clicked.connect(lambda checked, s_id=supplier[0]: self.edit_supplier(s_id))
                delete_btn.clicked.connect(lambda checked, s_id=supplier[0]: self.delete_supplier(s_id))

                btn_layout.addWidget(edit_btn)
                btn_layout.addWidget(delete_btn)

                # وضع عناصر التحكم في العمود الأخير (الإجراءات)
                self.table.setCellWidget(row, 0, btn_widget)

            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تحميل الموردين: {str(e)}")

    def search_suppliers(self):
        search_term = self.search_input.text().strip()
        self.load_suppliers(search_term)

    def add_supplier(self):
        dialog = SupplierDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            if not data['name']:
                QMessageBox.warning(self, "تحذير", "يجب إدخال اسم المورد")
                return

            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO suppliers (name, phone, email, address)
                    VALUES (?, ?, ?, ?)
                """, (data['name'], data['phone'], data['email'], data['address']))
                conn.commit()
                conn.close()
                self.load_suppliers()
                QMessageBox.information(self, "نجح", "تمت إضافة المورد بنجاح")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل إضافة المورد: {str(e)}")

    def edit_supplier(self, supplier_id):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM suppliers WHERE id = ?", (supplier_id,))
            supplier = cursor.fetchone()
            conn.close()

            if not supplier:
                return

            supplier_data = {
                'name': supplier[1],
                'phone': supplier[2] or '',
                'email': supplier[3] or '',
                'address': supplier[4] or ''
            }

            dialog = SupplierDialog(self, supplier_data)
            if dialog.exec() == QDialog.DialogCode.Accepted:
                data = dialog.get_data()
                if not data['name']:
                    QMessageBox.warning(self, "تحذير", "يجب إدخال اسم المورد")
                    return

                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE suppliers 
                    SET name=?, phone=?, email=?, address=?
                    WHERE id=?
                """, (data['name'], data['phone'], data['email'], data['address'], supplier_id))
                conn.commit()
                conn.close()
                self.load_suppliers()
                QMessageBox.information(self, "نجح", "تم تحديث المورد بنجاح")
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تعديل المورد: {str(e)}")

    def delete_supplier(self, supplier_id):
        reply = QMessageBox.question(self, "تأكيد الحذف", 
                                      "هل أنت متأكد من حذف هذا المورد؟",
                                      QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                cursor.execute("DELETE FROM suppliers WHERE id = ?", (supplier_id,))
                conn.commit()
                conn.close()
                self.load_suppliers()
                QMessageBox.information(self, "نجح", "تم حذف المورد بنجاح")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل حذف المورد: {str(e)}")