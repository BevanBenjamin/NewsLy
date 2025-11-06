import json

# Load cleaned articles
with open("data/processed/cleaned_news.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Preview first 3 articles
for article in data[:3]:
    print("\nTitle:", article["title"])
    print("Content:", article["content"][:200], "...")
    print("URL:", article["url"])
