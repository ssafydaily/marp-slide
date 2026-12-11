---
marp: true
theme: dark-plus-code
paginate: true
style: |
  
---

# Programming pattern

### [출처> realpython - Python's asyncio: A Hands-On Walkthrough](https://realpython.com/async-io-python/)

- 코루틴 체이닝 (Chaining Coroutines)
- 생산자-소비자 (Producer-Consumer) 와 `asyncio.Queue`
- 동시 실행 개수 제한 - `asyncio.Semaphore`

-------------

# 코루틴 체이닝 (Chaining Coroutines)

- 코루틴은 **awaitable** 이므로 다른 코루틴 안에서 `await` 할 수 있다.
- 앞 단계의 결과가 다음 단계의 입력이 되는 작업을 **체인**으로 연결한다.
  - 예) 웹 페이지 다운로드 → 링크 추출 → 링크된 페이지 다운로드

```
chain(9): part1(9) ──▶ part2(9, result9-1)
chain(6): part1(6) ──▶ part2(6, result6-1)      ← 체인끼리는 동시 실행
chain(3): part1(3) ──▶ part2(3, result3-1)
```

- **체인 내부는 순차**, **체인끼리는 동시**에 실행된다.

-------------

## 코루틴 체이닝 - 코드

```python
async def part1(n):
    i = random.randint(0, 10)
    print(f'part1({n}) {i}초 대기')
    await asyncio.sleep(i)
    return f'result{n}-1'

async def part2(n, arg):
    i = random.randint(0, 10)
    print(f'part2({n}, {arg}) {i}초 대기')
    await asyncio.sleep(i)
    return f'result{n}-2 derived from {arg}'

async def chain(n):
    p1 = await part1(n)          # part1 이 끝나야
    p2 = await part2(n, p1)      # part2 를 시작할 수 있다
    print(f'--> chain({n}) 완료: {p2}')

async def main(*args):
    await asyncio.gather(*(chain(n) for n in args))

asyncio.run(main(9, 6, 3))
```

> 실습: `codes/03_chained.py`

-------------

## 코루틴 체이닝 - 실행 결과

```
part1(9) 4초 대기
part1(6) 4초 대기
part1(3) 0초 대기
part2(3, result3-1) 4초 대기
part2(9, result9-1) 7초 대기
part2(6, result6-1) 4초 대기
--> chain(3) 완료: result3-2 derived from result3-1 (4.00초)
--> chain(6) 완료: result6-2 derived from result6-1 (8.01초)
--> chain(9) 완료: result9-2 derived from result9-1 (11.00초)
전체 11.00초
```

- 전체 시간 = **가장 긴 체인의 시간** (11초)
- 순차 실행했다면 4 + 8 + 11 = 23초

-------------

# 생산자-소비자 (Producer-Consumer)

![h:550](images/asyncio_pattern.png)

-------------

## 생산자-소비자 패턴

- **생산자(producer)** : 데이터를 만들어 큐에 넣는다. (예: URL 수집, 센서 데이터 수신)
- **소비자(consumer)** : 큐에서 데이터를 꺼내 처리한다. (예: 다운로드, DB 저장)
- 생산자와 소비자는 서로를 모른다. **큐(Queue)** 만을 통해 통신한다.
  - 생산 속도와 소비 속도가 달라도 큐가 완충 역할을 한다.

### `asyncio.Queue` 주요 메서드

| 메서드 | 설명 |
| --- | --- |
| `await q.put(item)` | 항목 추가 (`maxsize` 가 차면 대기) |
| `await q.get()` | 항목 꺼내기 (비어 있으면 대기) |
| `q.task_done()` | 꺼낸 항목의 처리가 끝났음을 알림 |
| `await q.join()` | 모든 항목이 `task_done()` 될 때까지 대기 |

-------------

## 생산자-소비자 - 코드

```python
async def produce(name, q):
    for _ in range(random.randint(1, 5)):
        await asyncio.sleep(random.random())
        item = random.randint(100, 999)
        await q.put((item, time.perf_counter()))
        print(f'생산자 {name}: {item} 추가')

async def consume(name, q):
    while True:
        await asyncio.sleep(random.random())
        item, t = await q.get()                    # 큐가 비면 대기
        print(f'  소비자 {name}: {item} 처리 ({time.perf_counter() - t:0.3f}초 대기)')
        q.task_done()
```

-------------

## 생산자-소비자 - `main()`

```python
async def main(nprod, ncon):
    q = asyncio.Queue()
    producers = [asyncio.create_task(produce(n, q)) for n in range(nprod)]
    consumers = [asyncio.create_task(consume(n, q)) for n in range(ncon)]

    await asyncio.gather(*producers)   # 1) 모든 생산 종료 대기
    await q.join()                     # 2) 큐가 완전히 처리될 때까지 대기
    for c in consumers:                # 3) 무한 루프 소비자 취소
        c.cancel()

asyncio.run(main(nprod=2, ncon=3))
```

- 소비자는 `while True` 로 동작하므로 **명시적으로 취소**해야 한다.
- `q.join()` 덕분에 큐에 남은 항목을 처리하기 전에 소비자를 취소하는 일이 없다.

> 실습: `codes/03_queue.py`

-------------

# 동시 실행 개수 제한 - `Semaphore`

- 수천 개의 요청을 한꺼번에 보내면 서버 차단, 커넥션 고갈 등이 발생한다.
- `asyncio.Semaphore(n)` : 동시에 **최대 n개** 의 코루틴만 블록에 진입하도록 제한

```python
async def fetch(i, sem):
    async with sem:                    # 동시에 최대 3개만 진입
        print(f'요청 {i} 시작')
        await asyncio.sleep(1)
        print(f'요청 {i} 완료')
        return i

async def main():
    sem = asyncio.Semaphore(3)
    results = await asyncio.gather(*(fetch(i, sem) for i in range(9)))
    print(results)        # 9개 / 3개씩 → 약 3초
```

> 실습: `codes/03_semaphore.py`

-------------

# 정리

| 패턴 | 언제 사용하는가 | 핵심 도구 |
| --- | --- | --- |
| 체이닝 | 단계별 의존 관계가 있는 작업 | `await` 연결 + `gather()` |
| 생산자-소비자 | 생산과 처리 속도가 다른 작업 | `asyncio.Queue` |
| 동시성 제한 | 외부 자원(서버, DB) 보호 | `asyncio.Semaphore` |

-------------

# 실습 과제

1. `03_chained.py` 에 세 번째 단계 `part3(n, arg)` 을 추가하시오.
2. `03_queue.py` 에서 `asyncio.Queue(maxsize=2)` 로 바꾸고 생산자의 동작이 어떻게 달라지는지 관찰하시오.
3. `03_queue.py` 에서 소비자 수(`ncon`)를 1, 3, 5 로 바꿔가며 전체 실행 시간을 비교하시오.
4. `03_semaphore.py` 의 제한 값을 1, 3, 9 로 바꿔 실행 시간을 비교하고 이유를 설명하시오.
