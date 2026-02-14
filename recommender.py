import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from models import Item

def recommend(query, top_n=3):
    items = Item.query.all()
    if not items:
        return []

    df = pd.DataFrame([
        {
            "id": i.id,
            "name": i.name,
            "description": i.description
        } for i in items
    ])

    tfidf = TfidfVectorizer(
        stop_words="indonesian",
        ngram_range=(1, 2),
        lowercase=True
    )

    tfidf_matrix = tfidf.fit_transform(df["description"])
    query_vec = tfidf.transform([query])

    similarity = cosine_similarity(query_vec, tfidf_matrix)[0]

    df["score"] = similarity
    df["score"] = df["score"].round(2)

    result = df.sort_values("score", ascending=False).head(top_n)


    print(df[["name", "score"]])

    return result[["id", "name", "score"]].to_dict(orient="records")
