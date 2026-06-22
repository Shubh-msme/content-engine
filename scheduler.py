import schedule
import time
import random
from datetime import datetime, timedelta

from core.agents import generate_personalized_content
from core.linkedin_poster import post_to_linkedin

def load_topics():
    try:
        with open("topics.txt", "r") as f:
            topics = [line.strip() for line in f.readlines() if line.strip()]
        return topics
    except FileNotFoundError:
        return ["How to build a personal brand starting from zero."]

def scheduled_job():
    print("\n" + "="*60)
    print(f"⏰ Scheduler fired at: {datetime.now().strftime('%H:%M:%S')}")
    print("="*60)
    
    # 1. Pick a random topic from the topics list
    topics = load_topics()
    topic = random.choice(topics)
    
    # 2. Feed it entirely through the Hyper-Personalization Engine
    try:
        final_post = generate_personalized_content(topic)
        print(f"\n✅ Content Generation Complete. Sending to LinkedIn...\n")
        print(f"--- DRAFT OVERVIEW ---\n{final_post}\n----------------------")
        
        # 3. Post to LinkedIn dynamically
        post_to_linkedin(final_post)
        print("\n🚀 Successfully pushed to LinkedIn!")
    except Exception as e:
        print(f"\n❌ Error during scheduled job execution: {e}")

# ---- TEST MODE SETUP ----
time1 = (datetime.now() + timedelta(minutes=1)).strftime("%H:%M")

schedule.every().day.at(time1).do(scheduled_job)
# You can also add schedule.every().monday.at("09:00").do(scheduled_job) for real usage

print("="*60)
print("🤖 AGENTIC CONTENT SCHEDULER")
print("="*60)
print(f"Test Post scheduled to fire directly at: {time1}")
print("\nWaiting... Leave this terminal open.")
print("Press Ctrl+C to abort.")
print("="*60)

while True:
    schedule.run_pending()
    time.sleep(1)