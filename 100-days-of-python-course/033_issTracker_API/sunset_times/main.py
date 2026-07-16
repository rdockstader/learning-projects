import requests
from datetime import datetime


parameters = {
    "lat": 41.706123,
    "lng": -111.817852,
    "formatted": 0,
    "tzid": "America/Boise"
}


response = requests.get(url="https://api.sunrise-sunset.org/json", params=parameters)

response.raise_for_status()

data = response.json()["results"]

sunrise = data["sunrise"]
sunset = data["sunset"]

sunrise_hour = data["sunrise"].split("T")[1].split(":")[0]
sunset_hour = data["sunset"].split("T")[1].split(":")[0]

print(sunset_hour)

time_now = datetime.now()

current_hour = time_now.hour

print(current_hour)
