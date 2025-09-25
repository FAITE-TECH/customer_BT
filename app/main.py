from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import EventIn, EventOut
from app.db import init_db, SessionLocal
from app import models, recommender
import uvicorn

app = FastAPI(title="Real-Time Customer Behavior Tracker")

origins = [
    "http://localhost:5173",  # React (Vite dev server)
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,      # list of allowed origins
    allow_credentials=True,
    allow_methods=["*"],        # allow all methods (GET, POST, etc.)
    allow_headers=["*"],        # allow all headers
)

init_db()

@app.post("/events", response_model=EventOut)
def create_event(event: EventIn):
    session = SessionLocal()
    db_event = models.Event(
        timestamp=event.timestamp,
        visitorid=event.visitorid,
        event=event.event,
        itemid=event.itemid,
        transactionid=event.transactionid
    )
    session.add(db_event)
    session.commit()
    session.refresh(db_event)
    session.close()
    return db_event

@app.get("/recommendations")
def get_recommendations():
    return {"top_items": recommender.top_items()}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
