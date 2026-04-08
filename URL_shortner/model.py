from pydantic import BaseModel,HttpUrl
class url_req(BaseModel):
    url:HttpUrl