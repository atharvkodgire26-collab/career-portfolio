import subprocess
import time

def run_full_pipeline():
    print("🚀 INITIATING MASTER B2B PIPELINE...")
    print("="*50)

    # STEP 1: Run the Web Scraper
    print("🕷️ STEP 1: Deploying the Web Scraper to mine leads...")
    subprocess.run(['python', 'lead_scraper.py'])

    print("\n⏳ Waiting 3 seconds for the CSV file to save to disk...")
    time.sleep(3)

    # STEP 2: Run the AI Copywriter
    print("\n🧠 STEP 2: Feeding the CSV to the AI Copywriter...")
    print("="*50)
    subprocess.run(['python', 'ai_lead_gen.py'])

    print("\n" + "="*50)
    print("🎉 PIPELINE COMPLETE! Your custom hooks are ready to send.")
    print("="*50)

if __name__ == "__main__":
    run_full_pipeline()