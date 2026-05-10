from ntscraper import Nitter
import os
import random

class TweetWrapper:
    def __init__(self, text, id=None):
        self.text = text
        self.id = id

class TwitterClient:
    def __init__(self):
        self.nitter = Nitter()
        print("Twitter Scraper (Nitter) Initialized - Bypassing API Limits")

    def get_recent_tweets(self, query="#Tech", max_results=10):
        """
        Fetch real-time tweets using scraping (no API key needed).
        """
        try:
            # Mode can be 'hashtag', 'term', or 'user'
            mode = 'hashtag' if query.startswith('#') else 'term'
            clean_query = query.lstrip('#')
            
            print(f"Scraping real-time tweets for {query}...")
            results = self.nitter.get_tweets(clean_query, mode=mode, number=max_results)
            
            tweets = []
            if results and 'tweets' in results:
                for t in results['tweets']:
                    tweets.append(TweetWrapper(t['text'], t.get('link')))
            
            if tweets:
                print(f"Successfully scraped {len(tweets)} real-time tweets.")
                return tweets
            return []
        except Exception as e:
            print(f"Error scraping tweets: {e}")
            return []

if __name__ == "__main__":
    # Test
    client = TwitterClient()
    tweets = client.get_recent_tweets("#AI", 5)
    for t in tweets:
        print(f"[{t.id}] {t.text}\n")
