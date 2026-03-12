from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Task Manager API"}

@app.get("/hello")
def hello():
    return {"message": "Hello world"}