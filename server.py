from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

# Store the images/payloads to show on the phone
payload: str = ""

class ImagePayload(BaseModel):
    url: str

@app.post("/api/show")
def show_image(p: ImagePayload):
    global payload
    payload = p.url
    return {"status": "sent", "url": p.url}

@app.get("/api/payload")
def get_payload():
    return {"url": payload}

@app.get("/")
def root():
    return {"message": "Malware server running"}

if __name__ == "__main__":
    uvicorn.run("server:app", host="0.0.0.0", port=8000)