import json
import os
from groq import Groq

# Ensure parent directory is accessible for config if not using absolute paths
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from config import GROQ_API_KEY
except ImportError:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

client = Groq(api_key=GROQ_API_KEY)
MODEL = "llama-3.3-70b-versatile"

def load_json(filepath):
    """Utility to load json files from the data directory."""
    with open(filepath, "r") as f:
        return json.load(f)

def run_researcher_agent(topic):
    """Step 1: Ideate a unique, counter-intuitive angle."""
    prompt = f"""
    You are an expert Social Media Strategist. 
    Topic: {topic}
    
    Your goal is to find ONE unique, counter-intuitive, or highly valuable angle on this topic that most people ignore.
    Do not be generic. Find the hidden truth.
    
    Output strictly 2-3 sentences explaining this unique angle. Nothing else.
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150
    )
    return response.choices[0].message.content.strip()

def run_ghostwriter_agent(angle, persona, winning_posts):
    """Step 2: Draft the post mimicking the user's exact persona and style."""
    
    # Format the examples for few-shot learning
    examples = "HERE ARE EXAMPLES OF MY PAST HIGH-PERFORMING POSTS:\n"
    for idx, post in enumerate(winning_posts):
        examples += f"\n--- Example {idx+1} ---\n{post['hook']}\n{post['body']}\n{post['cta']}\n"
    
    prompt = f"""
    You are my elite personal ghostwriter. 
    Write a LinkedIn/Twitter post based strictly on this angle: {angle}
    
    MY PERSONA:
    - Target Audience: {persona['target_audience']}
    - Tone: {persona['tone_of_voice']}
    - DOs: {', '.join(persona['dos'])}
    - DONTs: {', '.join(persona['donts'])}
    
    {examples}
    
    CRITICAL RULES:
    1. IMMERSE yourself in the Examples. Mimic the exact sentence lengths, spacing, and rhythm.
    2. Write the post. Do NOT add hashtags.
    3. Output ONLY the raw post text.
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    return response.choices[0].message.content.strip()

def run_growth_hacker_agent(draft):
    """Step 3: Edit the draft aggressively for impressions and inbound leads."""
    prompt = f"""
    You are a viral Growth Hacker who edits social media posts to maximize impressions and inbound leads.
    
    Here is the first draft of a post:
    \"\"\"
    {draft}
    \"\"\"
    
    YOUR JOB:
    1. THE HOOK: The first line must violently stop the scroll. Make it punchier, bolder, or more curiosity-driving without sounding like clickbait.
    2. THE SPACING: Ensure sentences are short and easily readable on a mobile screen. Add proper paragraph breaks.
    3. THE CTA: The last line must drive comments or DMs (e.g., 'DM me XYZ' or 'What do you think?').
    
    Output the final, polished post. Output ONLY the post text. No explanations. No intros.
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    return response.choices[0].message.content.strip()

def generate_personalized_content(topic):
    """Orchestrates the 3-step pipeline."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    persona = load_json(os.path.join(base_dir, "data", "persona.json"))
    winning_posts = load_json(os.path.join(base_dir, "data", "winning_posts.json"))
    
    print(f"\n[Agent 1: Researcher] Finding an angle for: {topic}")
    angle = run_researcher_agent(topic)
    print(f"Angle identified: {angle}\n")
    
    print("[Agent 2: Ghostwriter] Drafting based on persona and historical data...")
    draft = run_ghostwriter_agent(angle, persona, winning_posts)
    
    print("[Agent 3: Growth Hacker] Optimizing hook, spacing, and CTA for maximum inbound...")
    final_post = run_growth_hacker_agent(draft)
    
    return final_post
