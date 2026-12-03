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
    return first ,total,prompt

prompt="How do I reset my password?"

print('1st', measure(prompt))
print('2nd',measure(prompt))
print('3rd',measure(prompt='I forgot my password, how can I change it?'))
print('4th',measure(prompt='How do I reset my router?'))
print('5th',measure(prompt='How do I disable dark mode?'))
print('6th',measure(prompt='How do I enable dark mode?'))
print('7th',measure(prompt='How do I change my pass'))
