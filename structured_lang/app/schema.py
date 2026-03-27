from pydantic import BaseModel, Field
from typing import Optional

class UserModel(BaseModel):
    name : str = Field(..., description="The name of the user")
    age : int = Field(..., description="The age of the user")
    phone_number : int = Field(..., description="The phone number of the user")
    city : str = Field(..., description="The city of the user")

class UserModel2(BaseModel):
    name: Optional[str] = Field(
        default=None,
        description="Full name of the user. Do NOT guess.",
        examples=["John Doe"]
    )
    age: Optional[int] = Field(
        default=None,
        description="Age in years. Only if explicitly mentioned.",
        examples=[25]
    )
    phone_number: Optional[int] = Field(
        default=None,
        description="Valid phone number.",
        examples=[9876543210]
    )
    city: Optional[str] = Field(
        default=None,
        description="City name. Fix spelling if needed.",
        examples=["Chennai"]
    )