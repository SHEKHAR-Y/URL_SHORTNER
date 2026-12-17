from locust import HttpUser, task, between
import random
import csv
from pathlib import Path

CSV_FILE = Path("csv/url_id.csv")
URL_CSV_FILE = Path("csv/url.csv")



class URLShortenerUser(HttpUser):
    wait_time = between(1, 3)

    
    def on_start(self):    
        if not CSV_FILE.exists():
            raise FileNotFoundError(f"CSV not found: {CSV_FILE}")

        # elif not URL_CSV_FILE.exists():
        #     raise FileNotFoundError(f"URL CSV not found: {URL_CSV_FILE}")

        
        with CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            self.url_ids = [
                row["url_id"].strip().lower()
                for row in reader
                if row.get("url_id")
                ]

            if not self.url_ids:
                raise ValueError("No URL IDs found in CSV")

        # with URL_CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        #     reader = csv.DictReader(file)

        #     self.url = [
        #         row["url"].strip().lower()
        #         for row in reader
        #         if row.get("url")
        #     ]


        #     if not self.url:
        #         raise ValueError("NO URLS found in csv")

    @task
    def open_shortened_url(self):
        url_id = random.choice(self.url_ids)

        self.client.get(
            f"/{url_id}",
            name="/{url_id}",
            allow_redirects=False
        )


    # @task(3)
    # def create_shortened_url(self):
    #     ...
    #     # load random users form the csv file
    #     # take the token and user id 
    #     # create the shortened url