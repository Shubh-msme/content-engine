import requests
from config import LINKEDIN_ACCESS_TOKEN, LINKEDIN_PERSON_URN


def post_to_linkedin(text):
    try:
        url = "https://api.linkedin.com/v2/ugcPosts"

        headers = {
            "Authorization": f"Bearer {LINKEDIN_ACCESS_TOKEN}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        }

        payload = {
            "author": LINKEDIN_PERSON_URN,
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": text
                    },
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }

        response = requests.post(url, headers=headers, json=payload)

        if response.status_code == 201:
            print("LinkedIn post published successfully!")
            return True
        else:
            print(f"LinkedIn error: {response.status_code}")
            print(f"Details: {response.text}")
            return False

    except Exception as e:
        print(f"LinkedIn exception: {e}")
        return False


if __name__ == "__main__":
    from content_generator import generate_linkedin_post

    print("Generating LinkedIn post...")
    post = generate_linkedin_post()

    print(f"\nPost content:\n{post}")

    print("\nPosting to LinkedIn...")
    post_to_linkedin(post)


