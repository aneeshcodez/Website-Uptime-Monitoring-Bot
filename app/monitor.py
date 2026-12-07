import time

from app.checker import check_website
from app.sites_loader import build_website_objs, read_json
from app.storage import setup_db


def run_monitor():
    sites_data = read_json()
    sites = build_website_objs(sites_data)
    interval = sites_data["interval"]

    setup_db()

    while True:
        for site in sites:
            print(check_website(site))
        time.sleep(interval)