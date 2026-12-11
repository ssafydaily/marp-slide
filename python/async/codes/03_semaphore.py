import asyncio
import time

async def fetch(i, sem):
    async with sem:                    # 동시에 최대 N개만 진입
        print(f'요청 {i} 시작')
        await asyncio.sleep(1)         # 네트워크 요청이라고 가정
        print(f'요청 {i} 완료')
        return i

async def main():
    sem = asyncio.Semaphore(3)         # 동시 실행 개수 제한 = 3
    results = await asyncio.gather(*(fetch(i, sem) for i in range(9)))
    print(results)

start = time.perf_counter()
asyncio.run(main())
print(f'전체 {time.perf_counter() - start:0.2f}초')   # 9개 / 3개씩 → 약 3초
