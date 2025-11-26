import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

# 1) Load dữ liệu
df = pd.read_csv("movies.csv")

# 2) Làm sạch dữ liệu
df["overview"] = df["overview"].fillna("")
df["genres"] = df["genres"].fillna("")
df["content"] = df["overview"] + " " + df["genres"]

df = df[df["content"].str.strip() != ""]

# 3) TF-IDF
tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(df["content"])

# 4) Similarity
similarity_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)

# 5) Lưu lại model
pickle.dump({
    "df": df,
    "tfidf": tfidf,
    "similarity": similarity_matrix
}, open("model.pkl", "wb"))