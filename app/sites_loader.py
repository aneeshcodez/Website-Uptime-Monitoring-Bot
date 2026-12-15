import json
import sys

from app.models import Website


# To Read the JSON File
def read_json():
    try:
        with open("sites.json", "r", encoding="utf-8") as file:
            sites_data = json.load(file)
            if isinstance(sites_data["sites"], list):
                return sites_data
            else:
                sys.exit("Error:The list of sites are not as List ")
    except FileNotFoundError:
        sys.exit("Error:The file was not found")
    except json.JSONDecodeError as e:
        sys.exit(f"Error:{e}")


# Building Website objects from the JSON file
def build_website_objs(sites_data):
    sites = []
    for site in sites_data["sites"]:
        website_obj = Website(site["url"],site["email"])
        sites.append(website_obj)
    if sites:
        return sites
    else:
        sys.exit("Error:No Sites to Monitor")