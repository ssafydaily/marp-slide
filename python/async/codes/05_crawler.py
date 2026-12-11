# 실행 전 설치: pip install httpx
import asyncio
import time
import httpx

URLS = [
    'https://www.python.org',
    'https://docs.python.org/3/library/asyncio.html',
    'https://pypi.org',
    'https://github.com',
    'https://www.wikipedia.org',
]

def sync_fetch_all():
    with httpx.Client(timeout=10) as client:
        return [client.get(url).status_code for url in URLS]

async def fetch(client, url):
    r = await client.get(url)
    print(f'{r.status_code} {url} ({len(r.content):,} bytes)')
    return r.status_code

async def async_fetch_all():
    async with httpx.AsyncClient(timeout=10) as client:   # 커넥션 풀 공유
        return await asyncio.gather(*(fetch(client, u) for u in URLS))

start = time.perf_counter()
sync_fetch_all()
print(f'동기  : {time.perf_counter() - start:0.2f}초')

start = time.perf_counter()
asyncio.run(async_fetch_all())
print(f'비동기: {time.perf_counter() - start:0.2f}초')
