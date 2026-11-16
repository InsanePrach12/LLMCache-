import httpx
import time
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app=FastAPI()
MOCK_URL="http://127.0.0.1:8001/chat"


@app.get('/chat')
async def chat(prompt:str):
    async def stream():
        start=time.perf_counter()
        first_chunk_time=None
        async with httpx.AsyncClient(timeout=None) as client:
            async with client.stream("GET", MOCK_URL,params={"prompt":prompt}) as response:
                async for chunk in response.aiter_text():
                    if first_chunk_time==None:
                        first_chunk_time=time.perf_counter()-start
                    yield chunk
        
        total=time.perf_counter()-start
        print(f'TTFT: {first_chunk_time: .3f}s | Total: {total:.3f}s | prompt : {prompt}')
        
    return StreamingResponse(stream(),media_type="text/plain")