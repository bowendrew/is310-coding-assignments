import json
from pathlib import Path

import requests

WIKI_URL = "https://en.wikipedia.org/w/api.php"

HEADERS = {
    "User-Agent": "IS310-JapaneseCars/1.0 (drew.bowenn06@gmail.com)"
}

params = {
    "action": "query",
    "list": "search",
    "srsearch": "Toyota Supra",
    "format": "json"
}

response = requests.get(
    WIKI_URL,
    params=params,
    headers=HEADERS,
    timeout=15
)

print(response.status_code)

if response.status_code == 200:
    wiki_data = response.json()

    for car in wiki_data["query"]["search"]:
        print("Title:", car["title"])
        print("Page ID:", car["pageid"])
        print("Word Count:", car["wordcount"])
        print("--------------------")
else:
    print("Request failed")

# NHTSA Vehicle API

NHTSA_URL = "https://vpic.nhtsa.dot.gov/api/vehicles/GetModelsForMake/toyota"

params = {
    "format": "json"
}

response = requests.get(
    NHTSA_URL,
    params=params,
    timeout=15
)

print("\nNHTSA API Results:")

if response.status_code == 200:
    nhtsa_data = response.json()

    for car in nhtsa_data["Results"]:
        if "Supra" in car["Model_Name"]:
            print("Make:", car["Make_Name"])
            print("Model:", car["Model_Name"])
            print("--------------------")
else:
    print("NHTSA request failed:", response.status_code)

# Connect the two APIs

wiki_supra = None
nhtsa_supra = None

if "wiki_data" in globals():
    for car in wiki_data["query"]["search"]:
        if car["title"] == "Toyota Supra":
            wiki_supra = car
            break

if "nhtsa_data" in globals():
    for car in nhtsa_data["Results"]:
        if car["Make_Name"].lower() == "toyota" and car["Model_Name"].lower() == "supra":
            nhtsa_supra = car
            break

if wiki_supra and nhtsa_supra:
    print("\nConnection Found!")
    print("Wikipedia:", wiki_supra["title"])
    print("NHTSA:", nhtsa_supra["Make_Name"], nhtsa_supra["Model_Name"])
else:
    print("\nNo matching Toyota Supra records found.")

if wiki_supra and nhtsa_supra:
    combined_data = {
        "vehicle": "Toyota Supra",
        "wikipedia": {
            "title": wiki_supra["title"],
            "pageid": wiki_supra["pageid"],
            "wordcount": wiki_supra["wordcount"]
        },
        "nhtsa": {
            "make": nhtsa_supra["Make_Name"],
            "model": nhtsa_supra["Model_Name"]
        }
    }

    output_file = Path(__file__).parent / "toyota_supra_wikipedia_nhtsa.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(combined_data, file, indent=4, ensure_ascii=False)

    print("\nData saved successfully!")