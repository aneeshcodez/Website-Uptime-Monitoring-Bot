import requests

from requests.exceptions import ConnectionError,RequestException,Timeout

import time

# Dictionary to store URLs and its respective status
url_status_dict = {}

def check_website(url):
    global url_status_dict

    if not url.startswith(("http://","https://")):
        url = "https://" + url

    try :
        req_response = requests.head(url,timeout=5,allow_redirects=True)

        # To get the response time of a website
        time_elapsed = req_response.elapsed
        current_status_code = req_response.status_code

        if 200 <= current_status_code < 400 :
            website_status = "UP"
            if url in url_status_dict:
                if website_status != url_status_dict[url]:
                    print(f"Alert! Status changed for {url} from {url_status_dict[url]} to {website_status}")
                    url_status_dict[url] = website_status

                return f" {url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "
            else:
                url_status_dict[url] = website_status
                return f" {url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "
        else:
            website_status = "DOWN"
            if url in url_status_dict:
                if website_status != url_status_dict[url]:
                    print(f"Alert! Status changed for {url} from {url_status_dict[url]} to {website_status}")
                    url_status_dict[url] = website_status

                return f" {url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "
            else:
                url_status_dict[url] = website_status
                return f" {url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "



    except ConnectionError:
        website_status = "DOWN"
        if url in url_status_dict:
            if website_status != url_status_dict[url]:
                print(f"Alert! {url} status changed from {url_status_dict[url]} to {website_status}")
                url_status_dict[url] = website_status

            return f"{url} - DOWN (Connection Error)"
        else:
            url_status_dict[url] = website_status
            return f"{url} - DOWN (Connection Error)"

    except Timeout:
        website_status = "DOWN"
        if url in url_status_dict:
            if website_status != url_status_dict[url]:
                print(f"Alert! {url} status changed from {url_status_dict[url]} to {website_status}")
                url_status_dict[url] = website_status

            return f"{url} - DOWN (Request Timed Out)"
        else:
            url_status_dict[url] = website_status
            return f"{url} - DOWN (Request Timed Out)"

    except RequestException as e:
        website_status = "DOWN"
        if url in url_status_dict:
            if website_status != url_status_dict[url]:
                print(f"Alert! {url} status changed from {url_status_dict[url]} to {website_status}")
                url_status_dict[url] = website_status

            return f"{url} - DOWN (Error: {e})"
        else:
            url_status_dict[url] = website_status
            return f"{url} - DOWN (Error: {e})"


# Example Usage
while True:
    print("Local Server:", check_website("http://localhost:8000"))
    time.sleep(10)
#print("other-site:", check_website("https://kraftnest.netlify.app/"))
#print("invalid-site:", check_website("thisisnotarealsite12345.com"))

'''
A function should do only one Task 
check_website() function -> Alerts if website changes from down or up . It takes single URL 
Then something should call this function for 3-5 URLs they have and they should maintain the state for each  respective URL
What should call this function : user calls this function  

'''