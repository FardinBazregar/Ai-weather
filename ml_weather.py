import requests


def main():
    print("Pishbini ab va hava")
    lat = float(input("arz joghrafiyayi ro vared kon"))
    lon = float(input("tool joghrafiyayi ro vared kon"))

    def fetch_weather(latitude, longitude):
        url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
        response = requests.get(url)
        data = response.json()
        current = data.get("current_weather", {})
        temp = current.get("temperature")
        wind = current.get("wind_speed")
        return {"temperature": temp, "wind_speed": wind}

    def analyze(data):
        t = data["temperature"]
        w = data["wind_speed"]
        suggestion = ""
        if t is None or w is None:
            suggestion = "dade kafi yaft nashod"
        else:
            if t < 5:
                suggestion = "hava kheili sarde"
            elif t <= 20:
                if w <= 10:
                    suggestion = "hava monasebe"
                else:
                    suggestion = "bad miyad"
            else:
                suggestion = "hava garm ast"
            if w > 20:
                suggestion += "bad shadid ast"
        return suggestion
    weather = fetch_weather(lat, lon)
    print(f"\n dama : {weather['temperature']}c")
    print(f"sorat bad : {weather['wind_speed']}")

    result = analyze(weather)
    print("\n pishnahad ma hast : ", result)


if __name__ == "__main__":
    main()
