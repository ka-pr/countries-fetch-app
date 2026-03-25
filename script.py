import requests
from django.http import JsonResponse

def fetch_json(request):
    # url = "https://catfact.ninja/fact"
    url = "https://restcountries.com/v3.1/all"

    response = requests.get(url, {"fields": "name,flags"}, timeout=10)

    if not response.status_code == 200:
        print(f"Response Error: {response.status_code}: {response.text}")
        response.raise_for_status()

    data = response.json()
    print(data)

    return JsonResponse({
        "country": data["name"],
        "flags": data["flags"]
    })
