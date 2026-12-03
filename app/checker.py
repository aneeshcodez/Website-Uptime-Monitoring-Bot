import requests
from requests.exceptions import ConnectionError, RequestException, Timeout


def check_website(site):

    if not site.url.startswith(("http://", "https://")):
        site.url = "https://" + site.url

    try:
        req_response = requests.head(site.url, timeout=5, allow_redirects=True)

        # To get the response time of a website
        time_elapsed = req_response.elapsed
        current_status_code = req_response.status_code

        if 200 <= current_status_code < 400:
            website_status = "UP"
            site.site_updation_alert(website_status)
            return f" {site.url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "

        else:
            website_status = "DOWN"
            site.site_updation_alert(website_status)
            return f" {site.url} - {website_status} - {current_status_code} - {time_elapsed.total_seconds() * 1000:.2f} ms "

    except ConnectionError:
        website_status = "DOWN"
        site.site_updation_alert(website_status)
        return f"{site.url} - DOWN (Connection Error)"

    except Timeout:
        website_status = "DOWN"
        site.site_updation_alert(website_status)
        return f"{site.url} - DOWN (Request Timed Out)"

    except RequestException as e:
        website_status = "DOWN"
        site.site_updation_alert(website_status)
        return f"{site.url} - DOWN (Error: {e})"