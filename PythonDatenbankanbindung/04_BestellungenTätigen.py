import sqlite3

conn = sqlite3.connect("app.db")
conn.execute("PRAGMA foreign_keys = ON;")
cur = conn.cursor()

# ---------------------------
# Kunde auswählen
# ---------------------------
print("=== Kunden ===")
cur.execute("SELECT customer_id, name, email FROM customers")
customers = cur.fetchall()
for c in customers:
    print(f"{c[0]}: {c[1]} ({c[2]})")

customer_id = int(input("Bitte Kunden-ID auswählen: "))

# ---------------------------
# Bestellung anlegen
# ---------------------------
cur.execute("INSERT INTO orders (customer_id, status) VALUES (?, ?)", (customer_id, "open"))
order_id = cur.lastrowid # id des gerade eben eingefügten Datentupels
print(f"\nNeue Bestellung erstellt (order_id = {order_id})")

# ---------------------------
# Produkte auswählen
# ---------------------------
while True:
    print("\n=== Produkte ===")
    cur.execute("SELECT product_id, title, price FROM products")
    products = cur.fetchall()
    for p in products:
        print(f"{p[0]}: {p[1]} - {p[2]} EUR")

    pid = input("Produkt-ID wählen (oder 'x' zum Beenden): ")
    if pid.lower() == "x":
        break

    pid = int(pid)
    qty = int(input("Menge: "))

    # Preis des Produkts abrufen
    cur.execute("SELECT price FROM products WHERE product_id = ?", (pid,))
    row = cur.fetchone()
    if not row:
        print("Ungültige Produkt-ID!")
        continue

    price = row[0]

    # In order_items einfügen
    cur.execute(
        "INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES (?, ?, ?, ?)",
        (order_id, pid, qty, price)
    )
    print(f" {qty} Stück hinzugefügt.")

# ---------------------------
# Bestellung abschließen
# ---------------------------
conn.commit()

# Bestellsumme anzeigen
cur.execute("""
    SELECT SUM(quantity * unit_price) 
    FROM order_items 
    WHERE order_id = ?
""", (order_id,))
total = cur.fetchone()[0]

print(f"\n Bestellung {order_id} gespeichert. Gesamtsumme: {total:.2f} EUR")

conn.close()
