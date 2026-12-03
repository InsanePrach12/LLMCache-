import httpx
import time
import os
import numpy as np 
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from openai import AsyncOpenAI
from guards import safe_to_reuse
from sentence_transformers import SentenceTransformer
load_dotenv()
app=FastAPI()
MOCK_URL="http://127.0.0.1:8001/chat"
client=AsyncOpenAI(
    base_url= "https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"]
)
Model="openai/gpt-oss-120b"

sentence_transformer=SentenceTransformer("all-MiniLM-L6-v2")

cache={

}

entries=[]

stats={
    'Hit':0,
    'Miss':0
}

Threshold=0.75

@app.get('/chat_real')
async def chat_real(prompt:str,tenant:str ="default"):
    async def stream():
        start=time.perf_counter()
        first=None
        pieces=[]
        if (tenant,prompt) in cache:
           stats['Hit']+=1
           first=time.perf_counter()-start
           yield cache[(tenant,prompt)]
           total=time.perf_counter()-start
           print(f"REAL TTFT: {first} | total: {total:.3f}s | prompt: {prompt} | HIT", flush=True)
           return

        
        A=sentence_transformer.encode(prompt,normalize_embeddings=True)
        
        mine = [e for e in entries if e["tenant"] == tenant]
        if mine:
            vectors=np.array([e["vector"] for e in entries])
            scores= vectors @ A
            best=int(scores.argmax())
            best_score=float(scores[best])
            best_entry=mine[best]
            print(f"best_score={best_score:.3f} | guard={safe_to_reuse(prompt, best_entry['prompt'])} | matched: {best_entry['prompt']}", flush=True)
            if best_score>=Threshold and safe_to_reuse(prompt,best_entry['prompt']):
                first = time.perf_counter() - start
                yield best_entry['answer']
                total = time.perf_counter() - start
                print(f"REAL TTFT: {first} | total: {total:.3f}s | prompt: {prompt} | HIT", flush=True)
                
                return 
            
        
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
        if pieces:
            cache[(tenant,prompt)]=''.join(pieces)
            entries.append({'tenant':tenant,'prompt':prompt,'vector':A,'answer':''.join(pieces)})
        total=time.perf_counter()-start
        print(f"REAL TTFT: {first} | total: {total:.3f}s | prompt: {prompt}| MISS", flush=True)

    return StreamingResponse(stream(),media_type="text/plain")
