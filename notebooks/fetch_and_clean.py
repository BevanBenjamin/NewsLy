import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.news_api import fetch_news
from utils.preprocessing import preprocess_articles
from utils.data_handler import save_articles

# Step 1: Fetch articles
articles = fetch_news(query="artificial intelligence", page_size=10)
print(f"Fetched {len(articles)} articles!")

# Step 2: Save raw articles
save_articles(articles, filename="data/raw/news_data.json")
print("✅ Raw articles saved!")

# Step 3: Clean articles
cleaned_articles = preprocess_articles(articles)
print(f"Cleaned {len(cleaned_articles)} articles!")

# Step 4: Save cleaned articles
save_articles(cleaned_articles, filename="data/processed/cleaned_news.json")
print("✅ Cleaned articles saved!")

# Step 5: Preview (optional)
for article in cleaned_articles[:3]:
    print("\n📰 Title:", article["title"])
    print("✍️ Author:", article.get("author"))
    print("🧾 Content:", article["content"][:150], "...")
