from django.shortcuts import render
import requests

def home(request):

    data = None
    error = None

    if request.method == "POST":
        city = request.POST.get("city")

        api_key = "aed563493aab08d72deb34fc0f130301"

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        response = requests.get(url)
        weather = response.json()

        if weather["cod"] == 200:

            data = {
                "city": weather["name"],
                "temp": weather["main"]["temp"],
                "humidity": weather["main"]["humidity"],
                "wind": weather["wind"]["speed"],
                "desc": weather["weather"][0]["description"]
            }

        else:
            error = "City not found. Please enter a valid city name."

    return render(request, "weather.html", {"data": data, "error": error})