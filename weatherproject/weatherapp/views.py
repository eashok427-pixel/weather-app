from django.shortcuts import render
import requests
import os


def home(request):
    weather = None

    if request.method == "POST":
        city = request.POST.get("city", "").strip()

        if not city:
            weather = {"error": "Please enter a city name"}
            return render(request, "index.html", {"weather": weather})

        api_key = os.environ.get("OPENWEATHER_API_KEY")

        if not api_key:
            weather = {"error": "API key not configured"}
            return render(request, "index.html", {"weather": weather})

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        try:
            response = requests.get(url, timeout=5)
            data = response.json()

            if response.status_code == 200:
                weather = {
                    "city": data["name"],
                    "temperature": data["main"]["temp"],
                    "description": data["weather"][0]["description"].title(),
                }
            else:
                weather = {
                    "error": data.get("message", "City not found").title()
                }

        except requests.exceptions.ConnectionError:
            weather = {"error": "Network error. Check your internet connection."}

        except requests.exceptions.Timeout:
            weather = {"error": "Request timed out. Try again."}

        except requests.exceptions.RequestException as e:
            weather = {"error": f"Something went wrong: {str(e)}"}

    return render(request, "index.html", {"weather": weather})