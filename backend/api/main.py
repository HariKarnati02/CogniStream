from fastapi.middleware.cors import CORSMiddleware
import os
import clickhouse_connect
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

app = FastAPI(title="CogniStream API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_database():
    return clickhouse_connect.get_client(
        host="127.0.0.1",
        port=8123,
        username="default",
        password=os.getenv("CLICKHOUSE_PASSWORD"),
        database="cognistream"
    )

@app.get("/")
def home():
    return {"message": "Welcome to CogniStream API"}

@app.get("/status")
def status():
    return {"status": "CogniStream is running"}

@app.get("/activities")
def get_activities():
    client = get_database()

    result = client.query(
        "SELECT * FROM developer_activities LIMIT 100"
    )

    data = [
        {
            "source": row[0],
            "developer": row[1],
            "activity": row[2],
            "timestamp": row[3],
            "hour": row[4],
            "day": row[5]
        }
        for row in result.result_rows
    ]

    client.close()

    return {"total_records": len(data), "activities": data}

@app.get("/productivity")
def get_productivity():
    client = get_database()

    result = client.query("""
        SELECT activity, COUNT(*)
        FROM developer_activities
        WHERE activity IN ('Coding', 'Research', 'Debugging')
        GROUP BY activity
    """)

    data = {
        row[0]: row[1]
        for row in result.result_rows
    }

    client.close()

    return {
        "focus_activities": data,
        "total_focus_records": sum(data.values())
    }

@app.get("/focus")
def get_focus():
    client = get_database()

    result = client.query("""
        SELECT activity, COUNT(*)
        FROM developer_activities
        WHERE activity IN ('Coding', 'Research', 'Debugging')
        GROUP BY activity
    """)

    focus_data = {
        row[0]: row[1]
        for row in result.result_rows
    }

    total_focus = sum(focus_data.values())

    client.close()

    return {
        "focus_activities": focus_data,
        "total_focus_records": total_focus
    }