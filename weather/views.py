from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponseRedirect
import requests

#Global variables 
API_KEY = '75452fa455b14406af6185001250711'
API_ENDPOINT = 'http://api.weatherapi.com/v1/current.json'


# Create your views here.

def index(request):
    return render(request, "weather_app/index.html")

def weather(request):
    if request.method == 'POST':
        city_name = request.POST['location']
        params ={
            'key': API_KEY,
            'q': city_name
        }
        response = requests.get(url=API_ENDPOINT, params=params)
        if response.status_code == 200:
            data = response.json()
            temp = data['current']['temp_c']
            location = data['location']['name']

            return render(request, 'weather_app/weather.html', {
                "temperature": temp,
                'location': location
            })
        else:
            return render(request, "weather_app/index.html", {
                "message": "Location not found try again with known location"
            })