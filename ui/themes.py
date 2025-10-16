
"""
ملف تنسيق QSS لتطبيق PyQt6 بنسختين (فاتح / داكن)
مستوحى من تصميم Material Design وواجهة الأنظمة الإدارية الحديثة.
"""

def get_light_theme():
    return """
    /*-----Main Window-----*/
    QMainWindow {
        background-color: #f5f7fa;
    }

    /*-----Sidebar-----*/
    #Sidebar {
        background-color: #ffffff;
        border-right: 1px solid #e0e0e0;
    }
    
    #Sidebar QPushButton {
        background-color: transparent;
        border: none;
        color: #37474f;
        padding: 8px 15px;
        font-size: 14px;
        font-weight: 600;
        border-radius: 8px;
        text-align: center;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    #Sidebar QPushButton:hover {
        background-color: #e3f2fd;
    }

    #Sidebar QPushButton:checked {
        background-color: #bbdefb;
        color: #0d47a1;
    }
    
    #Sidebar QLabel {
        color: #37474f;
        background-color: transparent;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    #Sidebar QWidget:hover QLabel {
        color: #0d47a1;
    }

    /*-----Content Pages-----*/
    QWidget {
        background-color: #f9fafb;
        color: #1a1a1a;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
        font-size: 11pt;
    }

    QLabel {
        color: #1a1a1a;
        font-size: 12pt;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QDialog {
        background-color: #f9fafb;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QDialog QLabel {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QDialog QLineEdit, QDialog QTextEdit, QDialog QSpinBox, QDialog QDoubleSpinBox {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QDialog QPushButton {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QMessageBox {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QMessageBox QLabel {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QMessageBox QPushButton {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    QLineEdit, QSpinBox, QDoubleSpinBox {
        background-color: #ffffff;
        border: 2px solid #b0bec5;
        border-radius: 6px;
        padding: 10px;
        font-size: 12pt;
        color: #1a1a1a;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
        qproperty-alignment: AlignRight;
    }
    
    QTextEdit {
        background-color: #ffffff;
        border: 2px solid #b0bec5;
        border-radius: 6px;
        padding: 10px;
        font-size: 12pt;
        color: #1a1a1a;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QComboBox {
        background-color: #ffffff;
        border: 2px solid #b0bec5;
        border-radius: 6px;
        padding: 10px;
        font-size: 12pt;
        color: #1a1a1a;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    QLineEdit:focus, QTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus {
        border: 1px solid #42a5f5;
    }

    QPushButton {
        background-color: #1976d2;
        color: #ffffff;
        border: none;
        padding: 12px 24px;
        font-size: 12pt;
        font-weight: bold;
        border-radius: 6px;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    QPushButton:hover {
        background-color: #1565c0;
    }
    
    QPushButton:disabled {
        background-color: #e0e0e0;
        color: #9e9e9e;
    }

    /*-----Tables-----*/
    QTableView, QTableWidget {
        background-color: #ffffff;
        border: 1px solid #e0e0e0;
        border-radius: 6px;
        selection-background-color: #bbdefb;
        selection-color: #1a1a1a;
        gridline-color: #e0e0e0;
        alternate-background-color: #f5f7fa;
        font-size: 11pt;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    QTableView::item, QTableWidget::item {
        padding: 10px;
        border: none;
        color: #1a1a1a;
    }

    QTableView::item:selected, QTableWidget::item:selected {
        background-color: #bbdefb;
        color: #1a1a1a;
    }

    QTableView::item:selected:active, QTableWidget::item:selected:active {
        background-color: #90caf9;
        color: #1a1a1a;
    }

    QHeaderView::section {
        background-color: #1976d2;
        padding: 12px;
        border: none;
        font-weight: 700;
        color: #ffffff;
        text-align: center;
        font-size: 12pt;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    QHeaderView::section:horizontal {
        border-left: 1px solid #1565c0;
    }

    /*-----Scroll Bars-----*/
    QScrollBar:vertical {
        border: none;
        background: #e0e0e0;
        width: 10px;
        margin: 0;
    }
    QScrollBar::handle:vertical {
        background: #b0bec5;
        min-height: 20px;
        border-radius: 5px;
    }
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
        height: 0px;
    }

    QScrollBar:horizontal {
        border: none;
        background: #e0e0e0;
        height: 10px;
        margin: 0;
    }
    QScrollBar::handle:horizontal {
        background: #b0bec5;
        min-width: 20px;
        border-radius: 5px;
    }
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
        width: 0px;
    }

    /*-----Dashboard-----*/
    #StatCard {
        border-radius: 10px;
        padding: 20px;
    }
    #StatCardTitle {
        font-size: 13pt;
        color: #ffffff;
        font-weight: bold;
        background-color: transparent;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    #StatCardValue {
        font-size: 24pt;
        font-weight: bold;
        color: #ffffff;
        background-color: transparent;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    #SalesCard {
        background-color: #1976d2;
    }
    #ProfitCard {
        background-color: #388e3c;
    }
    #LowStockCard {
        background-color: #f57c00;
    }
    #DashboardTableTitle {
        font-size: 16pt;
        font-weight: bold;
        color: #1a1a1a;
        margin-top: 10px;
        background-color: transparent;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    /*-----QComboBox Dropdown-----*/
    QComboBox QAbstractItemView {
        background-color: #ffffff;
        selection-background-color: #bbdefb;
        selection-color: #1a1a1a;
        border: 2px solid #b0bec5;
        font-size: 12pt;
        color: #1a1a1a;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
        padding: 8px;
    }

    QComboBox::drop-down {
        border: none;
        width: 30px;
        subcontrol-origin: padding;
        subcontrol-position: center right;
    }
    
    QComboBox::down-arrow {
        width: 12px;
        height: 12px;
    }

    /*-----QGroupBox-----*/
    QGroupBox {
        border: 2px solid #b0bec5;
        border-radius: 6px;
        margin-top: 12px;
        padding-top: 12px;
        font-weight: bold;
        color: #1a1a1a;
        font-size: 12pt;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    QGroupBox::title {
        subcontrol-origin: margin;
        subcontrol-position: top right;
        right: 10px;
        padding: 0 8px;
        color: #1976d2;
    }
    """


def get_dark_theme():
    return """
    /*-----Main Window-----*/
    QMainWindow {
        background-color: #121212;
    }

    /*-----Sidebar-----*/
    #Sidebar {
        background-color: #1e1e1e;
        border-right: 1px solid #2c2c2c;
    }
    
    #Sidebar QPushButton {
        background-color: transparent;
        border: none;
        color: #e0e0e0;
        padding: 8px 15px;
        font-size: 14px;
        font-weight: 600;
        border-radius: 8px;
        text-align: center;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    #Sidebar QPushButton:hover {
        background-color: #2b2b2b;
    }

    #Sidebar QPushButton:checked {
        background-color: #283593;
        color: #90caf9;
    }
    
    #Sidebar QLabel {
        color: #e0e0e0;
        background-color: transparent;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    #Sidebar QWidget:hover QLabel {
        color: #90caf9;
    }

    /*-----Content Pages-----*/
    QWidget {
        background-color: #121212;
        color: #eeeeee;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
        font-size: 10pt;
    }

    QLabel {
        color: #f5f5f5;
        font-size: 11pt;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QDialog {
        background-color: #121212;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QDialog QLabel {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QDialog QLineEdit, QDialog QTextEdit, QDialog QSpinBox, QDialog QDoubleSpinBox {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QDialog QPushButton {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QMessageBox {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QMessageBox QLabel {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QMessageBox QPushButton {
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    QLineEdit, QSpinBox, QDoubleSpinBox {
        background-color: #1e1e1e;
        border: 1px solid #333;
        border-radius: 6px;
        padding: 8px;
        font-size: 10pt;
        color: #e0e0e0;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
        qproperty-alignment: AlignRight;
    }
    
    QTextEdit {
        background-color: #1e1e1e;
        border: 1px solid #333;
        border-radius: 6px;
        padding: 8px;
        font-size: 10pt;
        color: #e0e0e0;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }
    
    QComboBox {
        background-color: #1e1e1e;
        border: 1px solid #333;
        border-radius: 6px;
        padding: 8px;
        font-size: 10pt;
        color: #e0e0e0;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    QLineEdit:focus, QTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus {
        border: 1px solid #64b5f6;
    }

    QPushButton {
        background-color: #2196f3;
        color: #ffffff;
        border: none;
        padding: 10px 20px;
        font-size: 10pt;
        font-weight: bold;
        border-radius: 6px;
    }

    QPushButton:hover {
        background-color: #1565c0;
    }
    
    QPushButton:disabled {
        background-color: #2a2a2a;
        color: #666666;
    }

    /*-----Tables-----*/
    QTableView, QTableWidget {
        background-color: #1e1e1e;
        border: 1px solid #2c2c2c;
        border-radius: 6px;
        selection-background-color: #1a237e;
        selection-color: #ffffff;
        gridline-color: #333;
        alternate-background-color: #252525;
    }

    QTableView::item, QTableWidget::item {
        padding: 8px;
        border: none;
        color: #e0e0e0;
    }

    QTableView::item:selected, QTableWidget::item:selected {
        background-color: #1a237e;
        color: #ffffff;
    }

    QTableView::item:selected:active, QTableWidget::item:selected:active {
        background-color: #283593;
        color: #ffffff;
    }

    QHeaderView::section {
        background-color: #1f1f1f;
        padding: 10px;
        border: none;
        border-bottom: 2px solid #2196f3;
        font-weight: 600;
        color: #e0e0e0;
        text-align: center;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    QHeaderView::section:horizontal {
        border-left: 1px solid #333;
    }

    /*-----Scroll Bars-----*/
    QScrollBar:vertical {
        border: none;
        background: #1e1e1e;
        width: 10px;
        margin: 0;
    }
    QScrollBar::handle:vertical {
        background: #444;
        min-height: 20px;
        border-radius: 5px;
    }
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
        height: 0px;
    }

    QScrollBar:horizontal {
        border: none;
        background: #1e1e1e;
        height: 10px;
        margin: 0;
    }
    QScrollBar::handle:horizontal {
        background: #444;
        min-width: 20px;
        border-radius: 5px;
    }
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
        width: 0px;
    }

    /*-----Dashboard-----*/
    #StatCard {
        border-radius: 8px;
        padding: 15px;
    }
    #StatCardTitle {
        font-size: 11pt;
        color: #ffffff;
        font-weight: bold;
        background-color: transparent;
    }
    #StatCardValue {
        font-size: 20pt;
        font-weight: bold;
        color: #ffffff;
        background-color: transparent;
    }
    #SalesCard {
        background-color: #bb86fc;
    }
    #ProfitCard {
        background-color: #03dac6;
    }
    #LowStockCard {
        background-color: #cf6679;
    }
    #DashboardTableTitle {
        font-size: 14pt;
        font-weight: bold;
        color: #e0e0e0;
        margin-top: 10px;
        background-color: transparent;
    }

    /*-----QComboBox Dropdown-----*/
    QComboBox QAbstractItemView {
        background-color: #1e1e1e;
        selection-background-color: #1a237e;
        selection-color: #ffffff;
        border: 1px solid #333;
        color: #e0e0e0;
    }

    QComboBox::drop-down {
        border: none;
        width: 20px;
        subcontrol-origin: padding;
        subcontrol-position: center right;
    }

    /*-----QGroupBox-----*/
    QGroupBox {
        border: 1px solid #2c2c2c;
        border-radius: 6px;
        margin-top: 10px;
        padding-top: 10px;
        font-weight: bold;
        color: #e0e0e0;
        font-family: 'Cairo', 'Segoe UI', sans-serif;
    }

    QGroupBox::title {
        subcontrol-origin: margin;
        subcontrol-position: top right;
        right: 10px;
        padding: 0 5px;
    }
    """
