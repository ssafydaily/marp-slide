import asyncio

# 비동기 제너레이터: async def + yield
async def powers_of_two(stop=10):
    exponent = 0
    while exponent < stop:
        yield 2 ** exponent
        exponent += 1
        await asyncio.sleep(0.1)   # 데이터를 비동기로 받아오는 상황을 가정

async def double(x):
    await asyncio.sleep(0.01)
    return x * 2

async def main():
    # async for: 비동기 이터러블 순회
    async for value in powers_of_two(5):
        print(value, end=' ')
    print()

    # 비동기 컴프리헨션
    g = [i async for i in powers_of_two(10) if i % 3 == 1]
    print(g)                       # [1, 4, 16, 64, 256]

    # 일반 컴프리헨션 안에서 await 사용 (순차 실행된다!)
    print([await double(x) for x in range(5)])

asyncio.run(main())
