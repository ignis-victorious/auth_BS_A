#
#  Import LIBRARIES
import secrets

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

#  Import FILES
#
#  ______________________


security = HTTPBasic()


def authenticate_user(credentials: HTTPBasicCredentials = Depends(dependency=security)) -> str:
    # In a real application, you'd verify against a database
    correct_username: bool = secrets.compare_digest(credentials.username, "admin")
    correct_password: bool = secrets.compare_digest(credentials.password, "secret")

    if not (correct_username and correct_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )

    return credentials.username
