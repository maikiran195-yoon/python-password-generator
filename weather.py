import requests

print("\n🌦️------ WEATHER APP ------")

api_key = "c49b244e757cd69a341429dcd8b4b182"

city = input("📍Enter city name: ")
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)
data = response.json()

if data["cod"] == 200:
    print("\nWeather in", data["name"])
    print("🌡️ Temperature:", data["main"]["temp"], "°C")
    print("🤗feels like:",data["main"]["feels_like"],"°C")
    print("☁️Condition:", data["weather"][0]["description"])
    print("💧Humidity:", data["main"]["humidity"], "%")
    print("💨wind speed:",data["wind"]["speed"],"m/s")
    print("==========================================")
else:
    print("City not found!")