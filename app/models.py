from app.notifier import make_alert
from app.storage import save_status
from app.storage import update_site


class Website:

    def __init__(self, url,email_id,current_status="UP", failure_count=0):
        self.url = url
        self.email_id = email_id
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
            update_site(self.url,self.current_status,self.failure_count)


        else:
            self.failure_count += 1
            if self.failure_count == 3:
                make_alert(f"Alert! Status changed for {self.url} from {self.current_status} to {website_status}")
                save_status(self.url, website_status)
                self.current_status = "DOWN"
            update_site(self.url, self.current_status, self.failure_count)


'''
Before checking websites, we have to retrieve their previously saved status and failure count.
For that we create sites Table 
'''