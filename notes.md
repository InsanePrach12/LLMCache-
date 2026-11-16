# Baseline: no cache (2026-11-16)

Setup: mock LLM (0.1s per word, 13 words) on 127.0.0.1:8001,
gateway on :8000, one new httpx client per request,
20 sequential requests with prompt "hello", on my laptop (Windows).

Results:
- TTFT: avg 0.168s, median 0.165s, range 0.150-0.231s
- Total: avg 1.491s, range 1.434-1.548s

Notes: gateway overhead is about 0.17s before the first word.
Changing localhost to 127.0.0.1 cut TTFT from ~0.5s to ~0.17s.

## Raw log
(paste logs here)
INFO:     127.0.0.1:12026 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.231s | Total: 1.548s | prompt : hello
INFO:     127.0.0.1:12029 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.159s | Total: 1.448s | prompt : hello
INFO:     127.0.0.1:12050 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.193s | Total: 1.503s | prompt : hello
INFO:     127.0.0.1:12053 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.171s | Total: 1.467s | prompt : hello
INFO:     127.0.0.1:12056 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.165s | Total: 1.470s | prompt : hello
INFO:     127.0.0.1:9843 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.196s | Total: 1.487s | prompt : hello
INFO:     127.0.0.1:9846 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.166s | Total: 1.434s | prompt : hello
INFO:     127.0.0.1:9867 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.183s | Total: 1.521s | prompt : hello
INFO:     127.0.0.1:9870 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.168s | Total: 1.513s | prompt : hello
INFO:     127.0.0.1:9873 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.157s | Total: 1.498s | prompt : hello
INFO:     127.0.0.1:9876 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.168s | Total: 1.478s | prompt : hello
INFO:     127.0.0.1:9879 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.173s | Total: 1.517s | prompt : hello
INFO:     127.0.0.1:9882 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.175s | Total: 1.511s | prompt : hello
INFO:     127.0.0.1:9885 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.150s | Total: 1.463s | prompt : hello
INFO:     127.0.0.1:9888 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.160s | Total: 1.494s | prompt : hello
INFO:     127.0.0.1:9891 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.152s | Total: 1.468s | prompt : hello
INFO:     127.0.0.1:9894 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.151s | Total: 1.458s | prompt : hello
INFO:     127.0.0.1:9897 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.155s | Total: 1.486s | prompt : hello
INFO:     127.0.0.1:9900 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.156s | Total: 1.495s | prompt : hello
INFO:     127.0.0.1:9903 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.167s | Total: 1.509s | prompt : hello
INFO:     127.0.0.1:9906 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.153s | Total: 1.491s | prompt : hello
INFO:     127.0.0.1:9909 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.162s | Total: 1.505s | prompt : hello
INFO:     127.0.0.1:9912 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.160s | Total: 1.504s | prompt : hello
INFO:     127.0.0.1:9915 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.167s | Total: 1.501s | prompt : hello
INFO:     127.0.0.1:9918 - "GET /chat?prompt=hello HTTP/1.1" 200 OK
TTFT:  0.160s | Total: 1.502s | prompt : hello