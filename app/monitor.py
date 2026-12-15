from app.checker import check_website
from app.sites_loader import build_website_objs, read_json
from app.storage import setup_db
from app.storage import get_site, add_site


def run_monitor():
    sites_data = read_json()
    sites = build_website_objs(sites_data)


    setup_db()
    full_checking(sites)


def full_checking(sites):
    for site in sites:
        matching_row = get_site(site.url,site.email_id)
        if matching_row:
            site.current_status,site.failure_count = matching_row
            print(check_website(site))
        else:
            add_site(site.url,site.email_id)
            print(check_website(site))



