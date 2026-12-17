
from fastapi import FastAPI

app = FastAPI()


# from fastapi.middleware.cors import CORSMiddleware
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=[
#         "http://127.0.0.1:5500",
#         "http://localhost:5500"
#     ],
#     allow_credentials=False,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )



@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


@app.get("/api/data")
def get_data():
    return {
        "message": "Hello from FastAPI!",
        "course": "Python and FastAPI",
        "status": "Success"
    }


