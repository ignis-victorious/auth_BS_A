#
#  Import LIBRARIES
from fastapi import Depends, FastAPI

#  Import FILES
from auth import authenticate_user

#
#  ______________________


app = FastAPI(title="Authentication Demo", version="1.0.0")


@app.get(path="/")
async def root() -> dict[str, str]:
    return {"message": "Welcome to FastAPI Authentication Demo"}


@app.get(path="/protected")
async def protected_route(current_user: str = Depends(dependency=authenticate_user)) -> dict[str, str]:
    return {"message": f"Hello {current_user}, this is a protected route!"}


#
#  Import LIBRARIES
#  Import FILES
#
#  ______________________
