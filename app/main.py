import os
import sys
import streamlit as st
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.news_api import fetch_news
from utils.ranker import rank_articles_by_relevance
from utils.summarizer import summarize_articles


st.set_page_config(
    page_title="NewsLy",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
    <style>
        body {
            background-color: #3498db;
        }
        .main {
            padding: 2rem;
        }
        .stTextInput > div > div > input {
            border-radius: 10px;
            border: 1px solid #ced4da;
        }
        .summary-card {
            background: #808080;
            color:#34495e
            text-decoration:none;
            border-radius: 15px;
            padding: 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0px 3px 10px rgba(0,0,0,0.1);
        }
            
        .summary-card a:hover {
        color: #2c3e50;
        text-decoration: underline;
        }
            
        .summary-title {
            color: #2c3e50;
            font-weight: bold;
            font-size: 1.2rem;
        }
        .summary-text {
            color: #2c3e50;
            margin-top: 0.5rem;
        }
        .footer {
            text-align: center;
            color: #888;
            font-size: 0.9rem;
            margin-top: 2rem;
        }
    </style>
""", unsafe_allow_html=True)

st.title("NewsLy - An AI-Powered News Summarizer")
st.markdown("Stay informed with **AI-generated summaries** of the most relevant news articles, ranked by relevance to your topic.")

topic = st.text_input("Enter a topic (e.g., Artificial Intelligence, Climate Change):", placeholder="Search for a topic...")

num_articles = st.slider("Number of articles to fetch:", 2, 15, 5)

if st.button("Get Summaries"):
    with st.spinner("Fetching and summarizing the most relevant news..."):
        articles = fetch_news(topic, page_size=num_articles)
        ranked_articles = rank_articles_by_relevance(articles, topic, top_k=num_articles)
        summaries = summarize_articles(ranked_articles)

    st.success(f"✅ Found {len(summaries)} relevant articles on *{topic}*")

    for article in summaries:
        st.markdown(f"""
            <div class="summary-card">
                <div class="summary-title">{article['title']}</div>
                <div class="summary-text">{article['summary']}</div>
                <br>
                <a href="{article['url']}" target="_blank">Read full article</a>
                <p><em>Source: {article['source']} | Published At: {article['publishedAt']}</em></p>
            </div>
        """, unsafe_allow_html=True)

st.markdown("<div class='footer'>First mini-project using Streamlit. Kinda lit so far :)</div>", unsafe_allow_html=True)
