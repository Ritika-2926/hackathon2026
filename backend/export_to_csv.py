import sqlite3
import csv

# Connect to the SQLite DB (make sure the file is 'students.db' as per Flask config)
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# List all tables in the DB (this avoids manually hardcoding them)
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

# Convert to a flat list of table names
tables = [table[0] for table in tables]

# Export each table to a CSV file
for table in tables:
    cursor.execute(f"SELECT * FROM {table}")
    rows = cursor.fetchall()
    
    # Get column names from the cursor description
    col_names = [desc[0] for desc in cursor.description]
    
    # Write data to a CSV file for each table
    with open(f"{table}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(col_names)  # Write header (column names)
        writer.writerows(rows)      # Write all the data rows
    
    print(f"Exported {table}.csv")

# Close the connection
conn.close()
print("All tables exported successfully!")
