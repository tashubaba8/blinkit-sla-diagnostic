import sqlite3

# Connect to your existing database
conn = sqlite3.connect("blinkit_sla.db")

# Run verification queries
queries = {
    "Total Stores": "SELECT COUNT(*) FROM dark_stores",
    "Total Hour Bands": "SELECT COUNT(*) FROM hour_bands",
    "Total Orders": "SELECT COUNT(*) FROM orders"
}

for name, query in queries.items():
    result = conn.execute(query).fetchone()
    print(name, ":", result[0])

print("\nOrder Status:")
for row in conn.execute(
    "SELECT status, COUNT(*) FROM orders GROUP BY status"
):
    print(row[0], ":", row[1])

conn.close()