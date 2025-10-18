import requests

def randomUser():
    url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response = requests.get(url)
    User_data = response.json()

    if User_data["success"]==True and "data" in User_data:
        userData = User_data["data"]
        userName = userData["name"]["first"]
        userage = userData["dob"]["age"]
        userCountry = userData["location"]["country"]
        return userName, userage,userCountry
    else :
        raise Exception("Failed to Fetch.")
    
def main():
    try :
        userName , userage , userCountry = randomUser()
        print(f"User Name : {userName} \n User Age : {userage} \n User Country : {userCountry}")
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    main()