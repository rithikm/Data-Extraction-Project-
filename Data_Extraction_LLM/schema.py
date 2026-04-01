from typing import Optional
from pydantic import BaseModel, Field

class PersonDetails(BaseModel):
    """Information about a person."""
    name: Optional [str] = Field(default=None, description="The name of the person.")
    age: Optional[int] = Field(default=None, description="The age of the person.")
    company: Optional[str] = Field(default=None, description="The company the person works for.")