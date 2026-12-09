import urllib.request
import json

API_KEY = "YOUR_API_KEY_HERE"
URL = f"https://generativelanguage.googleapis.com/v1beta/models?key={API_KEY}"

print("🔍 Asking Google for available AI models...\n")

req = urllib.request.Request(URL)
try:
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
        print("✅ Available models you can use right now:")
        print("-" * 40)
        for model in data['models']:
            # Only show models that support text generation
            if 'generateContent' in model['supportedGenerationMethods']:
                # The name usually looks like "models/gemini-2.0-flash"
                print(model['name'].replace("models/", ""))
except Exception as e:
    print(f"❌ Error: {e}")