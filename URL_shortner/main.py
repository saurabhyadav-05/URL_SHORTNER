from fastapi import FastAPI,HTTPException
from db import collection 
from model import url_req
from generate import generate_short_code
from fastapi.responses import RedirectResponse

app=FastAPI()

BASE_URL = "http://localhost:8000"

@app.post("/shortner")
def post_url(request:url_req):
    original_url=str(request.url)

    while True:
        short_url=generate_short_code()
        if not collection.find_one({"short_url":short_url}):
            break

    data={
        "original_url":original_url,
        "short_url":short_url
    }    

    collection.insert_one(data)
    return {"short_url":f'{BASE_URL}/{short_url}'}

@app.get("/{short_url}")
def redirect_url(short_url:str):
    data=collection.find_one({"short_url":short_url})

    if not data:
        raise HTTPException(status_code=404,detail="url not found")
    
    return RedirectResponse(url=data["original_url"])