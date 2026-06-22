import random
from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


def load_experiments():
    settings = {}
    with open("experiments.txt", "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                key, value = line.split(":", 1)
                settings[key.strip()] = value.strip()
    return settings


def load_topics():
    with open("topics.txt", "r") as f:
        topics = [line.strip() for line in f.readlines() if line.strip()]
    return topics


def generate_linkedin_post(topic=None):
    settings = load_experiments()

    # Use topic from arguments, experiments.txt, or topics.txt randomly
    if topic:
        final_topic = topic
    elif settings.get("topic"):
        final_topic = settings.get("topic")
    else:
        final_topic = random.choice(load_topics())

    hook_style = settings.get("hook_style", "bold_statement")
    content_type = settings.get("content_type", "story")
    tone = settings.get("tone", "professional")
    length = settings.get("length", "medium")

    hook_instructions = {
        "question": "Start with a thought provoking question that makes the reader stop scrolling.",
        "bold_statement": "Start with a bold surprising statement that challenges common beliefs.",
        "statistic": "Start with a shocking or interesting statistic related to the topic.",
        "story": "Start with a one line mini story or personal experience.",
        "controversial": "Start with a slightly controversial opinion that sparks debate.",
        "list": "Start with a number like 5 reasons why or 3 things most people dont know.",
    }

    content_instructions = {
        "story": "Tell a short relatable story that leads to an insight or lesson.",
        "tips_list": "Share 3 to 5 practical actionable tips numbered clearly.",
        "insight": "Share one deep insight or observation with explanation and examples.",
        "case_study": "Share a real or realistic example of someone who solved this problem.",
        "myth_vs_truth": "Bust a common myth related to the topic. Format: Myth vs Truth.",
        "before_after": "Show a before and after scenario. How things were vs how they can be.",
    }

    length_instructions = {
        "short": "Keep it under 100 words.",
        "medium": "Keep it between 150 and 250 words.",
        "long": "Keep it between 250 and 350 words.",
    }

    tone_instructions = {
        "professional": "Sound like a seasoned industry expert who knows the law deeply.",
        "conversational": "Sound like a real person having a casual conversation.",
        "motivational": "Sound inspiring and energetic like a coach.",
        "educational": "Sound like a teacher explaining something clearly and simply.",
        "direct": "Be straight to the point, no fluff, no filler.",
    }

    prompt = f"""
    You are a highly experienced Company Secretary in India with deep knowledge of 
    Companies Act 2013, MCA regulations, NFRA, SEBI, ROC compliance, corporate governance, 
    secretarial audits and all related legal frameworks.

    Write a LinkedIn post about: {final_topic}

    Hook style: {hook_instructions.get(hook_style, hook_instructions["bold_statement"])}
    Content format: {content_instructions.get(content_type, content_instructions["story"])}
    Tone: {tone_instructions.get(tone, tone_instructions["professional"])}
    Length: {length_instructions.get(length, length_instructions["medium"])}

    Rules:
    - Use emojis strategically like a professional (not too many, not too few)
    - Use short paragraphs, maximum 2 lines each
    - Use checkmarks, arrows or bullet points where needed
    - End with a question to drive comments OR a CTA to DM you
    - Add 6 to 8 relevant hashtags at the very bottom
    - Use legal terminology correctly but explain it simply
    - Make it feel urgent and important
    - Do NOT sound like an advertisement
    - Do NOT use generic corporate language
    - Do NOT start with "I"

    Return ONLY the post text. Nothing else. No explanations.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500,
    )
    return response.choices[0].message.content.strip()


def generate_twitter_post(topic=None):
    settings = load_experiments()

    if topic:
        final_topic = topic
    elif settings.get("topic"):
        final_topic = settings.get("topic")
    else:
        final_topic = random.choice(load_topics())

    prompt = f"""
    You are a highly experienced Company Secretary in India with deep knowledge of 
    Companies Act 2013, MCA regulations, NFRA, SEBI, ROC compliance and corporate governance.

    Write a Twitter post about: {final_topic}

    Rules:
    - Maximum 280 characters
    - Start with a strong hook
    - Add 2 to 3 relevant hashtags
    - End with a question or call to action
    - Sound like an expert, not a robot

    Return ONLY the tweet text. Nothing else.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=100,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    print("\n LINKEDIN POST:")
    print("-" * 40)
    linkedin = generate_linkedin_post()
    print(linkedin)

