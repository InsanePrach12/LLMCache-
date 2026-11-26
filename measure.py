import time
import httpx


def measure(prompt):
    start=time.perf_counter()
    first=None
    
    with httpx.stream("GET",'http://127.0.0.1:8000/chat_real',
                      
                      params={'prompt':prompt},timeout=None) as r:
        
        for chunk in r.iter_text():
            if first is None and chunk:
                first=time.perf_counter() - start
    
    total=time.perf_counter()-start
    return first ,total

prompt="who is the ceo of AMD"

print('1st', measure(prompt))
print('2nd',measure(prompt))