import requests

response = requests.get(url="http://api.open-notify.org/iss-now.json")

# raises for unsuccessful status codes (like 404, 301, etc.)
response.raise_for_status()

data = response.json()

print(data)

longitude = data["iss_position"]["longitude"]
latitude = data["iss_position"]["latitude"]

iis_position = (longitude, latitude)

print(iis_position)