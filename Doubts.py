import json

# To Read the JSON File
def read_json():
    with open("sites.json", "r", encoding="utf-8") as file:
        sites_data = json.load(file)
        # Pretty Print
        # print(json.dumps(sites_data, indent=4))
        print(sites_data["sites"])
        print(sites_data["interval"])

read_json()