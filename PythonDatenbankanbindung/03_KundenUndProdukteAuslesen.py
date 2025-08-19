import sqlite3

# Verbindung öffnen
conn = sqlite3.connect("app.db")
cur = conn.cursor()

# --------------------------------
# 1) Alle Kunden auslesen
# --------------------------------
cur.execute("SELECT customer_id, name, email FROM customers")
customers = cur.fetchall()   # Liste von Tupeln
print("Alle Kunden:")
for c in customers:
    print(c)   # z.B. (1, 'Alice GmbH', 'alice@example.com')

# --------------------------------
# 2) Alle Produkte auslesen
# --------------------------------
cur.execute("SELECT product_id, title, price FROM products")
products = cur.fetchall()
print("\nAlle Produkte:")
for p in products:
    print(p)   # z.B. (1, 'USB-C Kabel', 9.9)

# --------------------------------
# 3) Ein bestimmtes Produkt abfragen
#    Beispiel: Titel "Bluetooth Maus"
# --------------------------------
title = ("Bluetooth Maus",)
cur.execute("SELECT product_id, title, price FROM products WHERE title = ?", title)
product = cur.fetchone()

print("\nGesuchtes Produkt:")
print(product)   # z.B. (2, 'Bluetooth Maus', 24.5)

# Verbindung schließen
conn.close()
