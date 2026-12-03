import requests
import streamlit

URL = "https://api.open-meteo.com/v1/forecast?latitude=21.0245&longitude=105.8412&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m&hourly=temperature_2m,precipitation_probability&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=Asia%2FBangkok"

weather = requests.get(URL)
weather_json = weather.json()
print(weather_json)

current = weather_json["current"]
temperature = current["temperature_2m"]
wind_speed = current["wind_speed_10m"]
time_ = current["time"]
humidity = current["relative_humidity_2m"]


streamlit.title("The weather in Hanoi")

get_weather = streamlit.button("Get current weather")
if get_weather:
    streamlit.write(f"""
    ```
    Request made: {time_}
    ========================================
    The temperature in Hanoi is {temperature} Celsius\n
    The wind speed is {wind_speed} km/h.\n
    The humidity is {humidity}%
    ```
""")
