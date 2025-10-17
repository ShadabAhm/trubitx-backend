from typing import Annotated
from pydantic import BaseModel, EmailStr, constr

class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: Annotated[str, constr(min_length=8, max_length=256)]
    confirm_password: Annotated[str, constr(min_length=8, max_length=256)]
    company: str
    terms_accepted: bool


class UserLogin(BaseModel):
    email: EmailStr
    password: str
