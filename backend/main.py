from fastapi import FastAPI
from db import get_connection
from mcp import nl_to_sql
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
import logging

# Load env
load_dotenv()

# Logging
logging.basicConfig(level=logging.INFO)

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/query")
def query(data: dict):
    try:
        user_query = data["query"]

        logging.info(f"User query: {user_query}")

        sql = nl_to_sql(user_query)

        logging.info(f"Generated SQL: {sql}")

        conn = get_connection()
        cur = conn.cursor()

        cur.execute(sql)

        rows = cur.fetchall()
        columns = [desc[0] for desc in cur.description]

        result = [dict(zip(columns, row)) for row in rows]

        return {
            "text": "Query executed successfully",
            "table": result
        }

    except Exception as e:
        logging.error(str(e))
        return {
            "text": "Error executing query",
            "error": str(e)
        }