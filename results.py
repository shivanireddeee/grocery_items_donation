import sqlite3
import csv

# connect to db file
conn = sqlite3.connect("grocery_waste.db")
cursor = conn.cursor()

# list tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables:", tables)

# choose table you want to export
table_name = "donation_order"
# inventory
# donation_order
# shops_data
# donation_center
# eligible_donations


# fetch data
cursor.execute(f"select * from {table_name};")
rows = cursor.fetchall()

# get column names
col_names = [description[0] for description in cursor.description]

# save to CSV
csv_filename = f"{table_name}_data.csv"
with open(csv_filename, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(col_names)  # write header
    writer.writerows(rows)      # write data

print(f"✅ Data from table '{table_name}' saved to {csv_filename}")

conn.close()
