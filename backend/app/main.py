from fastapi import FastAPI

app = FastAPI(title="Livebl API")

@app.get("/")
def root():
    return {"message": "Livabl API running"}
