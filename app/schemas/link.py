from pydantic import BaseModel, Field, HttpUrl

class Link(BaseModel):
    url: HttpUrl = Field (title="URL", description="The original URL to be shortened")