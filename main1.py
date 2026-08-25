#async/await demo
import time
import asyncio
from fastapi import FastAPI


# def task():
#     time.sleep(3)
#     return "Done"

# async def task():
#     await asyncio.sleep(3)
#     return "Done"
    
app = FastAPI()
@app.get('/')
async def home():
    await asyncio.sleep(3)
    return {
        "message":"Async API"
    }