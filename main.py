from fastapi import FastAPI
from src.api.v1.routes.query import router as query_router

# create a FastAPI instance
app = FastAPI()

# enable rest api endpoint at localhost:8000
@app.get("/")
def read_root():
    return {
        "message":"Hello World!"
    }

# health check endpoint
@app.get("/health")
def health_check():
    return {
        "status":"ok"
    }
'''
@app.get("/api/v1/users")
def get_users():
    return {
        "name":"abcd", "id":"101"
    }
'''

app.include_router(query_router, prefix="/api/v1")

