from pydantic import BaseModel, AnyHttpUrl

class URLItem(BaseModel):
    original_url: AnyHttpUrl