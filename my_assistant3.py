import requests
from config import API_KEY, URL, MODEL

LAT = 50.45
LON = 30.52


def get_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": LAT, "longitude": LON, "current_weather": True}
    try:
        data = requests.get(url, params=params, timeout=10).json()
        temp = data["current_weather"]["temperature"]
    except Exception:
        return "не вийшло дізнатись погоду, спробуй ще раз"

    if temp < 0:
        return f"надворі {temp}°C — погода для пледа і гарячого какао"
    if temp < 15:
        return f"надворі {temp}°C — погода для lo-fi і какао"
    return f"надворі {temp}°C — погода для прогулянки з навушниками"


def ask_ai(question):
    headers = {"Authorization": f"Bearer {API_KEY}"}
    body = {"model": MODEL, "messages": [{"role": "user", "content": question}]}
    response = requests.post(URL, headers=headers, json=body, timeout=30)
    if response.status_code == 200:
        answer = response.json()["choices"][0]["message"]["content"]
        return "AI каже: " + answer
    return "щось пішло не так, код помилки " + str(response.status_code)


while True:
    text = input("Ти: ")
    low = text.lower()

    if low == "бувай":
        print("Біт: бувай, заходь ще")
        break
    elif "погода" in low:
        print("Біт:", get_weather())
    elif low.startswith("спитай ai"):
        question = text[9:].strip()
        if question == "":
            print("Біт: а що саме спитати")
        else:
            print("Біт:", ask_ai(question))
    else:
        print("Біт: не зрозумів, спробуй інакше")
