from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")
def rank_articles_by_relevance(articles, query, top_k =None):
    query_emb = model.encode(query, convert_to_tensor=True)
    ranked_results = []

    for article in articles:
        text = (
            article.get("title", "") + " " +
            article.get("description", "") + " " +
            article.get("content", "")
        ).strip()

        if not text:
            continue

        text_emb = model.encode(text, convert_to_tensor=True)
        score = util.cos_sim(query_emb, text_emb).item()
        ranked_results.append((score, article))

    ranked_results.sort(reverse=True, key=lambda x: x[0])

    if top_k:
        ranked_results = ranked_results[:top_k]

        ranked_articles = [
             {**a, "relevance_score": round(s * 100, 2)} for s, a in ranked_results
        ]
        return ranked_articles