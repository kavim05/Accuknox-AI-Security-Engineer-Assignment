
import csv
import sqlite3

try:
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    with open("users.csv", "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file, skipinitialspace=True)

        # Remove extra spaces from column names
        reader.fieldnames = [field.strip() for field in reader.fieldnames]

        inserted_count = 0

        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip()

            cursor.execute("""
                INSERT OR IGNORE INTO users (name, email)
                VALUES (?, ?)
            """, (name, email))

            inserted_count += cursor.rowcount

    conn.commit()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    print("CSV data imported successfully!")
    print("New records inserted:", inserted_count)

    print("\nUsers stored in SQLite Database:")

    for user in users:
        print(user)

    print("\nTotal users:", len(users))
    print("Task 3 completed successfully!")

except (FileNotFoundError, sqlite3.Error, KeyError, AttributeError) as e:
    print("Error:", e)

finally:
    if "conn" in locals():
        conn.close()
