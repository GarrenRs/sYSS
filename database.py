import sqlite3
import os

# Define the database file path
DB_FILE = "database/inventory.db"
BACKUP_DIR = "database/backup"

def create_connection():
    """Create a database connection to the SQLite database."""
    # Create the database directory if it doesn't exist
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)
    conn = None
    try:
        conn = sqlite3.connect(DB_FILE)
        print(f"Connected to SQLite version: {sqlite3.version}")
    except sqlite3.Error as e:
        print(e)
    return conn

def create_tables(conn):
    """Create tables in the database."""
    try:
        cursor = conn.cursor()
        
        # Set PRAGMA for foreign key support
        cursor.execute("PRAGMA foreign_keys = ON;")

        # Products Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            barcode TEXT UNIQUE,
            buy_price REAL NOT NULL,
            sell_price REAL NOT NULL,
            quantity INTEGER NOT NULL DEFAULT 0,
            min_alert INTEGER NOT NULL DEFAULT 5,
            last_update TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)

        # Suppliers Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS suppliers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            address TEXT
        );
        """)

        # Purchases Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS purchases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_id INTEGER,
            product_id INTEGER,
            quantity INTEGER NOT NULL,
            total_cost REAL NOT NULL,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (supplier_id) REFERENCES suppliers (id) ON DELETE SET NULL,
            FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
        );
        """)

        # Sales Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            total REAL NOT NULL,
            discount REAL DEFAULT 0,
            net_total REAL NOT NULL,
            profit REAL NOT NULL
        );
        """)

        # Sale Items Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sale_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            subtotal REAL NOT NULL,
            profit REAL NOT NULL,
            FOREIGN KEY (sale_id) REFERENCES sales (id) ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE RESTRICT
        );
        """)

        # Settings Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            business_name TEXT DEFAULT 'My Business',
            currency TEXT DEFAULT '$',
            dark_mode INTEGER DEFAULT 0,
            rtl_enabled INTEGER DEFAULT 1,
            logo_path TEXT
        );
        """)
        
        # Insert default settings if not present
        cursor.execute("INSERT OR IGNORE INTO settings (id) VALUES (1);")

        conn.commit()
        print("Tables created successfully.")

    except sqlite3.Error as e:
        print(f"Error creating tables: {e}")

def initialize_database():
    """Initialize the database and create tables."""
    # Create backup directory
    os.makedirs(BACKUP_DIR, exist_ok=True)
    
    conn = create_connection()
    if conn is not None:
        create_tables(conn)
        conn.close()
        print("Database initialization complete.")
    else:
        print("Error! Cannot create the database connection.")

if __name__ == '__main__':
    initialize_database()
