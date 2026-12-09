import sqlite3
import urllib.request
import urllib.error
import json
import time

# 1. YOUR GEMINI API KEY (Replace this with your actual key when running locally)
API_KEY = "YOUR_API_KEY_HERE"
# Use the ALIAS name - versioned names return 404 on this endpoint
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-lite-latest:generateContent?key={API_KEY}"

def get_data_from_db():
    """Read the last 5 weather logs from our Month 3 database"""
    conn = sqlite3.connect("live_data.db")
    cursor = conn.cursor()
    cursor.execute("SELECT city, temperature_c, condition, recorded_at FROM weather_logs ORDER BY id DESC LIMIT 5")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        return "No data found in the database yet."

    data_string = ""
    for row in rows:
        data_string += f"City: {row[0]}, Temp: {row[1]}°C, Condition: {row[2]}, Time: {row[3]}\n"
    return data_string

def ask_ai(data):
    """Send the database info to Gemini and get a business summary"""
    prompt = f"""
    I have the following recent weather data logs from my local database:
    {data}

    Act as a Data Analyst. Write a short, 2-sentence summary of the recent weather trends based on this data.
    Keep it professional and concise.
    """

    payload = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}]
    }).encode('utf-8')

    # 4 attempts with 10-second waits
    for attempt in range(1, 5):
        try:
            print(f"🔄 Attempt {attempt} of 4...")
            req = urllib.request.Request(API_URL, data=payload, headers={'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=30) as response:
                result = json.loads(response.read().decode())
                return result['candidates'][0]['content']['parts'][0]['text']
        except urllib.error.HTTPError as e:
            print(f"⚠️ Attempt {attempt} failed: HTTP {e.code}")
            print(f"   Google's exact reason: {e.read().decode()[:400]}")
        except Exception as e:
            print(f"⚠️ Attempt {attempt} failed: {e}")
        if attempt < 5:
            print("⏳ Waiting 10 seconds before retrying...")
            time.sleep(10)

    return "❌ AI service unavailable after 4 attempts."

if __name__ == "__main__":
    print("📊 Reading local SQL database...")
    raw_data = get_data_from_db()

    print("🤖 Sending data to AI Analyst...\n")
    ai_summary = ask_ai(raw_data)

    print("=" * 40)
    print("📝 AI BUSINESS SUMMARY:")
    print("=" * 40)
    print(ai_summary)