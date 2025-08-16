from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Influence OS AI Agent running!"}
