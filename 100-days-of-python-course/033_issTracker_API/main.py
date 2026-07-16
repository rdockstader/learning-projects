import requests
from datetime import datetime
import time

MY_LAT = 41.706123 # Your latitude
MY_LONG = -111.817852 # Your longitude
MY_TZ = "America/Boise"

def get_iis_is_close(): 
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    iis_is_close = False
    #Your position is within +5 or -5 degrees of the ISS position.
    if MY_LAT - 5 < iss_latitude < MY_LAT + 5 and MY_LONG - 5 < iss_longitude < MY_LONG + 5:
        iis_is_close = True
        print("iis is close")
    else:
        print(f"iis is not close, IIS: ({iss_latitude}, {iss_longitude}), you: ({MY_LAT}, {MY_LONG})")
    
    return iis_is_close

def get_is_dark():

    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
        "tzid": MY_TZ
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now()

    current_hour = time_now.hour

    is_dark = False
    if sunrise > current_hour > sunset:
        is_dark = True
        print("it is dark out")
    else:
        print(f"it is not dark out, it is the {current_hour} hour")

    return is_dark

def get_should_send_email():
    if get_is_dark() and get_iis_is_close():
        return True

    return False

#If the ISS is close to my current position
# and it is currently dark
# Then send me an email to tell me to look up.
# BONUS: run the code every 60 seconds.

while True:
    if get_should_send_email():
        print("should send email")
    else:
        print("should not send email")
    time.sleep(60)
