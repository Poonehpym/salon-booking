import sqlite3

conn = sqlite3.connect("salon.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT,
    service TEXT,
    time TEXT
)
""")

def book(name, phone, service, time):
    cur.execute("SELECT * FROM bookings WHERE time = ?", (time,))
    if cur.fetchone():
        print("Sorry,", time, "is already taken")
    else:
        cur.execute(
            "INSERT INTO bookings (name, phone, service, time) VALUES (?, ?, ?, ?)",
            (name, phone, service, time),
        )
        conn.commit()
        print("Booked:", name, "at", time)

cur.execute("""
CREATE TABLE IF NOT EXISTS services (
    name TEXT PRIMARY KEY,
    price INTEGER
)
""")
cur.execute("INSERT OR IGNORE INTO services VALUES (?, ?)", ("Nails", 300000))
cur.execute("INSERT OR IGNORE INTO services VALUES (?, ?)", ("Hair", 200000))
conn.commit()

cur.execute("SELECT * FROM services")
print(cur.fetchall())
cur.execute("DELETE FROM bookings WHERE time = ?", ("22:00",))
cur.execute("DELETE FROM bookings WHERE time = ?", ("04:00",))
conn.commit()
cur.execute("""
SELECT bookings.name, bookings.time, bookings.service, services.price
FROM bookings
JOIN services ON bookings.service = services.name
""")
for row in cur.fetchall():
    print(row)

conn.close()