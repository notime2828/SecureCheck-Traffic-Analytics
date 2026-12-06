
import pandas as pd
import sqlite3

# 1. Load cleaned dataset
df = pd.read_csv("cleaned_traffic_stops.csv")

# 2. Create SQLite database
connection = sqlite3.connect("securecheck.db")

# 3. Load DataFrame into SQL table
df.to_sql(
    "traffic_stops",
    connection,
    if_exists="replace",
    index=False
)

# 4. Verify database records
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM traffic_stops")
total_records = cursor.fetchone()[0]

print("Database created successfully!")
print("Total records loaded:", total_records)

# 5. Preview SQL table
cursor.execute("SELECT * FROM traffic_stops LIMIT 5")

for row in cursor.fetchall():
    print(row)

connection.close()
