import tweepy
from config import (
    TWITTER_API_KEY,
    TWITTER_API_SECRET,
    TWITTER_ACCESS_TOKEN,
    TWITTER_ACCESS_SECRET
)

def post_to_twitter(text):
    try:
        # Create the Twitter client using our 4 keys
        # This is like logging into Twitter through code
        client = tweepy.Client(
            consumer_key=TWITTER_API_KEY,
            consumer_secret=TWITTER_API_SECRET,
            access_token=TWITTER_ACCESS_TOKEN,
            access_token_secret=TWITTER_ACCESS_SECRET
        )

        # This is the actual line that posts the tweet
        response = client.create_tweet(text=text)

        # If we reach here it means tweet was posted successfully
        print(f"Tweet posted successfully! Tweet ID: {response.data['id']}")
        return True

    except Exception as e:
        # If anything goes wrong, print the error and return False
        print(f"Twitter error: {e}")
        return False


# TEST BLOCK
if __name__ == "__main__":
    from content_generator import generate_twitter_post

    print("Generating tweet...")
    tweet = generate_twitter_post()

    print(f"\nTweet content:\n{tweet}")
    print(f"\nCharacter count: {len(tweet)}")

    print("\nPosting to Twitter...")
    post_to_twitter(tweet)
