import asyncio
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

N = 6

def io_task(i):
    time.sleep(1)                                  # I/O 대기 흉내
    return i

def cpu_task(i):
    return sum(x * x for x in range(3_000_000))    # CPU 연산

async def aio_task(i):
    await asyncio.sleep(1)
    return i

async def aio_main():
    return await asyncio.gather(*(aio_task(i) for i in range(N)))

def timeit(label, fn):
    start = time.perf_counter()
    fn()
    print(f'{label:18}: {time.perf_counter() - start:0.2f}초')

if __name__ == '__main__':      # multiprocessing은 이 가드가 필요하다 (Windows)
    print('--- I/O 바운드 ---')
    timeit('순차', lambda: [io_task(i) for i in range(N)])
    with ThreadPoolExecutor(N) as ex:
        timeit('threading', lambda: list(ex.map(io_task, range(N))))
    timeit('asyncio', lambda: asyncio.run(aio_main()))

    print('--- CPU 바운드 ---')
    timeit('순차', lambda: [cpu_task(i) for i in range(N)])
    with ThreadPoolExecutor(N) as ex:
        timeit('threading (GIL)', lambda: list(ex.map(cpu_task, range(N))))
    with ProcessPoolExecutor() as ex:
        timeit('multiprocessing', lambda: list(ex.map(cpu_task, range(N))))
