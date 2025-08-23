import requests

API_KEY = "109479d0"  # your OMDb API key
movie_name = input("🎬 Enter a movie name: ")

url = f"http://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"
response = requests.get(url)
data = response.json()

if data["Response"] == "True":
    print("\n✅ Movie found!\n")
    print("Title:", data["Title"])
    print("Year:", data["Year"])
    print("Genre:", data["Genre"])
    print("Language:", data["Language"])
    print("IMDB Rating:", data["imdbRating"])
    print("Plot:", data["Plot"])
else:
    print("\n❌ Error:", data["Error"])
