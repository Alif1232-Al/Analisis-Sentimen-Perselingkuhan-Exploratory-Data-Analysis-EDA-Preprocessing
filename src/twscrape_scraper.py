"""
Twitter Scraper using twscrape (with public pool - no account needed)
For Infidelity/Selingkuh Research
"""

import json
import asyncio
import sys
from datetime import datetime
from pathlib import Path

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

try:
    from twscrape import API, gather
    from twscrape.logger import set_log_level
except ImportError:
    print("Installing twscrape...")
    import os
    os.system("pip install twscrape")
    from twscrape import API, gather


class TwscrapeSelingkuh:
    def __init__(self):
        self.output_dir = Path(__file__).parent.parent / "data" / "raw" / "twitter"
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.api = API()
        
        self.keywords = [
            "selingkuh",
            "perselingkuhan",
            "suami selingkuh",
            "istri selingkuh",
            "pacar selingkuh",
            "ketahuan selingkuh",
            "main belakang",
            "broken home",
            "cerai",
            "tidak setia",
            "selingkuhan"
        ]
        
        self.menfess_accounts = [
            "menfesskampus",
            "menfessjaksel",
            "menfessjakarta",
            "dvicollegemenfess",
            "relateusia",
            "katanyawarjkt",
            "twitmenfess",
            "catatanmenfess"
        ]

    async def search_keyword(self, keyword, limit=100):
        """Search tweets by keyword"""
        print(f"\n  [SEARCH] {keyword}")
        tweets = []
        
        try:
            query = f'{keyword} lang:id'
            async for tweet in self.api.search(query, limit=limit):
                tweet_data = {
                    "id": tweet.id,
                    "url": tweet.url,
                    "date": tweet.date.isoformat(),
                    "rawContent": tweet.rawContent,
                    "lang": tweet.lang,
                    "likeCount": tweet.likeCount,
                    "retweetCount": tweet.retweetCount,
                    "replyCount": tweet.replyCount,
                    "quoteCount": tweet.quoteCount,
                    "user": {
                        "id": tweet.user.id,
                        "username": tweet.user.username,
                        "displayname": tweet.user.displayname,
                        "description": tweet.user.description,
                        "followersCount": tweet.user.followersCount,
                        "friendsCount": tweet.user.friendsCount,
                        "statusesCount": tweet.user.statusesCount,
                        "location": tweet.user.location
                    },
                    "hashtags": tweet.hashtags,
                    "search_keyword": keyword,
                    "scraped_at": datetime.now().isoformat()
                }
                tweets.append(tweet_data)
                
            print(f"    Found {len(tweets)} tweets")
            
        except Exception as e:
            print(f"    Error: {e}")
        
        return tweets

    async def get_user_tweets(self, username, limit=50):
        """Get tweets from specific user"""
        print(f"\n  [USER] @{username}")
        tweets = []
        
        try:
            user = await self.api.user_by_login(username)
            async for tweet in self.api.user_tweets(user.id, limit=limit):
                tweet_data = {
                    "id": tweet.id,
                    "url": tweet.url,
                    "date": tweet.date.isoformat(),
                    "rawContent": tweet.rawContent,
                    "likeCount": tweet.likeCount,
                    "retweetCount": tweet.retweetCount,
                    "replyCount": tweet.replyCount,
                    "user": {
                        "username": tweet.user.username,
                        "displayname": tweet.user.displayname
                    },
                    "source_account": username,
                    "scraped_at": datetime.now().isoformat()
                }
                tweets.append(tweet_data)
                
            print(f"    Found {len(tweets)} tweets")
            
        except Exception as e:
            print(f"    Error: {e}")
        
        return tweets

    async def get_replies(self, tweet_id, limit=30):
        """Get replies for a tweet"""
        replies = []
        
        try:
            async for reply in self.api.replies(tweet_id, limit=limit):
                reply_data = {
                    "id": reply.id,
                    "date": reply.date.isoformat(),
                    "rawContent": reply.rawContent,
                    "likeCount": reply.likeCount,
                    "user": {
                        "username": reply.user.username,
                        "displayname": reply.user.displayname
                    },
                    "parent_tweet_id": tweet_id,
                    "scraped_at": datetime.now().isoformat()
                }
                replies.append(reply_data)
                
        except Exception as e:
            print(f"      Error getting replies: {e}")
        
        return replies

    async def scrape_with_replies(self, keyword, tweet_limit=50, reply_limit=10):
        """Search and get replies for top tweets"""
        tweets = await self.search_keyword(keyword, limit=tweet_limit)
        
        # Get replies for tweets with most engagement
        for tweet in tweets[:10]:
            if tweet.get("replyCount", 0) > 5:
                replies = await self.get_replies(tweet["id"], limit=reply_limit)
                tweet["replies"] = replies
                await asyncio.sleep(1)
        
        return tweets

    def save_data(self, data, filename):
        """Save data to JSON"""
        filepath = self.output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"\n  [SAVED] {len(data)} records to {filepath}")
        return filepath

    async def run(self):
        """Run the scraper"""
        print("=" * 60)
        print("TWITTER SCRAPER - SELINGKUH RESEARCH")
        print("=" * 60)
        
        all_data = []
        
        # 1. Scrape menfess accounts
        print("\n[1/2] Scraping menfess accounts...")
        for account in self.menfess_accounts:
            tweets = await self.get_user_tweets(account, limit=30)
            all_data.extend(tweets)
            await asyncio.sleep(2)
        
        self.save_data(all_data, f"menfess_{datetime.now().strftime('%Y%m%d_%H%M')}.json")
        
        # 2. Scrape keywords
        print("\n[2/2] Scraping keywords...")
        keyword_data = []
        for keyword in self.keywords:
            tweets = await self.scrape_with_replies(keyword, tweet_limit=50, reply_limit=10)
            keyword_data.extend(tweets)
            await asyncio.sleep(3)
        
        self.save_data(keyword_data, f"keywords_{datetime.now().strftime('%Y%m%d_%H%M')}.json")
        
        # 3. Combine
        final_data = {
            "metadata": {
                "scraped_at": datetime.now().isoformat(),
                "total_tweets": len(all_data) + len(keyword_data),
                "keywords": self.keywords,
                "menfess_accounts": self.menfess_accounts
            },
            "menfess_tweets": all_data,
            "keyword_tweets": keyword_data
        }
        
        self.save_data(final_data, f"full_scrape_{datetime.now().strftime('%Y%m%d')}.json")
        
        print("\n" + "=" * 60)
        print("SCRAPING COMPLETE!")
        print(f"Total tweets: {len(all_data) + len(keyword_data)}")
        print("=" * 60)


async def main():
    scraper = TwscrapeSelingkuh()
    await scraper.run()


if __name__ == "__main__":
    asyncio.run(main())
