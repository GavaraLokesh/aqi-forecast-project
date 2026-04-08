import requests
import pandas as pd
import time

API_KEY = "d50fbfb449c0c2a5953fca708ff27b25"

cities = ["Delhi", "Mumbai", "Bangalore"]

data_list = []

for i in range(15):
    for city in cities:
        try:
            geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"
            geo = requests.get(geo_url).json()

            lat = geo[0]['lat']
            lon = geo[0]['lon']

            url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}"
            res = requests.get(url).json()

            comp = res['list'][0]['components']

            data_list.append({
                "city": city,
                "pm25": comp['pm2_5'],
                "pm10": comp['pm10'],
                "no2": comp['no2'],
                "co": comp['co']
            })

            print(f"Fetched {city}")

        except:
            print(f"Error with {city}")

    time.sleep(3)

df = pd.DataFrame(data_list)
df.to_csv("data.csv", index=False)

print("✅ Data collected")