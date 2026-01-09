import os
import logging
from random import randint
import urllib.request
import json


class Research:
    def __init__(self, path):
        logging.info("Initializing Research with path=%s", path)
        self.path = path

    def file_reader(self):
        logging.info("Reading file: %s", self.path)

        if not os.path.exists(self.path):
            logging.error("File does not exist: %s", self.path)
            raise Exception("File does not exist")

        with open(self.path, "r") as f:
            content = f.read().strip()

        lines = content.split("\n")
        if not lines or lines[0] != "head,tail":
            logging.error("Invalid header")
            raise Exception("Invalid header")

        data = []
        for line in lines[1:]:
            if line not in ("0,1", "1,0"):
                logging.error("Invalid data row: %s", line)
                raise Exception("Invalid data")
            a, b = line.split(",")
            data.append([int(a), int(b)])

        logging.info("File read OK, rows=%d", len(data))
        return data

    def send_to_telegram(self, token, chat_id, message):
        logging.info("Sending Telegram message: %s", message)

        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = json.dumps({"chat_id": chat_id, "text": message}).encode("utf-8")

        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                status = getattr(resp, "status", 200)
                if status != 200:
                    raise Exception("Telegram send failed")
        except Exception as e:
            logging.error("Telegram send error: %s", str(e))
            raise

        logging.info("Telegram message sent successfully")


class Calculations:
    def __init__(self, data):
        logging.info("Initializing Calculations")
        self.data = data
        self.heads = sum(row[0] for row in data)
        self.tails = sum(row[1] for row in data)
        logging.info("Calculated counts: heads=%d tails=%d", self.heads, self.tails)

    def fractions(self):
        logging.info("Calculating fractions")
        total = self.heads + self.tails
        if total == 0:
            logging.error("No observations to calculate fractions")
            raise Exception("No observations")
        return self.heads / total, self.tails / total


class Analytics(Calculations):
    def predict_random(self, n):
        logging.info("Predicting random observations, n=%d", n)
        result = []
        for _ in range(n):
            if randint(0, 1) == 0:
                result.append([1, 0])
            else:
                result.append([0, 1])
        logging.info("Random prediction generated")
        return result

    def predict_last(self):
        logging.info("Getting last observation")
        if not self.data:
            logging.error("No data to get last observation")
            raise Exception("No data")
        return self.data[-1]

    def save_file(self, data, filename, ext):
        logging.info("Saving file: %s.%s", filename, ext)
        with open(f"{filename}.{ext}", "w") as f:
            f.write(data)
        logging.info("File saved successfully")
