import requests
from django.shortcuts import render
from weather_app import models

API_KEY = "253baae1bb570b45e24bfd988cb74e21"

def weather_dashboard_view(request):

    weather_data = None
    error = None

    if request.method == "POST":

        city = request.POST.get('city')

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)

        data = response.json()

        if data.get("cod") != 200:

            error = "City not found!"

        else:

            weather_data = {
                'city': city,
                'temprature': data['main']['temp'],
                'description': data['weather'][0]['description'],
                'humidity': data['main']['humidity'],
                'wind_speed': data['wind']['speed'],
                'icon': data['weather'][0]['icon'],
            }

            models.SearchHistory.objects.create(
                city=city,
                temprature=data['main']['temp'],
                description=data['weather'][0]['description'],
                humidity=data['main']['humidity'],
                wind_speed=data['wind']['speed'],
                icon=data['weather'][0]['icon'],
            )

    recent_searches = models.SearchHistory.objects.order_by('-searched_at')[:5]

    context = {
        'weather_data': weather_data,
        'recent_searches': recent_searches,
        'error': error,
    }

    return render(request, 'weather_dashboard.html', context)