import requests

RAPIDAPI_KEY = "937bd27312msh1970da8488ee92dp1361b4jsn0eccad303525"

def search_live_jobs(query, location="India", limit=5):
    url = "https://jsearch.p.rapidapi.com/search"
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }
    params = {
        "query": query,
        "page": "1",
        "num_pages": "1",
        "location": location
    }

    response = requests.get(url, headers=headers, params=params)
    results = response.json().get("data", [])
    return results[:limit]
