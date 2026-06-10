from fastapi import FastAPI

app = FastAPI()

@app.get("/apa")
def read_root():
    return {"message": "Hello World"}