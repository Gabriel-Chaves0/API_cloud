from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
async def hello():
    return {"Hello": "World"}

@app.post("/auth/me")
async def auth_me(request: Request):
    client_host = request.client.host if request.client else "desconhecido"
    return {"user": client_host, "ping": "pong"}
