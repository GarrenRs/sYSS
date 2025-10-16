import sys
import os
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt, QLocale
from PyQt6.QtGui import QFont, QFontDatabase

from ui.main_window import MainWindow
from database import initialize_database

def apply_font_recursively(widget, font):
    """تطبيق الخط على العنصر وجميع عناصره الفرعية"""
    widget.setFont(font)
    for child in widget.findChildren(QApplication.allWidgets().__class__):
        child.setFont(font)

def main():
    """Main function to run the application."""
    initialize_database()

    app = QApplication(sys.argv)

    app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

    locale = QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)
    locale.setNumberOptions(QLocale.NumberOption.OmitGroupSeparator)
    QLocale.setDefault(locale)

    # تحميل وتطبيق خط Cairo
    cairo_font = QFont("Segoe UI", 11)
    cairo_font_path = os.path.join(os.path.dirname(__file__), "fonts", "Cairo-Regular.ttf")
    if os.path.exists(cairo_font_path):
        font_id = QFontDatabase.addApplicationFont(cairo_font_path)
        if font_id != -1:
            font_families = QFontDatabase.applicationFontFamilies(font_id)
            if font_families:
                cairo_font = QFont(font_families[0], 11)
    
    app.setFont(cairo_font)

    main_window = MainWindow()
    
    # تطبيق الخط على جميع العناصر بشكل صريح
    apply_font_recursively(main_window, cairo_font)
    
    main_window.show()

    sys.exit(app.exec())

if __name__ == '__main__':
    print("Application starting...")
    main()
    print("Application finished.")
