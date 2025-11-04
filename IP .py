import requests
#import the requests library to handle HTTP requests to external APIs

#simulated previously used IP addresses

previous_ip = "73.45.22.101"

def get_current_ip():
    #function to get the current public IP address using an external service
    response = requests.get('https://api.ipify.org?format=json')
    return response.json() ["ip"]

def get_ip_location(ip):

    response = requests.get(f"https://ipinfo.io/{ip}/json/")
    data = response.json()
    return data.get("region"), data.get("city")

def validate_ip():
    current_ip = get_current_ip()
    region, city = get_ip_location(current_ip)
    print(f"Current IP: {current_ip}")
    print(f"Location: {city}, {region}")

    if region != "Pennsylvania":
        print("Alert: IP address is not from Pennsylvania!")

    elif current_ip != previous_ip:
        print("Alert: IP address has changed from the previous one!")
    
    else:
        print("IP address is valid and unchanged.")

    validate_ip()