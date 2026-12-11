---
marp: true
theme: dark-plus-code
paginate: true
style: |
  
---

# asyncio in Python

### [출처> realpython - Python's asyncio: A Hands-On Walkthrough](https://realpython.com/async-io-python/)

- `async` / `await` 키워드
- 이벤트 루프와 `asyncio.run()`
- 태스크(Task): `create_task()`, `gather()`, `TaskGroup`
- 예외 처리와 타임아웃

-----------

# `async` 와 `await` 키워드

- **`async def`** : 네이티브 코루틴(또는 비동기 제너레이터)을 정의한다.
- **`await`** : 코루틴의 실행을 일시 중단하고 **제어권을 이벤트 루프에 돌려준다.**
  - 기다리던 작업(awaitable)이 끝나면 중단된 지점부터 다시 실행된다.
- **`async with`**, **`async for`** : 비동기 컨텍스트 매니저 / 비동기 이터레이터 (→ 04장)

```python
async def g():
    r = await f()   # 여기서 g()는 일시 중단, f()의 결과가 나오면 재개
    return r
```

> `await f()` 는 "f()가 끝날 때까지 나는 쉬고 있을 테니, 그동안 다른 코루틴을 실행해라" 라는 의미

-----------

## 코루틴 작성 규칙

| 구분 | 가능 여부 |
| --- | --- |
| `async def` 안에서 `await`, `return` 사용 | O |
| `async def` 안에서 `yield` 사용 | O (비동기 제너레이터) |
| `async def` 안에서 `yield from` 사용 | X `SyntaxError` |
| 일반 `def` 안에서 `await` 사용 | X `SyntaxError` |
| `await` 뒤에 일반 함수/값 사용 | X `TypeError` (awaitable 만 가능) |

- **awaitable** : `await` 뒤에 올 수 있는 객체
  - 코루틴(coroutine), 태스크(Task), 퓨처(Future)

-----------

## 코루틴 작성 규칙 - 예시

```python
async def f(x):
    y = await z(x)      # OK - await 와 return 사용 가능
    return y

async def g(x):
    yield x             # OK - 비동기 제너레이터

async def m(x):
    yield from gen(x)   # SyntaxError

def m(x):
    y = await z(x)      # SyntaxError (async def 가 아님)
    return y
```

-----------

## 코루틴 함수 vs 코루틴 객체

- 코루틴 함수를 **호출하면 본문이 실행되지 않는다.** 코루틴 **객체**만 생성된다.
- 실제 실행은 `await` 하거나 이벤트 루프에 넘겨야 시작된다.

```python
import asyncio

async def greet(name):
    await asyncio.sleep(0.5)
    return f'Hello, {name}'

coro = greet('python')
print(type(coro))          # <class 'coroutine'>
coro.close()

async def main():
    msg = await greet('asyncio')
    print(msg)             # Hello, asyncio

asyncio.run(main())
```

> 실습: `codes/02_coroutine_object.py`

-----------

<div class="callout warning">
<div class="callout-title">
  주의 - await 를 빠뜨리는 실수
</div>

`greet('python')` 처럼 `await` 없이 호출하면 아무 일도 일어나지 않고,
<br>
`RuntimeWarning: coroutine 'greet' was never awaited` 경고만 출력된다.
</div>

```python
async def main():
    greet('python')          # X 실행되지 않음
    await greet('python')    # O 실행됨
```

-----------

# 이벤트 루프 (Event Loop)

- 코루틴들을 **스케줄링하고 실행하는 관리자**
- 하나의 스레드에서 동작하며 다음을 반복한다.
  1. 실행 가능한 코루틴을 하나 꺼내 실행
  2. 코루틴이 `await` 를 만나면 일시 중단 → 대기 목록에 등록
  3. I/O 완료 등 이벤트가 발생하면 해당 코루틴을 다시 실행 가능 상태로
- 01장의 체스 비유: **주디트 = 이벤트 루프**, **각 테이블의 게임 = 코루틴**

```python
asyncio.run(main())
```

- `asyncio.run()` : 새 이벤트 루프를 만들고, `main()` 이 끝날 때까지 실행한 뒤, 루프를 닫는다.
- 프로그램의 **진입점(entry point)에서 한 번만** 호출하는 것이 원칙

-----------

# 태스크 (Task)

- **순차 실행**: `await` 를 연달아 쓰면 앞의 작업이 끝나야 다음 작업이 시작된다.
- **동시 실행**: `asyncio.create_task()` 로 코루틴을 태스크로 감싸면 **즉시 이벤트 루프에 예약**된다.

```python
async def work(name, delay):
    print(f'[{name}] 시작')
    await asyncio.sleep(delay)
    print(f'[{name}] 종료 ({delay}초)')
    return name

async def sequential():               # 약 3초
    await work('A', 1)
    await work('B', 2)

async def concurrent():               # 약 2초
    t1 = asyncio.create_task(work('A', 1))
    t2 = asyncio.create_task(work('B', 2))
    print(await t1, await t2)
```

> 실습: `codes/02_sequential_vs_task.py`

-----------

## 실행 결과 비교

<div class="cols">
<div>

### sequential
```
[A] 시작
[A] 종료 (1초)
[B] 시작
[B] 종료 (2초)
sequential: 3.02초
```

</div>
<div>

### concurrent
```
[A] 시작
[B] 시작
[A] 종료 (1초)
[B] 종료 (2초)
A B
concurrent: 2.02초
```

</div>
</div>

- 동시 실행 시 전체 시간 = **가장 오래 걸리는 작업의 시간**

-----------

# `asyncio.gather()`

- 여러 awaitable 을 **동시에 실행**하고 모든 결과를 기다린다.
- 결과는 완료 순서가 아니라 **전달한 순서대로** 리스트로 반환된다.

```python
import asyncio, random

async def makerandom(idx, threshold=6):
    print(f'makerandom({idx}) 시작')
    i = random.randint(0, 10)
    while i <= threshold:
        print(f'  makerandom({idx}) == {i} → 너무 작음, 재시도')
        await asyncio.sleep(idx + 1)
        i = random.randint(0, 10)
    print(f'---> makerandom({idx}) 완료: {i}')
    return i

async def main():
    return await asyncio.gather(*(makerandom(i, 10 - i - 1) for i in range(3)))

r1, r2, r3 = asyncio.run(main())
```

-----------

# `asyncio.TaskGroup` (Python 3.11+)

- `async with` 블록 안에서 만든 태스크가 **모두 끝나야 블록을 빠져나간다.**
- 태스크 하나가 실패하면 **나머지 태스크를 자동 취소**하고 예외를 `ExceptionGroup` 으로 전달한다.
- 최신 코드에서 권장되는 방식 (구조적 동시성, structured concurrency)

```python
async def main():
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(makerandom(i, 10 - i - 1)) for i in range(3)]
    # 여기 도달 시점에 모든 태스크 완료 보장
    return [t.result() for t in tasks]
```

> 실습: `codes/02_gather_taskgroup.py`

-----------

## `gather()` vs `TaskGroup` vs `create_task()`

| 구분 | `create_task()` | `gather()` | `TaskGroup` |
| --- | --- | --- | --- |
| 용도 | 태스크 하나 예약 | 여러 개를 묶어 결과 수집 | 여러 개를 블록 단위로 관리 |
| 결과 | `await task` | 순서대로 리스트 | `task.result()` |
| 예외 발생 시 | 직접 처리 | 첫 예외 전파 (나머지 계속 실행) | 나머지 취소 + `ExceptionGroup` |
| 버전 | 3.7+ | 3.4+ | 3.11+ |

<div class="callout tip">
<div class="callout-title">
  TIP
</div>
<code>create_task()</code> 로 만든 태스크는 변수에 참조를 보관해야 한다. 참조가 사라지면 실행 도중 가비지 컬렉션될 수 있다.
</div>

-----------

# 예외 처리와 타임아웃

```python
async def main():
    # 1) return_exceptions=True: 예외도 결과로 반환
    results = await asyncio.gather(ok(1), fail(), ok(3),
                                   return_exceptions=True)
    print(results)          # [1, ValueError('실패!'), 3]

    # 2) wait_for: 하나의 awaitable 에 제한 시간
    try:
        await asyncio.wait_for(slow(), timeout=1)
    except TimeoutError:
        print('wait_for: 1초 초과로 취소됨')

    # 3) asyncio.timeout (3.11+): 블록 전체에 제한 시간
    try:
        async with asyncio.timeout(1):
            await slow()
    except TimeoutError:
        print('timeout 블록: 1초 초과로 취소됨')
```

> 실습: `codes/02_exceptions_timeout.py`

-----------

# 정리

- `async def` 로 코루틴 함수를 정의하고, 호출하면 **코루틴 객체**가 만들어진다.
- `await` 는 제어권을 **이벤트 루프**에 돌려주는 지점이다.
- `asyncio.run()` 은 이벤트 루프를 만들어 최상위 코루틴을 실행한다.
- 동시에 실행하려면 **태스크**로 만들어야 한다.
  - `create_task()`, `gather()`, `TaskGroup`
- 타임아웃은 `wait_for()` 또는 `asyncio.timeout()` 으로 건다.

-----------

# 실습 과제

1. `codes/02_sequential_vs_task.py` 에서 `work('C', 3)` 을 추가하고 `sequential` / `concurrent` 실행 시간을 예측한 뒤 확인하시오.
2. `concurrent()` 를 `asyncio.gather()` 버전과 `TaskGroup` 버전으로 각각 다시 작성하시오.
3. `TaskGroup` 안에서 태스크 하나가 예외를 일으키도록 만들고, 나머지 태스크가 취소되는 것을 확인하시오. (`except* ValueError` 사용)
4. `asyncio.timeout(1.5)` 를 이용해 `work('B', 2)` 가 취소되는지 확인하시오.
