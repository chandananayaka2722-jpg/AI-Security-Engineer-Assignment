import requests
import sqlite3

# Fetch book data from API
url = "https://openlibrary.org/search.json?subject=fiction&limit=10"

response = requests.get(url, timeout=30)
response.raise_for_status()

data = response.json()

# Connect to SQLite database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

# Create books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

# Insert book information
for book in data["docs"]:
    title = book.get("title", "Unknown")
    authors = book.get("author_name", ["Unknown"])
    author = ", ".join(authors)
    year = book.get("first_publish_year")

    cursor.execute("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, (title, author, year))

# Save database changes
connection.commit()

# Retrieve and display book information
cursor.execute("SELECT * FROM books")

books = cursor.fetchall()

print("\nBook Information:\n")

for book in books:
    print("Title:", book[1])
    print("Author:", book[2])
    print("Publication Year:", book[3])
    print("----------------------")

connection.close()

print("Book data stored successfully!")
