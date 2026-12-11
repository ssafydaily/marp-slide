import asyncio
import random

async def makerandom(idx, threshold=6):
    print(f'makerandom({idx}) 시작')
    i = random.randint(0, 10)
    while i <= threshold:
        print(f'  makerandom({idx}) == {i} → 너무 작음, 재시도')
        await asyncio.sleep(idx + 1)
        i = random.randint(0, 10)
    print(f'---> makerandom({idx}) 완료: {i}')
    return i

async def with_gather():
    # gather: 결과를 '전달한 순서대로' 리스트로 반환
    return await asyncio.gather(*(makerandom(i, 10 - i - 1) for i in range(3)))

async def with_taskgroup():
    # TaskGroup (Python 3.11+): 블록을 벗어날 때 모든 태스크 완료를 보장
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(makerandom(i, 10 - i - 1)) for i in range(3)]
    return [t.result() for t in tasks]

random.seed(444)
print('gather   :', asyncio.run(with_gather()))
print('TaskGroup:', asyncio.run(with_taskgroup()))
