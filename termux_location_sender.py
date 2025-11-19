import requests

# IP based geolocation fetch
url = "https://ipinfo.io/json"
resp = requests.get(url)
data = resp.json()
location = data.get("loc", "Unknown")
city = data.get("city", "Unknown")
region = data.get("region", "Unknown")
country = data.get("country", "Unknown")

print(f"Location: {location}")
print(f"City: {city}")
print(f"Region: {region}")
print(f"Country: {country}")

# Server POST example
server_url = "https://your-server.com/location"
try:
    requests.post(server_url, json={
        "ip": data.get("ip", "Unknown"),
        "location": location,
        "city": city,
        "region": region,
        "country": country
    })
    print("Location successfully sent to server.")
except Exception as e:
    print("Failed to send location:", e)
