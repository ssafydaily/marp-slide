---
marp: true
theme: dark-plus-code
paginate: true
style: |
  
---

# 그 밖의 비동기 기능

### [출처> realpython - Python's asyncio: A Hands-On Walkthrough](https://realpython.com/async-io-python/)

- 비동기 이터레이터 - `async for`
- 비동기 제너레이터와 비동기 컴프리헨션
- 비동기 컨텍스트 매니저 - `async with`

-------------

# 동기 vs 비동기 프로토콜

- 일반 `for`, `with` 는 내부에서 `await` 할 수 없다.
- 다음 항목을 가져오거나, 자원을 열고 닫는 과정 자체가 **I/O** 라면 비동기 버전이 필요하다.

| 동기 | 비동기 | 매직 메서드 |
| --- | --- | --- |
| `for x in it` | `async for x in ait` | `__aiter__`, `__anext__` |
| 제너레이터 (`def` + `yield`) | 비동기 제너레이터 (`async def` + `yield`) | - |
| `[x for x in it]` | `[x async for x in ait]` | - |
| `with cm as v` | `async with acm as v` | `__aenter__`, `__aexit__` |
| `StopIteration` | `StopAsyncIteration` | - |

- `async for`, `async with`, 비동기 컴프리헨션은 **`async def` 안에서만** 사용할 수 있다.

-------------

# 비동기 이터레이터

- `__aiter__()` : 비동기 이터레이터 자신을 반환
- `async def __anext__()` : 다음 값을 반환, 끝나면 `StopAsyncIteration` 발생

```python
class Ticker:
    def __init__(self, delay, count):
        self.delay, self.count, self.i = delay, count, 0

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.i >= self.count:
            raise StopAsyncIteration
        await asyncio.sleep(self.delay)      # 다음 값을 기다리는 동안 양보
        self.i += 1
        return self.i

async def main():
    async for tick in Ticker(0.5, 4):
        print('tick', tick)
```

> 실습: `codes/04_async_iterator.py`

-------------

# 비동기 제너레이터

- `async def` 함수 안에서 `yield` 를 사용하면 **비동기 제너레이터**가 된다.
- 클래스를 만들지 않고도 비동기 이터레이터를 간단히 만들 수 있다.

```python
async def powers_of_two(stop=10):
    exponent = 0
    while exponent < stop:
        yield 2 ** exponent
        exponent += 1
        await asyncio.sleep(0.1)   # 데이터를 비동기로 받아오는 상황을 가정

async def main():
    async for value in powers_of_two(5):
        print(value, end=' ')      # 1 2 4 8 16
```

- 활용 예: DB 커서에서 행을 조금씩 가져오기, 스트리밍 응답(LLM 토큰 스트림), 웹소켓 메시지 수신

-------------

# 비동기 컴프리헨션

```python
async def main():
    # 1) async for 컴프리헨션
    g = [i async for i in powers_of_two(10) if i % 3 == 1]
    print(g)                       # [1, 4, 16, 64, 256]

    # 2) 컴프리헨션 안에서 await
    print([await double(x) for x in range(5)])   # [0, 2, 4, 6, 8]
```

> 실습: `codes/04_async_generator.py`

<div class="callout warning">
<div class="callout-title">
  주의 - async for 는 동시 실행이 아니다
</div>
<code>async for</code> 와 <code>[await f(x) for x in ...]</code> 는 항목을 <b>하나씩 순서대로</b> 기다린다.
<br>
반복하는 동안 <b>다른 태스크</b>가 실행될 수 있을 뿐, 반복 자체가 병렬로 처리되지는 않는다.
<br>
여러 항목을 동시에 처리하려면 <code>gather()</code> 나 <code>TaskGroup</code> 을 사용해야 한다.
</div>

-------------

# 비동기 컨텍스트 매니저 - 클래스

- 연결/해제 자체가 I/O 인 자원: DB 커넥션, HTTP 세션, 파일, 락(lock)

```python
class AsyncConnection:
    def __init__(self, name):
        self.name = name

    async def __aenter__(self):
        await asyncio.sleep(0.2)          # 연결 수립 (I/O)
        print(f'[{self.name}] 연결')
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await asyncio.sleep(0.2)          # 연결 종료 (I/O)
        print(f'[{self.name}] 연결 종료')

    async def query(self, sql):
        await asyncio.sleep(0.1)
        return f'{sql} 결과'

async def main():
    async with AsyncConnection('db') as conn:
        print(await conn.query('SELECT 1'))
```

-------------

# 비동기 컨텍스트 매니저 - `@asynccontextmanager`

- `contextlib.asynccontextmanager` 데코레이터로 비동기 제너레이터를 컨텍스트 매니저로 만든다.
- `yield` 이전 = `__aenter__`, `yield` 이후(`finally`) = `__aexit__`

```python
from contextlib import asynccontextmanager

@asynccontextmanager
async def open_session(name):
    print(f'<{name}> 세션 시작')
    try:
        yield name.upper()
    finally:
        print(f'<{name}> 세션 정리')

async def main():
    async with open_session('web') as s:
        print('세션 값:', s)
```

> 실습: `codes/04_async_with.py`

-------------

## 실제 라이브러리에서의 사용 예

```python
# HTTP 클라이언트 (httpx)
async with httpx.AsyncClient() as client:
    r = await client.get('https://www.python.org')

# 파일 (aiofiles)
async with aiofiles.open('data.txt') as f:
    async for line in f:
        print(line)

# 동시성 제어
async with asyncio.Semaphore(3):
    ...

async with asyncio.TaskGroup() as tg:
    ...
```

- 이미 앞에서 사용한 `Semaphore`, `TaskGroup`, `timeout` 도 모두 비동기 컨텍스트 매니저이다.

-------------

# 정리

- **`async for`** : 다음 값을 가져오는 과정에서 `await` 가 필요할 때
  - 직접 구현: `__aiter__` + `__anext__` 또는 **비동기 제너레이터** (`async def` + `yield`)
- **비동기 컴프리헨션** : `[x async for x in ait]`, `[await f(x) for x in it]`
- **`async with`** : 자원의 획득/해제 과정에서 `await` 가 필요할 때
  - 직접 구현: `__aenter__` + `__aexit__` 또는 `@asynccontextmanager`
- 이들은 **문법적 편의**이며, 동시 실행은 여전히 태스크로 만들어야 한다.

-------------

# 실습 과제

1. `Ticker` 를 비동기 제너레이터 함수 `ticker(delay, count)` 로 다시 작성하시오.
2. 1~10 을 0.2초 간격으로 `yield` 하는 비동기 제너레이터를 만들고, 비동기 컴프리헨션으로 짝수만 모으시오.
3. 블록 진입/종료 시각과 경과 시간을 출력하는 `@asynccontextmanager` 기반 `timer()` 를 작성하시오.

```python
async with timer('작업'):
    await asyncio.sleep(1)
# 작업: 1.00초
```
