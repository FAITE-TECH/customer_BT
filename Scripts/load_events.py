import csv
from app.db import SessionLocal, init_db
from app import models

init_db()
session = SessionLocal()

with open("events.csv") as f:
    reader = csv.DictReader(f, delimiter="\t")
    for row in reader:
        ev = models.Event(
            visitorid=row["visitorid"],
            event=row["event"],
            itemid=row["itemid"],
            transactionid=row.get("transactionid")
        )
        session.add(ev)
    session.commit()

session.close()
print("Events loaded into Postgres")
