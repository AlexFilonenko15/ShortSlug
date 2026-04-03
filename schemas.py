from pydantic import BaseModel, Field

class Long_url(BaseModel):
    url: str = Field(min_length=10, max_length=100)