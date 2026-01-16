#
#  Import LIBRARIES
from fastapi import FastAPI

#  Import FILES
#
#  ______________________


app = FastAPI(title="Authentication Demo", version="1.0.0")


@app.get(path="/")
async def root() -> dict[str, str]:
    return {"message": "Welcome to FastAPI Authentication Demo"}
