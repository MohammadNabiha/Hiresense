from database import Database

db = Database()

rows = db.fetch_all("SELECT * FROM users")

for row in rows:
    print(row)

db.close()