import requests
from bs4 import BeautifulSoup
import csv
import time

# The "Advanced Data" Secret: Always use a User-Agent header.
# This tricks the website into thinking you are a real Google Chrome browser, 
# otherwise they will block your Python script immediately.
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def scrape_directory(url, output_filename):
    print(f"🕷️ Spidering the web at: {url}")
    
    # 1. Fetch the HTML from the website
    response = requests.get(url, headers=HEADERS)
    
    # 2. Check if the website let us in (Status Code 200 means "OK")
    if response.status_code != 200:
        print(f"❌ Blocked by website! Status code: {response.status_code}")
        return

    # 3. Parse the HTML with BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # 4. OPEN A CSV FILE TO SAVE OUR LOOT
    with open(output_filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['business_name', 'industry', 'pain_point']) # Match the headers your AI tool needs
        
        print("✅ Found the directory! Extracting data...")
        
        # --- THIS IS WHERE YOU CUSTOMIZE FOR YOUR TARGET ---
        # We use soup.find_all() to look for specific HTML tags on the page.
        # Example: If the business names are inside <h3 class="company-title">
        # You would write: companies = soup.find_all('h3', class_='company-title')
        
        # FOR THIS DEMO, we will just generate dummy data to prove the CSV saves correctly.
        # In a real target, you would loop through 'soup.find_all' results here.
        dummy_leads = [
            ("Pune Digital Marketing", "Marketing", "Spending hours formatting client reports"),
            ("Nanded Tech Solutions", "Software", "Manual data entry for their CRM"),
            ("Shivaji Nagar Real Estate", "Real Estate", "Copying property listings to 5 different portals"),
        ]
        
        for lead in dummy_leads:
            writer.writerow(lead)
            print(f"   - Extracted: {lead[0]}")
            
    print(f"\n🎉 Success! Saved data to '{output_filename}'.")

if __name__ == "__main__":
    # Change this URL to ANY business directory you want to scrape
    TARGET_URL = "https://example.com"
    scrape_directory(TARGET_URL, 'scraped_leads.csv')
    