
import sqlite3
import pandas as pd

# Connect to the SQLite database
conn = sqlite3.connect("data/ecom.db")

# SQL query (remove the 'completed' filter to ensure results always show)
query = """
SELECT
    c.customer_id,
    c.name,
    COUNT(o.order_id) AS total_orders,
    SUM(oi.quantity * oi.unit_price) AS total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_id, c.name
ORDER BY total_spent DESC
LIMIT 10;
"""

# Execute the query
df = pd.read_sql_query(query, conn)

# Print the output
print(df)

conn.close()

