import asyncio
import random
import time

async def part1(n):
    i = random.randint(0, 10)
    print(f'part1({n}) {i}초 대기')
    await asyncio.sleep(i)
    result = f'result{n}-1'
    print(f'part1({n}) 반환 → {result}')
    return result

async def part2(n, arg):
    i = random.randint(0, 10)
    print(f'part2({n}, {arg}) {i}초 대기')
    await asyncio.sleep(i)
    result = f'result{n}-2 derived from {arg}'
    print(f'part2({n}, {arg}) 반환 → {result}')
    return result

async def chain(n):
    # part1의 결과가 part2의 입력 → 체인 내부는 순차, 체인끼리는 동시
    start = time.perf_counter()
    p1 = await part1(n)
    p2 = await part2(n, p1)
    print(f'--> chain({n}) 완료: {p2} ({time.perf_counter() - start:0.2f}초)')

async def main(*args):
    await asyncio.gather(*(chain(n) for n in args))

random.seed(444)
start = time.perf_counter()
asyncio.run(main(9, 6, 3))
print(f'전체 {time.perf_counter() - start:0.2f}초')
