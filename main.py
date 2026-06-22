import os
import sys

# Ensure imports work from core directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.agents import generate_personalized_content

def main():
    print("="*60)
    print("🚀 ADVANCED CONTENT ENGINE - DRY RUN")
    print("="*60)
    
    # We will pick a hardcoded test topic to see how the engine handles it
    topic = "Why personal branding is more important than a resume in 2026."
    print(f"Topic: {topic}")
    
    try:
        final_post = generate_personalized_content(topic)
        
        print("\n" + "="*60)
        print("🌟 FINAL OPTIMIZED POST:")
        print("="*60)
        print(final_post)
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Pipeline Error: {e}")

if __name__ == "__main__":
    main()
