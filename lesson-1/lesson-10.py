'''
import requests

API_KEY = "b3376fada300ed3034d0159625cdc6b3"
city = "Tashkent"

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    pressure = data["main"]["pressure"]
    weather_description = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    print(f"Shahar: {city}")
    print(f"Harorat: {temperature}°C")
    print(f"Namlik: {humidity}%")
    print(f"Bosim: {pressure} hPa")
    print(f"Ob-havo: {weather_description}")
    print(f"Shamol tezligi: {wind_speed} m/s")

else:
    print("Xatolik yuz berdi:", response.status_code)
'''
import requests
import random

API_KEY = "4c83813c"

genre = input("Janr kiriting (Action, Comedy, Drama, Horror): ")

search_url = "http://www.omdbapi.com/"

params = {
    "apikey": API_KEY,
    "s": genre,
    "type": "movie"
}

try:
    response = requests.get(search_url, params=params, timeout=5)
    response.raise_for_status()
    data = response.json()

    if data["Response"] == "True":
        movies = data["Search"]

        selected_movie = random.choice(movies)

        detail_params = {
            "apikey": API_KEY,
            "i": selected_movie["imdbID"]
        }

        detail_response = requests.get(search_url, params=detail_params)
        movie_data = detail_response.json()

        print("\nTavsiya etilgan film:")
        print("Nomi:", movie_data["Title"])
        print("Janr:", movie_data["Genre"])
        print("Reyting:", movie_data["imdbRating"])
        print("Yil:", movie_data["Year"])
        print("Tavsif:", movie_data["Plot"])

    else:
        print("Bu janr bo‘yicha film topilmadi.")

except requests.exceptions.RequestException:
    print("API bilan muammo yuz berdi.")
except KeyError:
    print("Ma'lumot formati o‘zgargan.")
