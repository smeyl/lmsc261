import requests

URL = "https://api.artic.edu/api/v1/artworks/search"

headers = {
    "AIC-User-Agent": "museum-crawler (aakinci@berklee.edu)",
    "User-Agent": "museum-crawler (aakinci@berklee.edu)",
}


def format_and_print(data, min, max):  # data param should be a dict
    art_data = data["data"]

    for d in art_data:
        # get values here
        title = d.get("title")
        artist = d.get("artist_display")
        date_display = d.get("date_display")
        year = d.get("date_start")

        print(f"{title} is by {artist} which was displayed on {date_display}")


def main():
    term = input("What would you like to search? ")
    min_year = int(input("What's the minimum year you'd like to search? "))
    max_year = int(input("What's the maximum year you'd like to search? "))
    print()

    params = {
        "q": term,
        # no spaces here; date_start is used to filter by year
        "fields": "title,artist_display,date_display,date_start",
        "limit": 100,
    }

    response = requests.get(URL, params=params, headers=headers)
    response.raise_for_status()

    format_and_print(response.json(), min_year, max_year)


if __name__ == "__main__":
    main()