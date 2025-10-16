from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QFrame, QButtonGroup, QSpacerItem, QSizePolicy, QHBoxLayout, QLabel
from PyQt6.QtGui import QIcon, QFont
from PyQt6.QtCore import QSize, Qt
import qtawesome as qta

class Sidebar(QWidget):
    def __init__(self):
        super().__init__()

        self.setFixedWidth(240)
        self.setObjectName("Sidebar")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 10, 0, 10)
        layout.setSpacing(8)

        button_data = [
            ("الواجهة الرئيسية", 'fa5s.tachometer-alt'),
            ("نقطة البيع", 'fa5s.cash-register'),
            ("المنتجات", 'fa5s.box'),
            ("الموردين", 'fa5s.truck'),
            ("المخزون", 'fa5s.warehouse'),
            ("المبيعات", 'fa5s.receipt'),
            ("التقارير", 'fa5s.chart-bar'),
            ("الإعدادات", 'fa5s.cog')
        ]

        button_font = QFont("Cairo", 11)
        button_font.setBold(True)

        self.button_group = QButtonGroup()
        self.button_group.setExclusive(True)

        buttons = []
        for text, icon_name in button_data:
            button_container = QWidget()
            button_layout = QHBoxLayout(button_container)
            button_layout.setContentsMargins(10, 5, 10, 5)
            button_layout.setSpacing(10)
            
            button = QPushButton(text)
            button.setFont(button_font)
            button.setCheckable(True)
            button.setMinimumHeight(50)
            button.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            
            icon_label = QLabel()
            icon_label.setPixmap(qta.icon(icon_name, color='white').pixmap(QSize(20, 20)))
            icon_label.setFixedSize(20, 20)
            
            button_layout.addStretch()
            button_layout.addWidget(button, 1)
            button_layout.addWidget(icon_label)
            
            self.button_group.addButton(button)
            layout.addWidget(button_container)
            buttons.append(button)

        self.dashboard_button = buttons[0]
        self.pos_button = buttons[1]
        self.products_button = buttons[2]
        self.suppliers_button = buttons[3]
        self.inventory_button = buttons[4]
        self.sales_button = buttons[5]
        self.reports_button = buttons[6]
        self.settings_button = buttons[7]

        self.dashboard_button.setChecked(True)

        layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        theme_container = QWidget()
        theme_layout = QHBoxLayout(theme_container)
        theme_layout.setContentsMargins(10, 5, 10, 5)
        theme_layout.setSpacing(10)
        
        self.theme_toggle_button = QPushButton("تبديل المظهر")
        self.theme_toggle_button.setFont(button_font)
        self.theme_toggle_button.setCheckable(False)
        self.theme_toggle_button.setMinimumHeight(50)
        self.theme_toggle_button.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.theme_toggle_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.theme_toggle_button.setObjectName("ThemeToggleButton")
        
        theme_icon_label = QLabel()
        theme_icon_label.setPixmap(qta.icon('fa5s.adjust', color='white').pixmap(QSize(20, 20)))
        theme_icon_label.setFixedSize(20, 20)
        
        theme_layout.addStretch()
        theme_layout.addWidget(self.theme_toggle_button, 1)
        theme_layout.addWidget(theme_icon_label)
        
        layout.addWidget(theme_container)