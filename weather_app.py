import requests

api_key = input("Enter your OpenWeather API key: ")
city = input("Enter city name: ")

url = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": city,
    "appid": api_key,
    "units": "metric"
}

try:
    response = requests.get(url, params=params, timeout=10)
    data = response.json()

    if response.status_code == 200:
        print("\nWeather Report")
        print("----------------------")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])

        forecast_url = "https://api.openweathermap.org/data/2.5/forecast"

        forecast_response = requests.get(
            forecast_url,
            params=params,
            timeout=10
        )

        forecast_data = forecast_response.json()

        if forecast_response.status_code == 200:
            print("\nWeather Forecast")
            print("----------------------")

            for item in forecast_data["list"][::8]:
                date = item["dt_txt"]
                temp = item["main"]["temp"]
                condition = item["weather"][0]["description"]

                print(date, "-", temp, "°C,", condition)
        else:
            print("Could not get forecast data.")

    else:
        print("Error:", data.get("message", "Unable to get weather"))

except requests.exceptions.RequestException:
    print("Please check your internet connection.")
  
