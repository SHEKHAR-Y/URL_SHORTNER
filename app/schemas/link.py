from uuid import UUID
from pydantic import BaseModel, Field, HttpUrl

class Link(BaseModel):
    url: HttpUrl = Field (title="URL", description="The original URL to be shortened")

class LinkResponse(BaseModel):
    id: UUID = Field(title="new link")
    original: str = Field(title="original url")
    shortened_url: str = Field(title="new url")

class URLId(BaseModel):
    id: UUID = Field(title="url id")