
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("clearsource.db")
cursor = connection.cursor()

# Create Topics table
cursor.execute("""
CREATE TABLE IF NOT EXISTS topics (
    topic_id INTEGER PRIMARY KEY,
    topic_name TEXT NOT NULL UNIQUE
)
""")

# Create Sources table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sources (
    source_id INTEGER PRIMARY KEY,
    source_name TEXT NOT NULL,
    source_url TEXT NOT NULL
)
""")

# Create Information Items table
cursor.execute("""
CREATE TABLE IF NOT EXISTS information_items (
    item_id INTEGER PRIMARY KEY,
    source_id INTEGER NOT NULL,
    topic_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    summary TEXT,
    url TEXT NOT NULL UNIQUE,
    FOREIGN KEY (source_id) REFERENCES sources(source_id),
    FOREIGN KEY (topic_id) REFERENCES topics(topic_id)
)
""")

# Insert topics
cursor.executemany(
    "INSERT OR IGNORE INTO topics VALUES (?, ?)",
    [
        (1, "Regulatory Changes"),
        (2, "Funding & Programs"),
        (3, "Industry Developments")
    ]
)

# Insert sources
cursor.executemany(
    "INSERT OR IGNORE INTO sources VALUES (?, ?, ?)",
    [
        (1, "NYC Open Data", "https://opendata.cityofnewyork.us/"),
        (2, "NYC Small Business Services", "https://www.nyc.gov/sbs")
    ]
)

# Insert sample information items
items = [
    (1, 1, 1, "NYC Business Licensing Records",
     "Explore publicly available business licensing information.",
     "https://data.cityofnewyork.us/"),

    (2, 2, 2, "Small Business Support Resources",
     "Find city resources and assistance for small businesses.",
     "https://www.nyc.gov/sbs"),

    (3, 1, 3, "NYC Business Data",
     "Explore public datasets related to business activity.",
     "https://opendata.cityofnewyork.us/")
]

cursor.executemany("""
INSERT OR IGNORE INTO information_items
(item_id, source_id, topic_id, title, summary, url)
VALUES (?, ?, ?, ?, ?, ?)
""", items)

# Save changes and close connection
connection.commit()
connection.close()

print("Database created successfully!")