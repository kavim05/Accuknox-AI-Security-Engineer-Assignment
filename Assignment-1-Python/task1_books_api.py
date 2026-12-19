
import requests
import sqlite3

# 1. API URL
API_URL = "https://openlibrary.org/search.json?q=harry+potter&limit=10"

try:
    # 2. Fetch data from REST API
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    data = response.json()
    books = data["docs"]

    print("API connected successfully!")
    print("Total books received:", len(books))

    # 3. Connect to SQLite database
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()

    # 4. Create books table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            publication_year INTEGER
        )
    """)

    # 5. Extract and insert book records
    for book in books:

        title = book.get("title") or "Unknown"

        authors = book.get("author_name", [])
        author = ", ".join(authors) if authors else "Unknown"

        year = book.get("first_publish_year")

        # Avoid inserting duplicate records
        cursor.execute("""
            SELECT id FROM books
            WHERE title = ?
            AND author = ?
            AND publication_year IS ?
        """, (title, author, year))

        existing = cursor.fetchone()

        if existing is None:
            cursor.execute("""
                INSERT INTO books
                (title, author, publication_year)
                VALUES (?, ?, ?)
            """, (title, author, year))

    # 6. Save records
    conn.commit()

    print("\nBooks inserted successfully!")

    # 7. Retrieve records from SQLite
    cursor.execute("""
        SELECT title, author, publication_year
        FROM books
    """)

    rows = cursor.fetchall()

    # 8. Display retrieved records
    print("\nBooks stored in SQLite Database:")
    print("-" * 50)

    for row in rows:
        print("Title:", row[0])
        print("Author:", row[1])
        print("Publication Year:", row[2])
        print("-" * 50)

    print("\nTask 1 completed successfully!")

    # 9. Close database
    conn.close()

except requests.exceptions.RequestException as e:
    print("API Error:", e)

except sqlite3.Error as e:
    print("Database Error:", e)
