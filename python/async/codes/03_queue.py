import asyncio
import random
import time

async def produce(name, q):
    n = random.randint(1, 5)
    for _ in range(n):
        await asyncio.sleep(random.random())       # 데이터 생성에 걸리는 시간
        item = random.randint(100, 999)
        await q.put((item, time.perf_counter()))
        print(f'생산자 {name}: {item} 추가')

async def consume(name, q):
    while True:
        await asyncio.sleep(random.random())       # 처리 준비 시간
        item, t = await q.get()                    # 큐가 비면 여기서 대기
        print(f'  소비자 {name}: {item} 처리 ({time.perf_counter() - t:0.3f}초 대기)')
        q.task_done()                              # 처리 완료 알림

async def main(nprod, ncon):
    q = asyncio.Queue()
    producers = [asyncio.create_task(produce(n, q)) for n in range(nprod)]
    consumers = [asyncio.create_task(consume(n, q)) for n in range(ncon)]
    await asyncio.gather(*producers)   # 1) 모든 생산 종료 대기
    await q.join()                     # 2) 큐의 모든 항목이 task_done 될 때까지 대기
    for c in consumers:                # 3) 무한 루프 소비자 취소
        c.cancel()

random.seed(444)
start = time.perf_counter()
asyncio.run(main(nprod=2, ncon=3))
print(f'전체 {time.perf_counter() - start:0.2f}초')
