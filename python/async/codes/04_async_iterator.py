import asyncio

class Ticker:
    """__aiter__ / __anext__ 를 구현한 비동기 이터레이터"""
    def __init__(self, delay, count):
        self.delay = delay
        self.count = count
        self.i = 0

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.i >= self.count:
            raise StopAsyncIteration   # 비동기 반복 종료 신호
        await asyncio.sleep(self.delay)
        self.i += 1
        return self.i

async def main():
    async for tick in Ticker(0.5, 4):
        print('tick', tick)

asyncio.run(main())
