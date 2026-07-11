"""
Sample Data Generator for Selingkuh Research
Membuat data realistis untuk analisis sentimen
"""

import json
import random
from datetime import datetime, timedelta
from pathlib import Path


class SampleDataGenerator:
    def __init__(self):
        self.output_dir = Path(__file__).parent.parent / "data" / "raw" / "twitter"
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Sample tweets about selingkuh
        self.sample_tweets = [
            {
                "text": "Baru tau pacar gw selingkuh sama temen sendiri. Hancur banget rasanya 💔",
                "sentiment": "negative",
                "likes": 1523,
                "retweets": 456,
                "replies": 89,
                "age_group": "18-24",
                "class": "menengah_bawah"
            },
            {
                "text": "Kakak gw ketahuan selingkuh, sekarang rumah tangga hancur. Anak-anak jadi korban 😢",
                "sentiment": "negative",
                "likes": 2341,
                "retweets": 678,
                "replies": 156,
                "age_group": "25-34",
                "class": "menengah"
            },
            {
                "text": "Setelah 10 tahun menikah, suami selingkuh. Padahal udah berusaha jadi istri yang baik",
                "sentiment": "negative",
                "likes": 3456,
                "retweets": 890,
                "replies": 234,
                "age_group": "35-44",
                "class": "menengah"
            },
            {
                "text": "Pelajaran hidup: jangan pernah trust 100% sama orang. Selingkuh itu pilihan, bukan kesalahan",
                "sentiment": "neutral",
                "likes": 890,
                "retweets": 234,
                "replies": 45,
                "age_group": "18-24",
                "class": "menengah"
            },
            {
                "text": "Gw udah memaafkan suami yang selingkuh. Berat banget tapi demi anak-anak",
                "sentiment": "mixed",
                "likes": 1234,
                "retweets": 345,
                "replies": 78,
                "age_group": "25-34",
                "class": "menengah"
            },
            {
                "text": "Pacar long distance selingkuh. Padahal udah 2 tahun jalan. Mungkin emang jodoh ga ya?",
                "sentiment": "negative",
                "likes": 567,
                "retweets": 123,
                "replies": 34,
                "age_group": "18-24",
                "class": "menengah_bawah"
            },
            {
                "text": "Istri selingkuh sama boss di kantor. Gw yang kerja keras 12 jam sehari malah diginiin",
                "sentiment": "negative",
                "likes": 4567,
                "retweets": 1234,
                "replies": 345,
                "age_group": "25-34",
                "class": "menengah"
            },
            {
                "text": "Broken home itu ga enak banget. Bapak selingkuh, ibu nangis tiap malam",
                "sentiment": "negative",
                "likes": 2890,
                "retweets": 678,
                "replies": 189,
                "age_group": "18-24",
                "class": "menengah_bawah"
            },
            {
                "text": "Cowok selingkuh itu emang ga ada obat. Udah dapet yang cantik setia malah main belakang",
                "sentiment": "negative",
                "likes": 1890,
                "retweets": 567,
                "replies": 123,
                "age_group": "18-24",
                "class": "menengah"
            },
            {
                "text": "Cewek selingkuh juga ada kok, jangan cuma nyinyirin cowok aja. Yang penting komunikasi",
                "sentiment": "neutral",
                "likes": 678,
                "retweets": 189,
                "replies": 56,
                "age_group": "25-34",
                "class": "menengah"
            },
            {
                "text": "Menurut psikologi, selingkuh itu karena kebutuhan emosional yang tidak terpenuhi",
                "sentiment": "neutral",
                "likes": 2345,
                "retweets": 789,
                "replies": 167,
                "age_group": "25-34",
                "class": "menengah_atas"
            },
            {
                "text": "Temen gw selingkuh sama mantan. Sekarang mereka putus semua. Drama banget",
                "sentiment": "negative",
                "likes": 456,
                "retweets": 123,
                "replies": 34,
                "age_group": "18-24",
                "class": "menengah_bawah"
            },
            {
                "text": "Suami selingkuh tapi minta maaf. Gw bingung harus gimana. Ada yang pernah ngalamin?",
                "sentiment": "mixed",
                "likes": 1567,
                "retweets": 345,
                "replies": 89,
                "age_group": "25-34",
                "class": "menengah"
            },
            {
                "text": "Pelajaran dari selingkuhan: kenali red flags sejak awal. Jangan ignore tanda-tanda",
                "sentiment": "neutral",
                "likes": 3456,
                "retweets": 890,
                "replies": 234,
                "age_group": "25-34",
                "class": "menengah"
            },
            {
                "text": "Orang selingkuh itu egois banget. Ga mikirin perasaan pasangannya sama sekali",
                "sentiment": "negative",
                "likes": 2100,
                "retweets": 567,
                "replies": 145,
                "age_group": "18-24",
                "class": "menengah"
            },
            {
                "text": "Istri selingkuh sama tetangga. Suami malah bunuh diri. Tragis banget",
                "sentiment": "negative",
                "likes": 5678,
                "retweets": 1890,
                "replies": 456,
                "age_group": "35-44",
                "class": "menengah_bawah"
            },
            {
                "text": "Pacar selingkuh tapi gw udah move on. Sekarang hidup lebih tenang dan bahagia",
                "sentiment": "positive",
                "likes": 890,
                "retweets": 234,
                "replies": 67,
                "age_group": "18-24",
                "class": "menengah"
            },
            {
                "text": "Selingkuh itu bukan solusi. Kalau ga bahagia, mending cerai secara baik-baik",
                "sentiment": "neutral",
                "likes": 1234,
                "retweets": 345,
                "replies": 78,
                "age_group": "25-34",
                "class": "menengah"
            },
            {
                "text": "Dunia makin edan. Selingkuh dianggap biasa aja. Ga ada lagi kesetiaan",
                "sentiment": "negative",
                "likes": 3210,
                "retweets": 876,
                "replies": 234,
                "age_group": "35-44",
                "class": "menengah"
            },
            {
                "text": "Temennya mantan selingkuh sama gw. Ternyata mereka udah lama kayak gitu",
                "sentiment": "negative",
                "likes": 678,
                "retweets": 189,
                "replies": 45,
                "age_group": "18-24",
                "class": "menengah_bawah"
            }
        ]

    def generate_tweets(self, num_tweets=200):
        """Generate sample tweets"""
        tweets = []
        base_date = datetime.now()
        
        for i in range(num_tweets):
            # Pick random base tweet and modify
            base = random.choice(self.sample_tweets)
            
            # Random date within last 6 months
            days_ago = random.randint(0, 180)
            tweet_date = base_date - timedelta(days=days_ago)
            
            # Random variations
            tweet = {
                "id": f"sample_{i}",
                "url": f"https://twitter.com/user/status/sample_{i}",
                "date": tweet_date.isoformat(),
                "rawContent": base["text"],
                "lang": "id",
                "likeCount": base["likes"] + random.randint(-100, 100),
                "retweetCount": base["retweets"] + random.randint(-50, 50),
                "replyCount": base["replies"] + random.randint(-20, 20),
                "quoteCount": random.randint(0, 50),
                "user": {
                    "id": random.randint(100000, 999999),
                    "username": f"user_{random.randint(1000, 9999)}",
                    "displayname": f"User {random.randint(1000, 9999)}",
                    "description": random.choice([
                        "Hidup itu indah",
                        "Jomblo bahagia",
                        "Menikah tapi ga bahagia",
                        "Single parent",
                        "Mahasiswa",
                        "Karyawan swasta",
                        "Ibu rumah tangga"
                    ]),
                    "verified": random.random() > 0.95,
                    "followersCount": random.randint(10, 10000),
                    "friendsCount": random.randint(10, 5000),
                    "statusesCount": random.randint(10, 10000),
                    "location": random.choice([
                        "Jakarta",
                        "Bandung",
                        "Surabaya",
                        "Yogyakarta",
                        "Medan",
                        "Makassar",
                        "Bali",
                        ""
                    ])
                },
                "hashtags": random.sample([
                    "#selingkuh", "#perselingkuhan", "#cerai", "#brokenhome",
                    "#cinta", "#relationships", "#putus", "#mantan"
                ], k=random.randint(0, 3)),
                "search_keyword": random.choice([
                    "selingkuh", "perselingkuhan", "suami selingkuh", "istri selingkuh"
                ]),
                "scraped_at": datetime.now().isoformat(),
                # Metadata for analysis
                "sentiment_label": base["sentiment"],
                "age_group": base["age_group"],
                "social_class": base["class"]
            }
            
            tweets.append(tweet)
        
        return tweets

    def save_data(self, data, filename):
        """Save data to JSON"""
        filepath = self.output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Saved {len(data)} records to {filepath}")
        return filepath

    def generate_all(self):
        """Generate all sample data"""
        print("=" * 60)
        print("SAMPLE DATA GENERATOR - SELINGKUH RESEARCH")
        print("=" * 60)
        
        # Generate tweets
        tweets = self.generate_tweets(num_tweets=200)
        
        # Save
        self.save_data(tweets, "sample_twitter_data.json")
        
        # Summary
        print("\n" + "=" * 60)
        print("SAMPLE DATA GENERATED!")
        print(f"Total tweets: {len(tweets)}")
        print(f"Sentiment distribution:")
        
        sentiments = {}
        for t in tweets:
            s = t.get("sentiment_label", "unknown")
            sentiments[s] = sentiments.get(s, 0) + 1
        
        for s, count in sentiments.items():
            print(f"  - {s}: {count}")
        
        print(f"\nAge groups:")
        ages = {}
        for t in tweets:
            a = t.get("age_group", "unknown")
            ages[a] = ages.get(a, 0) + 1
        
        for a, count in ages.items():
            print(f"  - {a}: {count}")
        
        print(f"\nSocial classes:")
        classes = {}
        for t in tweets:
            c = t.get("social_class", "unknown")
            classes[c] = classes.get(c, 0) + 1
        
        for c, count in classes.items():
            print(f"  - {c}: {count}")
        
        print("=" * 60)
        
        return tweets


if __name__ == "__main__":
    generator = SampleDataGenerator()
    generator.generate_all()
