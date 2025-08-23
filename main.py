import requests
import re

# 🔑 TMDb API Key
API_KEY = "781ec18e2bc903193aa8e883b4618f54"
BASE_URL = "https://api.themoviedb.org/3"

# Predefined genres and languages
GENRES = {
    "action": 28,
    "comedy": 35,
    "drama": 18,
    "sci-fi": 878,
    "thriller": 53,
    "horror": 27,
    "romance": 10749
}

LANGUAGES = {
    "tamil": "ta",
    "hindi": "hi",
    "english": "en"
}

# ---------------- Helper Functions ----------------
def parse_query(user_input):
    """Extract language and genre keywords from query"""
    user_input = user_input.lower()
    
    language = None
    for lang in LANGUAGES:
        if lang in user_input:
            language = LANGUAGES[lang]
            break
    
    genre = None
    for g in GENRES:
        if g in user_input:
            genre = GENRES[g]
            break
    
    return language, genre

def search_tmdb_movies(language=None, genre=None, keyword=None):
    """Discover movies from TMDb API using optional filters"""
    url = f"{BASE_URL}/discover/movie"
    params = {
        "api_key": API_KEY,
        "sort_by": "popularity.desc",
        "with_original_language": language if language else "",
        "with_genres": genre if genre else "",
        "page": 1
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    results = data.get("results", [])
    
    # Optional keyword filtering
    if keyword:
        results = [m for m in results if keyword.lower() in m.get("title", "").lower() or keyword.lower() in m.get("overview", "").lower()]
    
    return results

# ---------------- Main Loop ----------------
print("🎬 Welcome to TMDb AI Movie Recommender v2!")

while True:
    user_input = input("\nAsk for a movie recommendation (or type 'exit'): ")
    if user_input.lower() == "exit":
        print("👋 Goodbye!")
        break

    # Extract language & genre
    language, genre = parse_query(user_input)
    print("👉 Extracted:", {"language": language, "genre": genre})

    # Optional keyword for vague queries
    keyword = None
    words = user_input.lower().split()
    for w in words:
        if w not in GENRES and w not in LANGUAGES and w not in ["movie", "movies", "suggest", "want", "good", "any"]:
            keyword = w
            break

    # Search TMDb
    results = search_tmdb_movies(language, genre, keyword)

    if not results:
        print("❌ Sorry, no movies found for your request.")
        continue

    print("\n⭐ Top Recommendations:")
    for movie in results[:5]:  # top 5
        title = movie.get("title")
        release_date = movie.get("release_date", "N/A")
        rating = movie.get("vote_average", "N/A")
        overview = movie.get("overview", "No plot available.")
        movie_language = movie.get("original_language", "N/A")

        print(f"\n- {title} ({movie_language.upper()}) ⭐ {rating}")
        print(f"  Release Date: {release_date}")
        print(f"  Plot: {overview}")
