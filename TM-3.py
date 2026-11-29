import requests

from requests.exceptions import ConnectionError,RequestException,Timeout

import time

class Website:

    def __init__(self,url,current_status,failure_count):
        self.url = url
        self.current_status = current_status
        self.failure_count = failure_count

site_1 = Website("http://localhost:8000","UP",0)
site_2 = Website("http://localhost:8001","UP",0)
site_3 = Website("https://example.com","UP",0)

# Dictionary to store URLs and its respective status
url_status_dict = {}

# Dictionary to store failure counts of a particular URL
url_failure_count = {}


def check_website(url):

    if not url.startswith(("http://","https://")):
        url = "https://" + url

    try :
        req_response = requests.head(url,timeout=5,allow_redirects=True)

        # To get the response time of a website
        time_elapsed = req_response.elapsed
        current_status_code = req_response.status_code

        if 200 <= current_status_code < 400 :
            website_status = "UP"
            # Resetting the counter when a website successfully responds.
            url_failure_count[url] = 0
            make_alert(url,website_status)
            return f" {url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "

        else:
            website_status = "DOWN"
            maintain_counter(url, website_status)
            return f" {url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "



    except ConnectionError:
        website_status = "DOWN"
        maintain_counter(url,website_status)
        return f"{url} - DOWN (Connection Error)"

    except Timeout:
        website_status = "DOWN"
        maintain_counter(url, website_status)
        return f"{url} - DOWN (Request Timed Out)"

    except RequestException as e:
        website_status = "DOWN"
        maintain_counter(url, website_status)
        return f"{url} - DOWN (Error: {e})"

# Goal of this function : Check whether the URL exists in the dictionary And Update a website's status and print an alert if its status changes.
def make_alert(url,website_status):
    if url in url_status_dict:
        if website_status != url_status_dict[url]:
            print(f"Alert! Status changed for {url} from {url_status_dict[url]} to {website_status}")
            url_status_dict[url] = website_status

    else:
        url_status_dict[url] = website_status


def maintain_counter(url,website_status):
    if url in url_failure_count:
        url_failure_count[url] += 1
        if url_failure_count[url] >= 3 :
            make_alert(url,website_status)

    else:
        url_failure_count[url] = 1


# Example Usage
sites = [site_1,site_2,site_3]

while True:
    for site in sites:
        print(check_website(site))
    time.sleep(10)
