
import requests

url = "https://api.artic.edu/api/v1/artworks/"

search = input("What would you like to search? ")
min_year = int(input("What's the minimum year you'd like to search? "))
max_year = int(input("What's the maximum year you'd like to search? "))

headers = {
    "AIC-User-Agent": "museum-crawler (ylee70@berklee.edu)",
    "User-Agent": "museum-crawler (ylee70@berklee.edu)"
}

params = {
    'q': search,
    'fields': 'title,artist_display,date_display',
}

def format_and_print(data, min, max):
    art_data = data['data']
   
    for d in art_data:
        title = d.get('title')
        artist = d.get('artist_display')

        try:
            year = int(d.get('date_display').split('-')[0].split('/')[0]) 
        except (ValueError, AttributeError):
            continue

        if year <= max and year >= min:
            print(f"{title} is by {artist} which was displayed on {year}")

response = requests.get(url, params=params, headers=headers)
data = response.json()

format_and_print(data, min_year, max_year)