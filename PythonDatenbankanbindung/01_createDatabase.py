import sqlite3

# Verbindung zur Datenbankdatei aufbauen (oder anlegen, wenn nicht vorhanden)
conn = sqlite3.connect("app.db")

# Fremdschlüsselprüfung aktivieren
conn.execute("PRAGMA foreign_keys = ON;")

cur = conn.cursor()

# Tabelle customers
cur.execute("""
CREATE TABLE IF NOT EXISTS customers (
  customer_id INTEGER PRIMARY KEY,
  name        TEXT NOT NULL,
  email       TEXT NOT NULL UNIQUE,
  created_at  TEXT NOT NULL DEFAULT (datetime('now'))
);
""")

# Tabelle products
cur.execute("""
CREATE TABLE IF NOT EXISTS products (
  product_id  INTEGER PRIMARY KEY,
  title       TEXT NOT NULL,
  price       REAL NOT NULL CHECK (price >= 0)
);
""")

# Tabelle orders
cur.execute("""
CREATE TABLE IF NOT EXISTS orders (
  order_id    INTEGER PRIMARY KEY,
  customer_id INTEGER NOT NULL,
  ordered_at  TEXT NOT NULL DEFAULT (datetime('now')),
  status      TEXT NOT NULL CHECK (status IN ('open','paid','shipped','canceled')),
  FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
""")

# Tabelle order_items
cur.execute("""
CREATE TABLE IF NOT EXISTS order_items (
  order_item_id INTEGER PRIMARY KEY,
  order_id      INTEGER NOT NULL,
  product_id    INTEGER NOT NULL,
  quantity      INTEGER NOT NULL CHECK (quantity > 0),
  unit_price    REAL    NOT NULL CHECK (unit_price >= 0),
  UNIQUE(order_id, product_id),
  FOREIGN KEY (order_id)  REFERENCES orders(order_id),
  FOREIGN KEY (product_id) REFERENCES products(product_id)
);
""")

print("Tabellen wurden einzeln erstellt.")

# Test: vorhandene Tabellen auslesen
cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
for row in cur.fetchall():
    print("Gefundene Tabelle:", row[0])

# Verbindung schließen
conn.close()
