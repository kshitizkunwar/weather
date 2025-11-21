from django.shortcuts import render
from django.contrib import messages
import requests

# Create your views here.
def index(request):
    if 'city' in request.POST:
        city=request.POST['city']
    else:
        city="kathmandu"
    url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=bf22686cf11682e29d657b984d138978"
    param={'units':'metric'}
    try:
        data=requests.get(url,param).json()
        temp=data['main']['temp']
        desc=data['weather'][0]['description']
        wind=data['wind']['speed']
        hum=data['main']['humidity']
        icon=data['weather'][0]['icon']
        return render(request,'index.html',{'temp':temp,"city":city,'desc':desc,'wind':wind,'hum':hum,'icon':icon})
    except:
        temp=0
        desc='no such city'
        messages.error(request,'no such city is available')
        return render(request,'index.html',{'temp':temp,"city":city,'desc':desc})