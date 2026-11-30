import requests

from requests.exceptions import ConnectionError,RequestException,Timeout

import time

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


# Example Usage
site_1 = Website("http://localhost:8000")
site_2 = Website("http://localhost:8001")
site_3 = Website("https://example.com")

sites = [site_1,site_2,site_3]

while True:
    for site in sites:
        print(check_website(site))
    time.sleep(10)
