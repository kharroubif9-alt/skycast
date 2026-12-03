import requests
API_KEY="YOUR_API_KEY"
def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q":city,"appid":API_KEY, "units":"metric", "lang": "fr"}
    try:
        reponse = requests.get(url, params=params, timeout=10)
    except requests.exceptions.RequestException:
        print("  Pas de connexion au reseau.")
        return None
    if reponse.status_code!= 200:
        print("  Erreur serveur.")
        return None
    V = reponse.json()
    return {
        "ville": v["name"],
        "temperature": v["main"]["temp"],
        "humidite": v["main"]["humidity"],
        "description": v["weather"][0]["description"],
    }
