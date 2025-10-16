import sqlite3
import os
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                               QComboBox, QLineEdit, QGroupBox, QFormLayout,
                               QMessageBox, QCheckBox, QSpinBox)
from PyQt6.QtCore import Qt, QSize, pyqtSignal
from PyQt6.QtGui import QFont
import qtawesome as qta

class SettingsPage(QWidget):
    settings_updated = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        title = QLabel("الإعدادات")
        title_font = QFont("Cairo", 18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignmentFlag.AlignRight)
        title.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        main_layout.addWidget(title)
        
        business_group = QGroupBox("معلومات المتجر")
        business_group.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        business_layout = QFormLayout(business_group)
        business_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        
        self.business_name_input = QLineEdit()
        self.business_name_input.setPlaceholderText("اسم المتجر أو الشركة")
        self.business_name_input.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.business_name_input.setAlignment(Qt.AlignmentFlag.AlignRight)
        input_font = QFont("Cairo", 11)
        self.business_name_input.setFont(input_font)
        
        label_font = QFont("Cairo", 11)
        label_font.setBold(True)
        business_name_label = QLabel("اسم المتجر:")
        business_name_label.setFont(label_font)
        business_name_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        business_layout.addRow(business_name_label, self.business_name_input)
        
        main_layout.addWidget(business_group)
        
        currency_group = QGroupBox("العملة")
        currency_group.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        currency_layout = QFormLayout(currency_group)
        currency_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        
        self.currency_combo = QComboBox()
        self.currency_combo.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        combo_font = QFont("Cairo", 11)
        self.currency_combo.setFont(combo_font)
        currencies = [
            ("$ - دولار أمريكي", "$"),
            ("€ - يورو", "€"),
            ("£ - جنيه إسترليني", "£"),
            ("ر.س - ريال سعودي", "ر.س"),
            ("د.إ - درهم إماراتي", "د.إ"),
            ("د.ك - دينار كويتي", "د.ك"),
            ("د.ب - دينار بحريني", "د.ب"),
            ("ر.ع - ريال عماني", "ر.ع"),
            ("ر.ق - ريال قطري", "ر.ق"),
            ("د.أ - دينار أردني", "د.أ"),
            ("ل.ل - ليرة لبنانية", "ل.ل"),
            ("ج.م - جنيه مصري", "ج.م"),
            ("د.ع - دينار عراقي", "د.ع"),
            ("ل.س - ليرة سورية", "ل.س"),
            ("د.ل - دينار ليبي", "د.ل"),
            ("د.ت - دينار تونسي", "د.ت"),
            ("د.ج - دينار جزائري", "د.ج"),
            ("د.م - درهم مغربي", "د.م"),
            ("ر.ي - ريال يمني", "ر.ي"),
            ("ج.س - جنيه سوداني", "ج.س"),
            ("ش.ص - شيكل إسرائيلي", "ش.ص")
        ]
        
        for display, symbol in currencies:
            self.currency_combo.addItem(display, symbol)
        
        currency_label = QLabel("العملة المستخدمة:")
        currency_label.setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        currency_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        currency_layout.addRow(currency_label, self.currency_combo)
        
        main_layout.addWidget(currency_group)
        
        display_group = QGroupBox("العرض والواجهة")
        display_group.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        display_layout = QFormLayout(display_group)
        display_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        
        self.rtl_checkbox = QCheckBox("تفعيل الاتجاه من اليمين لليسار (RTL)")
        self.rtl_checkbox.setChecked(True)
        self.rtl_checkbox.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        checkbox_font = QFont("Cairo", 11)
        self.rtl_checkbox.setFont(checkbox_font)
        
        rtl_label = QLabel("الاتجاه:")
        rtl_label.setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        rtl_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        display_layout.addRow(rtl_label, self.rtl_checkbox)
        
        self.dark_mode_checkbox = QCheckBox("الوضع الداكن")
        self.dark_mode_checkbox.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.dark_mode_checkbox.setFont(checkbox_font)
        
        dark_mode_label = QLabel("المظهر:")
        dark_mode_label.setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        dark_mode_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        display_layout.addRow(dark_mode_label, self.dark_mode_checkbox)
        
        main_layout.addWidget(display_group)
        
        inventory_group = QGroupBox("إعدادات المخزون")
        inventory_group.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        inventory_layout = QFormLayout(inventory_group)
        inventory_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        
        self.default_min_alert = QSpinBox()
        self.default_min_alert.setMinimum(1)
        self.default_min_alert.setMaximum(1000)
        self.default_min_alert.setValue(5)
        self.default_min_alert.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.default_min_alert.setAlignment(Qt.AlignmentFlag.AlignRight)
        spinbox_font = QFont("Cairo", 11)
        self.default_min_alert.setFont(spinbox_font)
        
        alert_label = QLabel("حد التنبيه الافتراضي:")
        alert_label.setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        alert_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        inventory_layout.addRow(alert_label, self.default_min_alert)
        
        self.low_stock_alert = QCheckBox("تنبيهات المخزون المنخفض")
        self.low_stock_alert.setChecked(True)
        self.low_stock_alert.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.low_stock_alert.setFont(QFont("Cairo", 11))
        
        stock_alert_label = QLabel("التنبيهات:")
        stock_alert_label.setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        stock_alert_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        inventory_layout.addRow(stock_alert_label, self.low_stock_alert)
        
        main_layout.addWidget(inventory_group)
        
        sales_group = QGroupBox("إعدادات المبيعات")
        sales_group.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        sales_layout = QFormLayout(sales_group)
        sales_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        
        self.tax_rate = QSpinBox()
        self.tax_rate.setMinimum(0)
        self.tax_rate.setMaximum(100)
        self.tax_rate.setSuffix(" %")
        self.tax_rate.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.tax_rate.setAlignment(Qt.AlignmentFlag.AlignRight)
        tax_font = QFont("Cairo", 11)
        self.tax_rate.setFont(tax_font)
        
        tax_label = QLabel("نسبة الضريبة:")
        tax_label.setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        tax_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        sales_layout.addRow(tax_label, self.tax_rate)
        
        self.auto_print_receipt = QCheckBox("طباعة الفاتورة تلقائياً")
        self.auto_print_receipt.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.auto_print_receipt.setFont(QFont("Cairo", 11))
        
        print_label = QLabel("الطباعة:")
        print_label.setFont(QFont("Cairo", 11, QFont.Weight.Bold))
        print_label.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        sales_layout.addRow(print_label, self.auto_print_receipt)
        
        main_layout.addWidget(sales_group)
        
        main_layout.addStretch()
        
        button_layout = QHBoxLayout()
        button_layout.setDirection(QHBoxLayout.Direction.RightToLeft)
        
        save_btn = QPushButton("  حفظ الإعدادات")
        save_btn.setIcon(qta.icon('fa5s.save', color='white'))
        save_btn.setIconSize(QSize(20, 20))
        save_btn.setMinimumHeight(45)
        save_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        save_btn_font = QFont()
        save_btn_font.setPointSize(12)
        save_btn_font.setBold(True)
        save_btn.setFont(save_btn_font)
        save_btn.clicked.connect(self.save_settings)
        
        reset_btn = QPushButton("  إعادة تعيين")
        reset_btn.setIcon(qta.icon('fa5s.undo', color='white'))
        reset_btn.setIconSize(QSize(18, 18))
        reset_btn.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        reset_btn.clicked.connect(self.load_settings)
        
        button_layout.addWidget(save_btn)
        button_layout.addWidget(reset_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
        
        self.db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "database", "inventory.db"))
    
    def showEvent(self, event):
        super().showEvent(event)
        self.load_settings()
    
    def load_settings(self):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("SELECT business_name, currency, dark_mode, rtl_enabled FROM settings WHERE id = 1")
            settings = cursor.fetchone()
            
            if settings:
                self.business_name_input.setText(settings[0] or "")
                
                currency_symbol = settings[1] or "$"
                index = self.currency_combo.findData(currency_symbol)
                if index >= 0:
                    self.currency_combo.setCurrentIndex(index)
                
                self.dark_mode_checkbox.setChecked(settings[2] == 1)
                self.rtl_checkbox.setChecked(settings[3] == 1)
            
            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل تحميل الإعدادات: {str(e)}")
    
    def save_settings(self):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            business_name = self.business_name_input.text().strip()
            currency = self.currency_combo.currentData()
            dark_mode = 1 if self.dark_mode_checkbox.isChecked() else 0
            rtl_enabled = 1 if self.rtl_checkbox.isChecked() else 0
            
            cursor.execute("""
                UPDATE settings 
                SET business_name = ?, currency = ?, dark_mode = ?, rtl_enabled = ?
                WHERE id = 1
            """, (business_name, currency, dark_mode, rtl_enabled))
            
            conn.commit()
            conn.close()
            
            self.settings_updated.emit()
            
            QMessageBox.information(self, "نجح", "تم حفظ الإعدادات بنجاح\nقد تحتاج لإعادة تشغيل التطبيق لرؤية بعض التغييرات")
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل حفظ الإعدادات: {str(e)}")
