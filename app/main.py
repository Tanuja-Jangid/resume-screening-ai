
from fastapi import FastAPI

app = FastAPI(title="Resume Screening AI")

@app.get("/")
def home():
    return {"message":"Resume Screening AI Running"}
