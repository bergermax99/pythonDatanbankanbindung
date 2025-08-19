import sqlite3

conn = sqlite3.connect("app.db")
cur = conn.cursor()

cur.execute("""
    SELECT 
        o.order_id,
        c.name AS customer,
        ROUND(SUM(i.quantity * i.unit_price), 2) AS total
    FROM orders o
    JOIN customers c   ON c.customer_id = o.customer_id
    JOIN order_items i ON i.order_id    = o.order_id
    GROUP BY o.order_id, c.name
    ORDER BY o.order_id
""")

rows = cur.fetchall()

print("=== Bestellungen mit Gesamtsumme ===")
for row in rows:
    print(row)   # Tupel: (order_id, customer, total)

conn.close()
