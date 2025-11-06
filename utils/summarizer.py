import torch
from transformers import pipeline
from tqdm import tqdm
import json
import os

def load_cleaned_articles(filename="data/processed/cleaned_news.json"):
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)
    
def save_summaries(summaries, filename="data/processed/summarized_news.json"):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(summaries, f, indent=2, ensure_ascii=False)

def summarize_articles(articles, max_length=100, min_length=30):
    summarizer = pipeline(
        "summarization",
        model="sshleifer/distilbart-cnn-12-6",
        framework="pt"
    )

    summarized_data = []

    print("\nSummarizing Articles....\n")
    for article in tqdm(articles):
        # Use content, fallback to description or title
        content = article.get("content") or article.get("description") or article.get("title") or ""
        if not content.strip():
            continue  # skip empty content

        try:
            summary = summarizer(
                content,
                max_length=max_length,
                min_length=min_length,
                do_sample=False
            )[0]["summary_text"]

            summarized_data.append({
                "title": article.get("title"),
                "summary": summary,
                "source": article.get("source"),
                "url": article.get("url"),
                "publishedAt": article.get("publishedAt")
            })

        except Exception as e:
            print(f"Error summarizing article: {e}")
            continue  # skip articles that raise errors
    
    return summarized_data

if __name__ == "__main__":
    articles = load_cleaned_articles()
    summarized_articles = summarize_articles(articles)
    save_summaries(summarized_articles)

    print("\n✅ Summaries saved to data/processed/summarized_news.json")
