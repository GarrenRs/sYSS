import sqlite3
import os
from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QStackedWidget, QApplication, QGraphicsOpacityEffect
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve

from .sidebar import Sidebar
from .pages.dashboard_page import DashboardPage
from .pages.pos_page import POSPage
from .pages.products_page import ProductsPage
from .pages.suppliers_page import SuppliersPage
from .pages.inventory_page import InventoryPage
from .pages.sales_page import SalesPage
from .pages.reports_page import ReportsPage
from .pages.settings_page import SettingsPage
from .themes import get_light_theme, get_dark_theme

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("نظام إدارة المبيعات والمخزون المحلي – Local Sales & Inventory Pro")
        self.setGeometry(100, 100, 1280, 720)
        self.current_theme = "light"
        self.is_animating = False

        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.sidebar = Sidebar()
        self.sidebar.setObjectName("Sidebar")
        main_layout.addWidget(self.sidebar)

        self.stacked_widget = QStackedWidget()
        main_layout.addWidget(self.stacked_widget)
        
        self.opacity_effect = QGraphicsOpacityEffect(self.stacked_widget)
        self.stacked_widget.setGraphicsEffect(self.opacity_effect)
        self.opacity_effect.setOpacity(1.0)
        
        self.dashboard_page = DashboardPage()
        self.pos_page = POSPage()
        self.products_page = ProductsPage()
        self.suppliers_page = SuppliersPage()
        self.inventory_page = InventoryPage()
        self.sales_page = SalesPage()
        self.reports_page = ReportsPage()
        self.settings_page = SettingsPage()

        self.pages = {
            "dashboard": self.dashboard_page,
            "pos": self.pos_page,
            "products": self.products_page,
            "suppliers": self.suppliers_page,
            "inventory": self.inventory_page,
            "sales": self.sales_page,
            "reports": self.reports_page,
            "settings": self.settings_page,
        }

        for page in self.pages.values():
            self.stacked_widget.addWidget(page)

        self.sidebar.dashboard_button.clicked.connect(lambda: self.switch_page(self.dashboard_page))
        self.sidebar.pos_button.clicked.connect(lambda: self.switch_page(self.pos_page))
        self.sidebar.products_button.clicked.connect(lambda: self.switch_page(self.products_page))
        self.sidebar.suppliers_button.clicked.connect(lambda: self.switch_page(self.suppliers_page))
        self.sidebar.inventory_button.clicked.connect(lambda: self.switch_page(self.inventory_page))
        self.sidebar.sales_button.clicked.connect(lambda: self.switch_page(self.sales_page))
        self.sidebar.reports_button.clicked.connect(lambda: self.switch_page(self.reports_page))
        self.sidebar.settings_button.clicked.connect(lambda: self.switch_page(self.settings_page))
        self.sidebar.theme_toggle_button.clicked.connect(self.toggle_theme)
        
        self.settings_page.settings_updated.connect(self.on_settings_updated)

        self.load_settings()
        self.apply_theme()

    def switch_page(self, target_widget):
        if self.stacked_widget.currentWidget() == target_widget or self.is_animating:
            return

        self.is_animating = True
        
        self.fade_out_animation = QPropertyAnimation(self.opacity_effect, b"opacity")
        self.fade_out_animation.setDuration(150)
        self.fade_out_animation.setStartValue(1.0)
        self.fade_out_animation.setEndValue(0.0)
        self.fade_out_animation.setEasingCurve(QEasingCurve.Type.InQuad)
        
        self.fade_out_animation.finished.connect(lambda: self._finalize_switch(target_widget))
        self.fade_out_animation.start()

    def _finalize_switch(self, target_widget):
        self.stacked_widget.setCurrentWidget(target_widget)
        
        self.fade_in_animation = QPropertyAnimation(self.opacity_effect, b"opacity")
        self.fade_in_animation.setDuration(150)
        self.fade_in_animation.setStartValue(0.0)
        self.fade_in_animation.setEndValue(1.0)
        self.fade_in_animation.setEasingCurve(QEasingCurve.Type.OutQuad)
        
        self.fade_in_animation.finished.connect(self.on_animation_finished)
        self.fade_in_animation.start()

    def on_animation_finished(self):
        self.is_animating = False

    def get_db_path(self):
        """Helper method to get database path"""
        return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "database", "inventory.db"))

    def load_settings(self):
        try:
            conn = sqlite3.connect(self.get_db_path())
            cursor = conn.cursor()
            cursor.execute("SELECT dark_mode FROM settings WHERE id = 1")
            result = cursor.fetchone()
            if result and result[0] == 1:
                self.current_theme = "dark"
            else:
                self.current_theme = "light"
            conn.close()
        except Exception as e:
            print(f"Error loading settings: {e}")
            self.current_theme = "light"

    def save_settings(self):
        dark_mode_value = 1 if self.current_theme == "dark" else 0
        try:
            conn = sqlite3.connect(self.get_db_path())
            cursor = conn.cursor()
            cursor.execute("UPDATE settings SET dark_mode = ? WHERE id = 1", (dark_mode_value,))
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Error saving settings: {e}")

    def toggle_theme(self):
        if self.current_theme == "light":
            self.current_theme = "dark"
        else:
            self.current_theme = "light"
        
        self.apply_theme()
        self.save_settings()

    def apply_theme(self):
        if self.current_theme == "dark":
            stylesheet = get_dark_theme()
        else:
            stylesheet = get_light_theme()
        QApplication.instance().setStyleSheet(stylesheet)
    
    def on_settings_updated(self):
        self.load_settings()
        self.apply_theme()
        self.dashboard_page.refresh_data()

if __name__ == '__main__':
    import sys
    app = QApplication(sys.argv)
    app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
