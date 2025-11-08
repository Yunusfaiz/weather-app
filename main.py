import requests

API_KEY = '75452fa455b14406af6185001250711'
API_ENDPOINT = 'http://api.weatherapi.com/v1/current.json'


params ={
    'key': API_KEY,
    'q': 'paris'
}
response = requests.get(url=API_ENDPOINT, params=params)

print(response.status_code)