import sqlite3
import datetime
import random

# Connect to SQLite DB (the same one your app uses)
conn = sqlite3.connect("cases.db")
cursor = conn.cursor()

# Make sure table exists with updated schema
cursor.execute("""
CREATE TABLE IF NOT EXISTS cases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id TEXT,
    patient_name TEXT,
    patient_age TEXT,
    patient_sex TEXT,
    severity_score REAL,
    timestamp TEXT,
    status TEXT,
    thumbnail_path TEXT
)
""")

# Mock patients
names = ["John Doe", "Alice Smith", "Robert Lee", "Priya Sharma", "Carlos Reyes"]
sexes = ["M", "F"]

# Insert 10 mock cases
for i in range(10):
    patient_id = f"PAT{i+1:03d}"
    name = random.choice(names)
    age = str(random.randint(25, 70))  # stored as string per your model
    sex = random.choice(sexes)
    severity = round(random.uniform(0.1, 0.95), 4)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = random.choice(["pending", "reviewed", "critical"])
    thumbnail = f"thumbnails/scan_{i+1}.png"

    cursor.execute("""
    INSERT INTO cases (patient_id, patient_name, patient_age, patient_sex, severity_score, timestamp, status, thumbnail_path)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (patient_id, name, age, sex, severity, timestamp, status, thumbnail))

conn.commit()
conn.close()

print("✅ Mock data inserted successfully!")
