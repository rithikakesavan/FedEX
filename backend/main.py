from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from database import Base, engine, SessionLocal
from models import Case
from ai_logic import assign_priority, assign_dca
import pandas as pd

app = FastAPI(title="AIRA Backend")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "AIRA Backend Running"}

@app.post("/ingest")
def ingest_cases():
    df = pd.read_csv("../data/cases.csv")
    db = SessionLocal()

    for _, row in df.iterrows():
        priority = assign_priority(row["amount"], row["days_overdue"])
        dca = assign_dca(priority)

        case = Case(
            customer_name=row["customer_name"],
            amount=row["amount"],
            days_overdue=row["days_overdue"],
            priority=priority,
            assigned_dca=dca,
            status="Open"
        )
        db.add(case)

    db.commit()
    return {"status": "Cases ingested successfully"}

@app.get("/cases")
def get_cases():
    db = SessionLocal()
    cases = db.query(Case).all()
    return cases
