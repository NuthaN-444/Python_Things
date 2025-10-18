import requests

def whether_api():
    url = "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m"
    response = requests.get(url)
    data = response.json()

    if "hourly" in data:
        countryName = data["timezone"]
        temperature = data["hourly_units"]["temperature_2m"]

        return countryName,temperature
    else :
        raise Exception("Failed To Fetch")
    

def main():
    try :
        countryName,temperature = whether_api()
        print(f"Country : {countryName} \n tempertature : {temperature}")
    except Exception as e:
        print(str(e))

if __name__ == '__main__':
    main()