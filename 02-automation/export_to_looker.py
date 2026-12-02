import sqlite3
import csv

# 1. Connect to the database we built yesterday
conn = sqlite3.connect("live_data.db")
cursor = conn.cursor()

# 2. Pull all the weather data
cursor.execute("SELECT * FROM weather_logs")
rows = cursor.fetchall()

# 3. Get the column names (id, city, temperature_c, condition, recorded_at)
col_names = [description[0] for description in cursor.description]

# 4. Write it to a clean CSV file
with open("weather_data_for_looker.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(col_names)
    writer.writerows(rows)

conn.close()
print(f"✅ Successfully exported {len(rows)} rows to 'weather_data_for_looker.csv'")
print("📊 Ready to upload to Google Sheets!")