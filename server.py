from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

# Store the image/payload to show on the phone
payload: str = ""
# When True, the app is closed / takeover paused
stopped: bool = False

class ImagePayload(BaseModel):
    url: str

@app.post("/api/show")
def show_image(p: ImagePayload):
    global payload, stopped
    payload = p.url
    stopped = False  # new image => resume takeover
    return {"status": "sent", "url": p.url}

@app.post("/api/stop")
def stop_takeover():
    global stopped
    stopped = True
    return {"status": "stopped"}

@app.post("/api/start")
def start_takeover():
    global stopped
    stopped = False
    return {"status": "started", "url": payload}

@app.get("/api/payload")
def get_payload():
    return {"url": payload, "stopped": stopped}

@app.get("/")
def root():
    return {"message": "Malware server running", "url": payload, "stopped": stopped}

if __name__ == "__main__":
    uvicorn.run("server:app", host="0.0.0.0", port=8000)