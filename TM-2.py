import requests

from requests.exceptions import ConnectionError,RequestException,Timeout

import time

# Dictionary to store URLs and its respective status
url_status_dict = {}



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
            make_alert(url,website_status)
            return f" {url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "

        else:
            website_status = "DOWN"
            make_alert(url, website_status)
            return f" {url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "



    except ConnectionError:
        website_status = "DOWN"
        make_alert(url, website_status)
        return f"{url} - DOWN (Connection Error)"

    except Timeout:
        website_status = "DOWN"
        make_alert(url, website_status)
        return f"{url} - DOWN (Request Timed Out)"

    except RequestException as e:
        website_status = "DOWN"
        make_alert(url, website_status)
        return f"{url} - DOWN (Error: {e})"

# Goal of this function : Check whether the URL exists in the dictionary And Update a website's status and print an alert if its status changes.
def make_alert(url,website_status):
    if url in url_status_dict:
        if website_status != url_status_dict[url]:
            print(f"Alert! Status changed for {url} from {url_status_dict[url]} to {website_status}")
            url_status_dict[url] = website_status

    else:
        url_status_dict[url] = website_status

# Example Usage
sites = [
    "http://localhost:8000",
    "http://localhost:8001",
    "https://example.com"
]

while True:
    for site in sites:
        print(check_website(site))
    time.sleep(10)
'''
A function should do only one Task 
check_website() function -> Alerts if website changes from down or up . It takes single URL 
Then something should call this function for 3-5 URLs they have and they should maintain the state for each  respective URL
What should call this function : user calls this function  

'''