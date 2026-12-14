from app.notifier import make_alert
from app.storage import save_status


class Website:

    def __init__(self, url,current_status="UP", failure_count=0):
        self.url = url
        self.current_status = current_status
        self.failure_count = failure_count

    # Goal of this function : site's information gets updated, and an alert fires if the rules say so.
    def site_updation_alert(self, website_status):
        if website_status == "UP":
            # Resetting the counter when a website successfully responds.
            self.failure_count = 0
            if self.current_status != website_status:
                make_alert(f"Alert! Status changed for {self.url} from {self.current_status} to {website_status}")
                save_status(self.url,website_status)
            self.current_status = "UP"

        else:
            self.failure_count += 1
            if self.failure_count == 3:
                make_alert(f"Alert! Status changed for {self.url} from {self.current_status} to {website_status}")
                save_status(self.url, website_status)
                self.current_status = "DOWN"

'''
Before checking websites, we have to retrieve their previously saved status and failure count.
For that we create sites Table 
'''