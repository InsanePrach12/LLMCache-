import httpx
import time
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from openai import AsyncOpenAI

load_dotenv()
app=FastAPI()
MOCK_URL="http://127.0.0.1:8001/chat"
client=AsyncOpenAI(
    base_url= "https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"]
)
Model="openai/gpt-oss-120b"

cache={
    'Hi':'Hi I am groq bot how can i help you',
    'Hello':'Hello I am groq bot how can i help you'
}
stats={
    'Hit':0,
    'Miss':0
}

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

@app.get('/chat_real')
async def chat_real(prompt:str):
    async def stream():
        start=time.perf_counter()
        first=None
        pieces=[]
        if prompt in cache:
           stats['Hit']+=1
           first=time.perf_counter()-start
           yield cache[prompt]
           total=time.perf_counter()-start
           print(f"REAL TTFT: {first} | total: {total:.3f}s | prompt: {prompt} | HIT", flush=True)
           return
       
        stats['Miss']+=1
        response=await client.chat.completions.create(
            model=Model,
            messages=[{"role":'user','content':prompt}],
            stream=True   
        )
        
        async for chunk in response:
            if not chunk.choices:
                continue
            text=chunk.choices[0].delta.content
            if text:
                if first is None:
                    first=time.perf_counter()-start
                pieces.append(text)
                yield text

        cache[prompt]=''.join(pieces)
        total=time.perf_counter()-start
        print(f"REAL TTFT: {first} | total: {total:.3f}s | prompt: {prompt}| MISS", flush=True)
    
    return StreamingResponse(stream(),media_type="text/plain")
            