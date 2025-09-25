from app.db import SessionLocal
from app import models
from sqlalchemy import func

def top_items(limit: int = 5):
    """
    Return the most popular items based on number of logged events.
    """
    session = SessionLocal()

    results = (
        session.query(models.Event.itemid, func.count(models.Event.id).label("count"))
        .filter(models.Event.itemid != None) 
        .group_by(models.Event.itemid)
        .order_by(func.count(models.Event.id).desc())
        .limit(limit)
        .all()
    )

    session.close()

    return [row[0] for row in results]
