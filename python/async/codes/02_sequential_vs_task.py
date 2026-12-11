import asyncio
import time

async def work(name, delay):
    print(f'[{name}] 시작')
    await asyncio.sleep(delay)
    print(f'[{name}] 종료 ({delay}초)')
    return name

async def sequential():
    # await를 차례로 쓰면 하나가 끝나야 다음이 시작된다 → 순차 실행
    await work('A', 1)
    await work('B', 2)

async def concurrent():
    # create_task()는 코루틴을 즉시 이벤트 루프에 예약한다 → 동시 실행
    t1 = asyncio.create_task(work('A', 1))
    t2 = asyncio.create_task(work('B', 2))
    print(await t1, await t2)

for fn in (sequential, concurrent):
    start = time.perf_counter()
    asyncio.run(fn())
    print(f'{fn.__name__}: {time.perf_counter() - start:0.2f}초\n')
