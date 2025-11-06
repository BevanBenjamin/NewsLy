import json

def save_articles(articles, filename="data/raw/news_data.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(articles, f, indent=2, ensure_ascii=False)
