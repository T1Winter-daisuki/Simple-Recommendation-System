import requests
import pandas as pd
import time

API_KEY = "your_api_key"
BASE_URL = "https://api.themoviedb.org/3/movie/popular"

movies = []

for page in range(1, 51):
    params = {"api_key": API_KEY, "language": "en-US", "page": page}
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    for movie in data["results"]:
        movies.append({
            "id": movie["id"],
            "title": movie["title"],
            "overview": movie.get("overview", ""),
            "genres": movie.get("genre_ids", []),
            "popularity": movie.get("popularity", 0),
        })

    time.sleep(0.3)

df = pd.DataFrame(movies)
df.drop_duplicates(subset="id", inplace=True)

df.to_csv("movies.csv", index=False)