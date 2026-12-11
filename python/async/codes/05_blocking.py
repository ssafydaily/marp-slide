import asyncio
import time

async def bad(i):
    time.sleep(1)                    # 블로킹! 이벤트 루프 전체가 멈춘다
    return i

async def good(i):
    await asyncio.sleep(1)           # 논블로킹: 제어권을 이벤트 루프에 반환
    return i

def legacy_io(i):
    time.sleep(1)                    # 바꿀 수 없는 동기 라이브러리라고 가정
    return i

async def wrapped(i):
    # 블로킹 함수를 별도 스레드에서 실행 (Python 3.9+)
    return await asyncio.to_thread(legacy_io, i)

async def run(fn):
    start = time.perf_counter()
    await asyncio.gather(*(fn(i) for i in range(3)))
    print(f'{fn.__name__:8}: {time.perf_counter() - start:0.2f}초')

async def main():
    for fn in (bad, good, wrapped):
        await run(fn)

asyncio.run(main())
