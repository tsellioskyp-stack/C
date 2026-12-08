from cs50 import SQL

db = SQL("sqlite:///shows.db")
year = input("Year:")
rows = db.execute(
    "SELECT COUNT(*) AS c FROM shows WHERE year = ? LIMIT 10",
    year,
)
for row in rows:
    print(row)
