import csv
import urllib.request
import urllib.error
import json
import time

# --- CONFIGURATION ---
API_KEY = "YOUR_API_KEY_HERE"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-lite-latest:generateContent?key={API_KEY}"

def ask_ai(business_name, industry, pain_point):
    """Ask AI to write a personalized cold email hook"""
    prompt = f"""
    I am sending a cold email to {business_name}, which is in the {industry} industry. 
    Their main pain point is: {pain_point}.
    
    Act as an expert B2B sales copywriter. Write exactly ONE highly personalized, 1-sentence opening hook for my cold email. 
    Do not use generic phrases like 'I hope this email finds you well'. Mention their specific pain point directly.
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
    return "❌ AI failed."

if __name__ == "__main__":
    print("🚀 Starting AI Lead Generator...\n")
    
    with open('scraped_leads.csv', mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"🎯 Generating hook for: {row['business_name']}")
            hook = ask_ai(row['business_name'], row['industry'], row['pain_point'])
            print(f"💡 AI Hook: {hook}\n")
            print("-" * 40)