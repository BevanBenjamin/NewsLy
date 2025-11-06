import re
from bs4 import BeautifulSoup
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

def clean_text(text):
    if not text:
        return ""
    
    text = BeautifulSoup(text, "html.parser").get_text()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^A-Za-z0-9.,;!?\'\" ]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def preprocess_articles(articles):
    cleaned_articles = []
    for article in articles:
        cleaned_articles.append({
            "source": article.get("source", {}).get("name"),
            "author": article.get("author"),
            "title": clean_text(article.get("title")),
            "description": clean_text(article.get("description")),
            "content": clean_text(article.get("content")),
            "url": article.get("url"),
            "publishedAt": article.get("publishedAt")
        })
    return cleaned_articles
