import csv, time, requests

API = "http://127.0.0.1:8000/events"

with open("events.csv") as f:
    reader = csv.DictReader(f, delimiter="\t")
    for row in reader:
        ev = {
            "visitorid": row["visitorid"],
            "event": row["event"],
            "itemid": row["itemid"],
            "transactionid": row.get("transactionid"),
        }
        r = requests.post(API, json=ev)
        print(r.json())
        time.sleep(0.1)  # simulate 10 events/sec
