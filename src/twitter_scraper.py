"""
Twitter/X Scraper for Infidelity/Selingkuh Research
Scrapes tweets and replies about selingkuh topics from Indonesian Twitter
"""

import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# Force UTF-8 for Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')


class TwitterSelingkuhScraper:
    def __init__(self):
        self.output_dir = Path(__file__).parent.parent / "data" / "raw" / "twitter"
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Keywords for infidelity research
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
            "tidak setia"
        ]
        
        # Menfess accounts that discuss relationships/infidelity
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

    def scrape_keyword(self, keyword, limit=100):
        """Scrape tweets by keyword using snscrape"""
        print(f"\n[SEARCH] {keyword}")
        
        safe_keyword = keyword.replace('"', '\\"')
        query = f'"{safe_keyword}" lang:id since:2025-01-01'
        
        cmd = f'snscrape --jsonl --max-results {limit} twitter-search "{query}"'
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120, encoding='utf-8')
            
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
            
            print(f"  Found {len(tweets)} tweets")
            return tweets
            
        except subprocess.TimeoutExpired:
            print(f"  Timeout for {keyword}")
            return []
        except Exception as e:
            print(f"  Error: {e}")
            return []

    def scrape_account(self, username, limit=50):
        """Scrape tweets from specific account"""
        print(f"\n[ACCOUNT] @{username}")
        
        query = f'from:{username} since:2025-01-01'
        cmd = f'snscrape --jsonl --max-results {limit} twitter-search "{query}"'
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120, encoding='utf-8')
            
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
            
            print(f"  Found {len(tweets)} tweets")
            return tweets
            
        except Exception as e:
            print(f"  Error: {e}")
            return []

    def save_data(self, data, filename):
        """Save data to JSON"""
        filepath = self.output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"\n[SAVED] {len(data)} records to {filepath}")
        return filepath

    def run_full_scrape(self):
        """Run full scraping pipeline"""
        print("=" * 60)
        print("TWITTER SELINGKUH SCRAPER")
        print("=" * 60)
        
        all_data = []
        
        # 1. Scrape menfess accounts
        print("\n[1/2] Scraping menfess accounts...")
        for account in self.menfess_accounts:
            tweets = self.scrape_account(account, limit=50)
            all_data.extend(tweets)
            if tweets:
                print(f"  Total so far: {len(all_data)}")
        
        self.save_data(all_data, f"menfess_{datetime.now().strftime('%Y%m%d_%H%M')}.json")
        
        # 2. Scrape keywords
        print("\n[2/2] Scraping keywords...")
        keyword_data = []
        for keyword in self.keywords:
            tweets = self.scrape_keyword(keyword, limit=100)
            keyword_data.extend(tweets)
            print(f"  Total so far: {len(keyword_data)}")
        
        self.save_data(keyword_data, f"keywords_{datetime.now().strftime('%Y%m%d_%H%M')}.json")
        
        # 3. Combine all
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
        print(f"Data saved to: {self.output_dir}")
        print("=" * 60)
        
        return final_data


if __name__ == "__main__":
    scraper = TwitterSelingkuhScraper()
    scraper.run_full_scrape()
