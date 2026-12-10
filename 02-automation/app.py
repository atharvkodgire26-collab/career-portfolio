import streamlit as st
import sqlite3
import urllib.request
import urllib.error
import json
import time

# --- CONFIGURATION ---
# PASTE YOUR REAL KEY HERE TO TEST LOCALLY
API_KEY = "YOUR_API_KEY_HERE"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-lite-latest:generateContent?key={API_KEY}"

# --- PAGE SETUP ---
st.set_page_config(page_title="Atharv AI Analyst", layout="wide")
st.title("🧠 AI Business Analyst")
st.markdown("Automated insights from local SQL data, powered by Google Gemini.")

# --- HELPER FUNCTIONS ---
def get_data_from_db():
    conn = sqlite3.connect("live_data.db")
    cursor = conn.cursor()
    cursor.execute("SELECT city, temperature_c, condition, recorded_at FROM weather_logs ORDER BY id DESC LIMIT 5")
    rows = cursor.fetchall()
    conn.close()
    return rows

def ask_ai(data_string):
    prompt = f"""
    I have the following recent weather data logs from my local database:
    {data_string}
    Act as a Data Analyst. Write a short, 2-sentence summary of the recent weather trends based on this data. 
    Keep it professional and concise.
    """
    payload = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode('utf-8')
    
    for attempt in range(1, 4):
        try:
            req = urllib.request.Request(API_URL, data=payload, headers={'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=30) as response:
                result = json.loads(response.read().decode())
                return result['candidates'][0]['content']['parts'][0]['text']
        except Exception as e:
            if attempt < 3:
                time.sleep(5)
    return "❌ AI service unavailable after 3 attempts."

# --- MAIN UI ---
st.subheader("📊 Recent Database Logs")
data_rows = get_data_from_db()

if data_rows:
    # Display the SQL data in a nice table
    import pandas as pd
    df = pd.DataFrame(data_rows, columns=["City", "Temperature (°C)", "Condition", "Recorded At"])
    st.dataframe(df, use_container_width=True)

    # The Magic Button
    if st.button("✨ Generate AI Summary", type="primary"):
        with st.spinner("🤖 AI is analyzing the database..."):
            # Format data for the AI
            data_string = ""
            for row in data_rows:
                data_string += f"City: {row[0]}, Temp: {row[1]}°C, Condition: {row[2]}, Time: {row[3]}\n"
            
            # Get AI response and display it
            ai_response = ask_ai(data_string)
            st.success("Analysis Complete!")
            st.markdown(f"**📝 AI Summary:**\n{ai_response}")
else:
    st.warning("No data found in the database. Please run `fetch_weather.py` first.")