import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def fetch_news(query="artificial intelligence", language="en", page_size=5):
    url = (
        f"https://newsapi.org/v2/everything?"
        f"qinTitle={query}&language=en&sortBy=relevancy&pageSize={page_size}&apiKey={NEWS_API_KEY}"
    )

    response = requests.get(url)
    
    if response.status_code != 200:
        print("Error: ", response.status_code, response.text)
        return []
    
    data = response.json()
    articles = data.get("articles", [])
    return articles

if __name__ == "__main__":
    topic = input("Enter a topic to search for: ")
    num_articles = int(input("How many articles to fetch? (max 10) "))

    results = fetch_news(topic, page_size=num_articles)

    for idx, article in enumerate(results, 1):
        print(f"\n{idx}. {article['title']}")
        print(article.get("description", "No description available"))
        print("URL:", article.get("url"))

    