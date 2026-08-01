import requests
def wheater_info():
        wheater=(input("enter city name:"))
       
              
        url =f"https://geocoding-api.open-meteo.com/v1/search?name={wheater}&count=2"
        response=requests.get(url).json()
        if "results" not in response:
                    print("city not found")
                    return None,None
        lat = response["results"][0]["latitude"]
        lon = response["results"][0]["longitude"]
        print(response["results"][0]["name"])
        print("Latitude:" + " " + str(lat))
        print("longitude:" + ""+ str(lon))
        return lat,lon
    
        

lat,lon=wheater_info()

if lat is None:
       exit()


# API_key="b6e1ff56a83cfc026900909a0c174757"

url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid=3dcf91a178c790a892e9c9d45b3abda8&units=metrics"

response = requests.get(url).json()
print(response ["main"]["temp"])
print(response["main"]["humidity"])
print(response["weather"][0]["description"])
