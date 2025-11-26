import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

df = model["df"]
similarity = model["similarity"]

# Hàm tìm phim tương tự
def recommend(movie_title, top_n=5):
    # Chuẩn hóa chữ hoa/thường
    movie_title_lower = movie_title.lower()
    df_titles_lower = df["title"].str.lower()

    if movie_title_lower not in df_titles_lower.values:
        return ["Không tìm thấy phim"]

    idx = df_titles_lower[df_titles_lower == movie_title_lower].index[0]
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:top_n+1]

    suggestions = []
    for i, score in scores:
        suggestions.append(df.iloc[i]["title"])
    return suggestions


# Demo
movie = "Zootopia 2" 
print(f"Gợi ý phim tương tự '{movie}':")
for m in recommend(movie):
    print("-", m)