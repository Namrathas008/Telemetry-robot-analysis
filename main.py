import json

from api.app import router as ns
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from db.config import settings

app = FastAPI(title="Service",docs_url="/api/docs")
app.include_router(ns)

origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET","POST"],
    allow_headers=["*"],
)

if __name__ == '__main__':
    uvicorn.run('main:app', host="0.0.0.0", port=8002)  # Starts the uvicorn ASGI




