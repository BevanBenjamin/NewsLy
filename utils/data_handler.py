import json
import os

def save_articles(articles, filename = "data/raw/news_data.json"):
    os.makedirs(os.path.dirname(filename), exist_ok = True)
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(articles, f, indent=2, ensure_ascii = False)

def load_articles(filename = "data/raw/news_data.json"):
    with open(filename, "r", encoding = "utf-8") as f:
        return json.load(f)
    
    