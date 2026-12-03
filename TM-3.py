import requests
from requests.exceptions import ConnectionError,RequestException,Timeout
import time
import json
import sys

class Website:

    def __init__(self,url):
        self.url = url
        self.current_status = "UP"
        self.failure_count = 0

    # Goal of this function : site's information gets updated, and an alert fires if the rules say so.
    def site_updation_alert(self,website_status):
        if website_status == "UP":
            # Resetting the counter when a website successfully responds.
            self.failure_count = 0
            if self.current_status != website_status:
                make_alert(self,website_status)
            self.current_status = "UP"

        else :
            self.failure_count += 1
            if self.failure_count == 3:
                make_alert(self,website_status)
                self.current_status = "DOWN"


def check_website(self):

    if not self.url.startswith(("http://","https://")):
        self.url = "https://" + self.url

    try :
        req_response = requests.head(self.url,timeout=5,allow_redirects=True)

        # To get the response time of a website
        time_elapsed = req_response.elapsed
        current_status_code = req_response.status_code

        if 200 <= current_status_code < 400 :
            website_status = "UP"
            self.site_updation_alert(website_status)
            return f" {self.url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "

        else:
            website_status = "DOWN"
            self.site_updation_alert(website_status)
            return f" {self.url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "



    except ConnectionError:
        website_status = "DOWN"
        self.site_updation_alert(website_status)
        return f"{self.url} - DOWN (Connection Error)"

    except Timeout:
        website_status = "DOWN"
        self.site_updation_alert(website_status)
        return f"{self.url} - DOWN (Request Timed Out)"

    except RequestException as e:
        website_status = "DOWN"
        self.site_updation_alert(website_status)
        return f"{self.url} - DOWN (Error: {e})"


def make_alert(self,website_status):
    print(f"Alert! Status changed for {self.url} from {self.current_status} to {website_status}")


# To Read the JSON File
def read_json():
    try:
        with open("sites.json", "r", encoding="utf-8") as file:
            sites_data = json.load(file)
            if isinstance(sites_data["sites"],list):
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
    for site_URL in sites_data["sites"]:
        website_obj = Website(site_URL)
        sites.append(website_obj)
    if sites:
        return sites
    else:
        sys.exit("Error:No Sites to Monitor")


sites_data = read_json()
sites = build_website_objs(sites_data)
interval = sites_data["interval"]



while True:
    for site in sites:
        print(check_website(site))
    time.sleep(interval)
