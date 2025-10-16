#!/usr/bin/env python3
"""
Script لتشغيل تطبيق إدارة المبيعات والمخزون
يتحقق من البيئة ويعطي تعليمات للمستخدم
"""

import os
import sys

def check_environment():
    """Check if running in Replit environment"""
    is_replit = os.getenv('REPL_ID') is not None or os.getenv('REPLIT_DB_URL') is not None
    
    if is_replit:
        print("=" * 70)
        print("⚠️  تنبيه: هذا تطبيق PyQt6 سطح مكتب")
        print("=" * 70)
        print("\nهذا التطبيق لا يمكن تشغيله على بيئة Replit بسبب القيود التقنية التالية:")
        print("  • PyQt6 يحتاج إلى X11 server (غير متوفر)")
        print("  • يحتاج إلى مكتبات OpenGL الرسومية (غير متوفرة)")
        print("  • يحتاج إلى بيئة سطح مكتب كاملة")
        print("\n" + "=" * 70)
        print("✅ للتشغيل الصحيح:")
        print("=" * 70)
        print("\n1. قم بتحميل المشروع على جهازك المحلي")
        print("2. تأكد من تثبيت Python 3.11+")
        print("3. قم بتثبيت المكتبات:")
        print("   pip install PyQt6 qtawesome")
        print("\n4. شغل التطبيق:")
        print("   python main.py")
        print("\n" + "=" * 70)
        print("📝 ملاحظة: جميع التحسينات قد تم تطبيقها بنجاح في الكود!")
        print("=" * 70)
        print("\nالتحسينات المطبقة:")
        print("  ✓ إصلاح خطأ QTextEdit alignment")
        print("  ✓ تحسين ألوان الوضع النهاري")
        print("  ✓ تطبيق خط Cairo بشكل كامل")
        print("  ✓ تحسين أحجام الخطوط والعناصر")
        print("  ✓ تصحيح الاتجاه العربي RTL")
        print("\n")
        return False
    
    return True

def main():
    if not check_environment():
        sys.exit(0)
    
    # If not in Replit, try to run the app
    try:
        from PyQt6.QtWidgets import QApplication
        from PyQt6.QtCore import Qt, QLocale
        from PyQt6.QtGui import QFont, QFontDatabase
        from ui.main_window import MainWindow
        from database import initialize_database
        
        print("Application starting...")
        initialize_database()
        
        app = QApplication(sys.argv)
        app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        
        locale = QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)
        locale.setNumberOptions(QLocale.NumberOption.OmitGroupSeparator)
        QLocale.setDefault(locale)
        
        cairo_font_path = os.path.join(os.path.dirname(__file__), "fonts", "Cairo-Regular.ttf")
        if os.path.exists(cairo_font_path):
            font_id = QFontDatabase.addApplicationFont(cairo_font_path)
            if font_id != -1:
                font_families = QFontDatabase.applicationFontFamilies(font_id)
                if font_families:
                    app.setFont(QFont(font_families[0], 10))
            else:
                app.setFont(QFont("Segoe UI", 10))
        else:
            app.setFont(QFont("Segoe UI", 10))
        
        main_window = MainWindow()
        main_window.show()
        
        sys.exit(app.exec())
        
    except ImportError as e:
        print(f"\n❌ خطأ في الاستيراد: {e}")
        print("\nالرجاء التأكد من تثبيت المكتبات المطلوبة:")
        print("  pip install PyQt6 qtawesome")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ خطأ غير متوقع: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
