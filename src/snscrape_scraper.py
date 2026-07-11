"""
Alternative Twitter Scraper using snscrape (No account needed)
For Infidelity/Selingkuh Research
"""

import json
import os
import subprocess
from datetime import datetime
from pathlib import Path


class SnscrapeSelingkuh:
    def __init__(self):
        self.output_dir = Path(__file__).parent.parent / "data" / "raw" / "twitter"
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.keywords = [
            "selingkuh",
            "perselingkuhan",
            "suami selingkuh",
            "istri selingkuh",
            "pacar selingkuh",
            "ketahuan selingkuh",
            "main belakang",
            "broken home",
            "cerai"
        ]
        
        self.menfess_accounts = [
            "menfesskampus",
            "menfessjaksel", 
            "menfessjakarta",
            "dvicollegemenfess",
            "relateusia",
            "katanyawarjkt",
            "twitmenfess",
            "catatanmenfess",
            "tanyakanrl"
        ]

    def install_snscrape(self):
        """Install snscrape if not installed"""
        try:
            import snscrape
            print("snscrape already installed")
        except ImportError:
            print("Installing snscrape...")
            os.system("pip install snscrape")

    def scrape_keyword(self, keyword, limit=500):
        """Scrape tweets by keyword using snscrape"""
        print(f"\n🔍 Scraping: {keyword}")
        
        # Escape special characters
        safe_keyword = keyword.replace('"', '\\"')
        query = f'"{safe_keyword}" lang:id since:2025-01-01'
        
        cmd = f'snscrape --jsonl --max-results {limit} twitter-search "{query}"'
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)
            
            tweets = []
            for line in result.stdout.strip().split('\n'):
                if line:
                    try:
                        tweet = json.loads(line)
                        tweets.append({
                            "id": tweet.get("id"),
                            "url": tweet.get("url"),
                            "date": tweet.get("date"),
                            "rawContent": tweet.get("rawContent"),
                            "lang": tweet.get("lang"),
                            "likeCount": tweet.get("likeCount", 0),
                            "retweetCount": tweet.get("retweetCount", 0),
                            "replyCount": tweet.get("replyCount", 0),
                            "quoteCount": tweet.get("quoteCount", 0),
                            "viewCount": tweet.get("viewCount", 0),
                            "user": {
                                "id": tweet.get("user", {}).get("id"),
                                "username": tweet.get("user", {}).get("username"),
                                "displayname": tweet.get("user", {}).get("displayname"),
                                "description": tweet.get("user", {}).get("description"),
                                "verified": tweet.get("user", {}).get("verified", False),
                                "followersCount": tweet.get("user", {}).get("followersCount", 0),
                                "friendsCount": tweet.get("user", {}).get("friendsCount", 0),
                                "statusesCount": tweet.get("user", {}).get("statusesCount", 0),
                                "location": tweet.get("user", {}).get("location", "")
                            },
                            "hashtags": tweet.get("hashtags", []),
                            "mentionedUsers": [u.get("username") for u in tweet.get("mentionedUsers", [])],
                            "search_keyword": keyword,
                            "scraped_at": datetime.now().isoformat()
                        })
                    except json.JSONDecodeError:
                        continue
            
            print(f"  ✅ Found {len(tweets)} tweets")
            return tweets
            
        except subprocess.TimeoutExpired:
            print(f"  ❌ Timeout for {keyword}")
            return []
        except Exception as e:
            print(f"  ❌ Error: {e}")
            return []

    def scrape_account(self, username, limit=200):
        """Scrape tweets from specific account"""
        print(f"\n👤 Scraping @{username}...")
        
        query = f'from:{username} since:2025-01-01'
        cmd = f'snscrape --jsonl --max-results {limit} twitter-search "{query}"'
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)
            
            tweets = []
            for line in result.stdout.strip().split('\n'):
                if line:
                    try:
                        tweet = json.loads(line)
                        tweets.append({
                            "id": tweet.get("id"),
                            "url": tweet.get("url"),
                            "date": tweet.get("date"),
                            "rawContent": tweet.get("rawContent"),
                            "likeCount": tweet.get("likeCount", 0),
                            "retweetCount": tweet.get("retweetCount", 0),
                            "replyCount": tweet.get("replyCount", 0),
                            "user": {
                                "username": tweet.get("user", {}).get("username"),
                                "displayname": tweet.get("user", {}).get("displayname")
                            },
                            "source_account": username,
                            "scraped_at": datetime.now().isoformat()
                        })
                    except json.JSONDecodeError:
                        continue
            
            print(f"  ✅ Found {len(tweets)} tweets")
            return tweets
            
        except Exception as e:
            print(f"  ❌ Error: {e}")
            return []

    def scrape_replies(self, tweet_url, limit=100):
        """Scrape replies to a specific tweet"""
        print(f"\n💬 Scraping replies...")
        
        # Extract tweet ID from URL
        tweet_id = tweet_url.split("/")[-1].split("?")[0]
        query = f'twitter.com i/status/{tweet_id}'
        cmd = f'snscrape --jsonl --max-results {limit} twitter-search "{query}"'
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)
            
            replies = []
            for line in result.stdout.strip().split('\n'):
                if line:
                    try:
                        reply = json.loads(line)
                        replies.append({
                            "id": reply.get("id"),
                            "date": reply.get("date"),
                            "rawContent": reply.get("rawContent"),
                            "likeCount": reply.get("likeCount", 0),
                            "user": {
                                "username": reply.get("user", {}).get("username"),
                                "displayname": reply.get("user", {}).get("displayname")
                            },
                            "parent_tweet_id": tweet_id,
                            "scraped_at": datetime.now().isoformat()
                        })
                    except json.JSONDecodeError:
                        continue
            
            print(f"  ✅ Found {len(replies)} replies")
            return replies
            
        except Exception as e:
            print(f"  ❌ Error: {e}")
            return []

    def save_data(self, data, filename):
        """Save data to JSON"""
        filepath = self.output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"\n💾 Saved {len(data)} records to {filepath}")
        return filepath

    def run_full_scrape(self):
        """Run full scraping pipeline"""
        print("=" * 60)
        print("TWITTER SELINGKUH SCRAPER (snscrape)")
        print("=" * 60)
        
        self.install_snscrape()
        
        all_data = []
        
        # 1. Scrape menfess accounts
        print("\n[1/3] 📱 Scraping menfess accounts...")
        for account in self.menfess_accounts:
            tweets = self.scrape_account(account, limit=50)
            all_data.extend(tweets)
        
        self.save_data(all_data, f"menfess_{datetime.now().strftime('%Y%m%d_%H%M')}.json")
        
        # 2. Scrape keywords
        print("\n[2/3] 🔍 Scraping keywords...")
        keyword_data = []
        for keyword in self.keywords:
            tweets = self.scrape_keyword(keyword, limit=100)
            keyword_data.extend(tweets)
        
        self.save_data(keyword_data, f"keywords_{datetime.now().strftime('%Y%m%d_%H%M')}.json")
        
        # 3. Get replies for top tweets
        print("\n[3/3] 💬 Scraping replies for top tweets...")
        all_with_replies = []
        
        # Sort by engagement and get replies for top tweets
        sorted_tweets = sorted(all_data + keyword_data, 
                              key=lambda x: x.get("likeCount", 0) + x.get("retweetCount", 0), 
                              reverse=True)[:20]
        
        for tweet in sorted_tweets:
            if tweet.get("replyCount", 0) > 5:
                replies = self.scrape_replies(tweet["url"], limit=20)
                tweet["replies"] = replies
                all_with_replies.append(tweet)
        
        # 4. Combine all
        final_data = {
            "metadata": {
                "scraped_at": datetime.now().isoformat(),
                "total_tweets": len(all_data) + len(keyword_data),
                "total_with_replies": len(all_with_replies),
                "keywords": self.keywords,
                "menfess_accounts": self.menfess_accounts
            },
            "menfess_tweets": all_data,
            "keyword_tweets": keyword_data,
            "tweets_with_replies": all_with_replies
        }
        
        self.save_data(final_data, f"full_scrape_{datetime.now().strftime('%Y%m%d')}.json")
        
        print("\n" + "=" * 60)
        print("✅ SCRAPING COMPLETE!")
        print(f"📊 Total tweets: {len(all_data) + len(keyword_data)}")
        print(f"💬 Tweets with replies: {len(all_with_replies)}")
        print(f"📁 Data saved to: {self.output_dir}")
        print("=" * 60)
        
        return final_data


if __name__ == "__main__":
    scraper = SnscrapeSelingkuh()
    scraper.run_full_scrape()
