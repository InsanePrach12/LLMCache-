import httpx
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app=FastAPI()
MOCK_URL="http://localhost:8001/chat"


@app.get('/chat')
async def chat(prompt:str):
    async def stream():
        async with httpx.AsyncClient(timeout=None) as client:
            async with client.stream("GET", MOCK_URL,params={"prompt":prompt}) as response:
                async for chunk in response.aiter_text():
                    yield chunk
        
    return StreamingResponse(stream(),media_type="text/plain")