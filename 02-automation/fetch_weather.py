import urllib.request
import json
import sqlite3

def setup_database():
    conn = sqlite3.connect("live_data.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            temperature_c REAL,
            condition TEXT,
            recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def fetch_and_save():
    try:
        setup_database()
        print("✅ Database table ready.")

        # Open-Meteo API with Nanded coordinates
        print("🌐 Fetching live data from Open-Meteo...")
        url = "https://api.open-meteo.com/v1/forecast?latitude=19.1383&longitude=77.3210&current_weather=true"
        
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())
        
        current = data['current_weather']
        temp = current['temperature']
        code = current['weathercode']
        
        if code == 0:
            condition = "Clear"
        elif code in [1, 2, 3]:
            condition = "Cloudy"
        elif code >= 45:
            condition = "Rain/Fog"
        else:
            condition = "Other"
        
        city = "Nanded"
        print(f"✅ Fetched: {city} | Temp: {temp}°C | Condition: {condition}")

        conn = sqlite3.connect("live_data.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO weather_logs (city, temperature_c, condition)
            VALUES (?, ?, ?)
        """, (city, temp, condition))
        conn.commit()
        conn.close()
        print("💾 Successfully saved to 'live_data.db'")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    fetch_and_save()