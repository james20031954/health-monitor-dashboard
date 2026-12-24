import csv
from getpass import getpass
from pathlib import Path
import mysql.connector

conn = mysql.connector.connect(
    host="localhost", user="root",
    password=getpass("MySQL password: "),
)
cur = conn.cursor()
cur.execute("CREATE DATABASE IF NOT EXISTS health_monitor")
cur.execute("USE health_monitor")
cur.execute("DROP TABLE IF EXISTS visits")
cur.execute("""
    CREATE TABLE visits (
        visit_id INT PRIMARY KEY,
        visit_date DATE,
        region VARCHAR(30),
        facility VARCHAR(30),
        diagnosis VARCHAR(30),
        age INT,
        sex VARCHAR(10),
        wait_minutes INT
    )
""")

with open(Path.home() / "health_project" / "visits.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    rows = list(reader)

cur.executemany("INSERT INTO visits VALUES (%s,%s,%s,%s,%s,%s,%s,%s)", rows)
conn.commit()

cur.execute("SELECT COUNT(*) FROM visits")
print("Rows loaded:", cur.fetchone()[0])
conn.close()