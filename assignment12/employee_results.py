import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to the database
conn = sqlite3.connect("../db/lesson.db")

# SQL query
query = """
SELECT last_name, SUM(price * quantity) AS revenue
FROM employees e
JOIN orders o ON e.employee_id = o.employee_id
JOIN line_items l ON o.order_id = l.order_id
JOIN products p ON l.product_id = p.product_id
GROUP BY e.employee_id;
"""

# Load into Pandas DataFrame
employee_results = pd.read_sql_query(query, conn)

# Close connection
conn.close()

# Plot the results
plt.figure(figsize=(8, 6))
employee_results.plot(
    x="last_name", y="revenue", kind="bar", color="skyblue", legend=False
)

plt.title("Employee Revenue")
plt.xlabel("Employee Last Name")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
