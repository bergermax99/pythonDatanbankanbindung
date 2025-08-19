# seed.py
import sqlite3

# Verbindung öffnen (DB liegt im gleichen Ordner)
conn = sqlite3.connect("app.db")
conn.execute("PRAGMA foreign_keys = ON;")  # FK-Prüfung aktivieren
cur = conn.cursor()

# -----------------------------
# 1) Kunden einfügen
# -----------------------------
customers = [
    ("Alice GmbH", "alice@example.com"),
    ("Bob AG",     "bob@example.com"),
    ("Carol KG",   "carol@example.com"),
]
cur.executemany(
    "INSERT OR IGNORE INTO customers (name, email) VALUES (?, ?)",
    customers
)

# -----------------------------
# 2) Produkte einfügen
# -----------------------------
products = [
    ("USB-C Kabel",      9.90),
    ("Bluetooth Maus",  24.50),
    ("Tastatur",        39.00),
    ("Laptopständer",   29.90),
]
cur.executemany(
    "INSERT INTO products (title, price) VALUES (?, ?)",
    products
)

# -----------------------------
# 3) Änderungen dauerhaft speichern
# -----------------------------
conn.commit()
print("Daten eingefügt.")



conn.close()
