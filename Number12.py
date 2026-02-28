import os

from fastapi import FastAPI
from fastapi.responses import FileResponse

Number12 = FastAPI()


@Number12.get("/")
async def read_root():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.join(current_dir, "index.html")
    return FileResponse(html_path)
