import asyncio

async def ok(n):
    await asyncio.sleep(0.1)
    return n

async def fail():
    await asyncio.sleep(0.1)
    raise ValueError('실패!')

async def slow():
    await asyncio.sleep(5)
    return 'slow'

async def main():
    # 1) return_exceptions=True: 예외도 결과 리스트에 담아서 반환
    results = await asyncio.gather(ok(1), fail(), ok(3), return_exceptions=True)
    print(results)          # [1, ValueError('실패!'), 3]

    # 2) wait_for: 제한 시간 초과 시 TimeoutError
    try:
        await asyncio.wait_for(slow(), timeout=1)
    except TimeoutError:
        print('wait_for: 1초 초과로 취소됨')

    # 3) asyncio.timeout (Python 3.11+): 블록 전체에 제한 시간 적용
    try:
        async with asyncio.timeout(1):
            await slow()
    except TimeoutError:
        print('timeout 블록: 1초 초과로 취소됨')

asyncio.run(main())
