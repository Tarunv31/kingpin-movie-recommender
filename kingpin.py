import streamlit as st
import requests
from datetime import datetime
import random

# 🔑 TMDb API Key
API_KEY = "781ec18e2bc903193aa8e883b4618f54"

# Language and genre mapping
language_codes = {'tamil': 'ta', 'hindi': 'hi', 'english': 'en'}
genres = {
    'action': 28, 'comedy': 35, 'drama': 18, 'horror': 27, 'romance': 10749
}

# -------------------- Helper Functions --------------------

def parse_query(query):
    query_lower = query.lower()
    lang = next((l for l in language_codes if l in query_lower), None)
    genre_id = next((genres[g] for g in genres if g in query_lower), None)
    lang_code = language_codes[lang] if lang else None
    return lang_code, genre_id

def filter_released_movies(movies):
    today = datetime.today().date()
    released = []
    for m in movies:
        date_str = m.get("release_date")
        if date_str:
            try:
                release_date = datetime.strptime(date_str, "%Y-%m-%d").date()
                if release_date <= today:
                    released.append(m)
            except:
                continue
    return released

def search_movies_by_query(query):
    lang, genre_id = parse_query(query)
    url = f"https://api.themoviedb.org/3/discover/movie?api_key={API_KEY}&language=en-US"
    if genre_id:
        url += f"&with_genres={genre_id}"
    if lang:
        url += f"&with_original_language={lang}"
    url += "&sort_by=release_date.desc"
    response = requests.get(url).json()
    movies = response.get('results', [])
    movies = filter_released_movies(movies)
    random.shuffle(movies)
    return movies[:5]

def search_similar_movies_with_language(movie_name):
    search_url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_name}"
    response = requests.get(search_url).json()
    results = response.get("results")
    if not results:
        return []
    
    movie = results[0]
    movie_id = movie['id']
    original_lang = movie['original_language']

    recommend_url = f"https://api.themoviedb.org/3/movie/{movie_id}/recommendations?api_key={API_KEY}"
    recommend_response = requests.get(recommend_url).json()
    recommended_movies = recommend_response.get("results", [])

    filtered_movies = [m for m in recommended_movies if m.get('original_language') == original_lang]
    filtered_movies = filter_released_movies(filtered_movies)
    random.shuffle(filtered_movies)
    return filtered_movies[:5]

# -------------------- Streamlit App --------------------

st.title("🎬 Kingpin Movie Recommender")
query = st.text_input("Enter a movie name or genre/language (e.g., 'Tamil comedy', 'Kaithi')")

if st.button("Get Recommendations"):
    if not query.strip():
        st.warning("Please enter a movie name or genre.")
    else:
        lang, genre_id = parse_query(query)
        if lang or genre_id:
            movies = search_movies_by_query(query)
        else:
            movies = search_similar_movies_with_language(query)
        
        if not movies:
            st.error("No movies found.")
        else:
            for movie in movies:
                st.subheader(f"{movie['title']} ({movie.get('release_date', 'N/A')}) - Rating: {movie.get('vote_average', 'N/A')}")
                st.write(movie.get('overview', 'No description available.'))
                poster_path = movie.get('poster_path')
                if poster_path:
                    st.image(f"https://image.tmdb.org/t/p/w200{poster_path}")
                st.markdown("---")
