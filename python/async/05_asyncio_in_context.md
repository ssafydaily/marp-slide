---
marp: true
theme: dark-plus-code
paginate: true
style: |
  
---

# 실전에서의 asyncio

### [출처> realpython - Python's asyncio: A Hands-On Walkthrough](https://realpython.com/async-io-python/)

- 언제 asyncio 를 사용해야 하는가?
- asyncio vs threading vs multiprocessing
- 블로킹 코드의 함정과 `asyncio.to_thread()`
- 비동기 라이브러리 생태계 / 실습: 비동기 웹 요청

-------------

# I/O 바운드 vs CPU 바운드

| 구분 | I/O 바운드 (I/O-bound) | CPU 바운드 (CPU-bound) |
| --- | --- | --- |
| 병목 | 네트워크, 디스크, DB 응답 **대기** | CPU **연산** |
| 예시 | 웹 크롤링, API 호출, DB 쿼리, 채팅 서버 | 이미지 처리, 암호화, 수치 계산, 모델 학습 |
| 적합한 방식 | **asyncio**, threading | **multiprocessing** |

- asyncio 는 **기다리는 시간**을 다른 작업으로 채우는 기술이다.
- 기다리는 시간이 없는 CPU 연산에는 효과가 없다.

-------------

# asyncio vs threading vs multiprocessing

| 구분 | asyncio | threading | multiprocessing |
| --- | --- | --- | --- |
| 실행 단위 | 코루틴 (1 스레드) | OS 스레드 | OS 프로세스 |
| 전환 방식 | **협력적** (`await` 지점) | **선점형** (OS 가 결정) | 선점형 |
| 병렬 실행 | X | X (GIL) | O (멀티 코어) |
| 생성 비용 | 매우 작음 (수만 개 가능) | 중간 | 큼 |
| 경쟁 조건 | 적음 (`await` 에서만 전환) | 많음 (락 필요) | 메모리 분리 |
| 적합한 작업 | 대규모 I/O | I/O, 블로킹 라이브러리 | CPU 연산 |

-------------

## 비교 실습

```python
def io_task(i):      time.sleep(1)                        # I/O 대기 흉내
def cpu_task(i):     sum(x * x for x in range(3_000_000))  # CPU 연산
async def aio_task(i): await asyncio.sleep(1)
```

<div class="cols">
<div>

```
--- I/O 바운드 (6개) ---
순차              : 6.00초
threading         : 1.00초
asyncio           : 1.01초
```

</div>
<div>

```
--- CPU 바운드 (6개) ---
순차              : 0.54초
threading (GIL)   : 0.56초
multiprocessing   : 0.20초
```

</div>
</div>

- I/O 바운드 : threading 과 asyncio 모두 효과적
- CPU 바운드 : GIL 때문에 threading 은 효과 없음 → **multiprocessing**

> 실습: `codes/05_compare.py` (결과는 PC 성능에 따라 다름)

-------------

# 블로킹 코드의 함정

- 코루틴 안에서 **블로킹 함수**를 호출하면 `await` 지점이 없으므로 **이벤트 루프 전체가 멈춘다.**
- `async def` 로 감싼다고 비동기가 되는 것이 아니다!

```python
async def bad(i):
    time.sleep(1)               # X 블로킹 → 3개 실행에 3초
    return i

async def good(i):
    await asyncio.sleep(1)      # O 논블로킹 → 3개 실행에 1초
    return i
```

| 블로킹 (사용 금지) | 비동기 대안 |
| --- | --- |
| `time.sleep()` | `asyncio.sleep()` |
| `requests.get()` | `httpx.AsyncClient`, `aiohttp` |
| `open().read()` | `aiofiles` |
| `psycopg2`, `pymysql` | `asyncpg`, `aiomysql`, SQLAlchemy async |

-------------

# `asyncio.to_thread()` (Python 3.9+)

- 비동기 버전이 없는 **블로킹 라이브러리**를 꼭 사용해야 할 때
- 블로킹 함수를 **별도의 스레드**에서 실행하고, 결과를 `await` 로 받는다.

```python
def legacy_io(i):
    time.sleep(1)                    # 바꿀 수 없는 동기 라이브러리
    return i

async def wrapped(i):
    return await asyncio.to_thread(legacy_io, i)
```

```
bad     : 3.00초
good    : 1.00초
wrapped : 1.00초
```

- CPU 연산은 `loop.run_in_executor(ProcessPoolExecutor(), fn, ...)` 로 프로세스 풀에 넘긴다.

> 실습: `codes/05_blocking.py`

-------------

# 비동기 라이브러리 생태계

| 분야 | 라이브러리 |
| --- | --- |
| HTTP 클라이언트 | `httpx`, `aiohttp` |
| 웹 프레임워크 | `FastAPI`, `Starlette`, `aiohttp.web`, `Sanic` |
| ASGI 서버 | `uvicorn`, `hypercorn` |
| DB | `asyncpg`(PostgreSQL), `aiomysql`, `motor`(MongoDB), `redis.asyncio` |
| ORM | SQLAlchemy 2.x (async), `Tortoise ORM` |
| 파일 | `aiofiles` |
| LLM SDK | `openai.AsyncOpenAI`, `anthropic.AsyncAnthropic` |

-------------

# 실습: 비동기 웹 요청

```python
# pip install httpx
import asyncio, httpx

URLS = ['https://www.python.org', 'https://pypi.org', 'https://github.com', ...]

def sync_fetch_all():
    with httpx.Client(timeout=10) as client:
        return [client.get(url).status_code for url in URLS]

async def fetch(client, url):
    r = await client.get(url)
    print(f'{r.status_code} {url} ({len(r.content):,} bytes)')
    return r.status_code

async def async_fetch_all():
    async with httpx.AsyncClient(timeout=10) as client:   # 커넥션 풀 공유
        return await asyncio.gather(*(fetch(client, u) for u in URLS))
```

> 실습: `codes/05_crawler.py` - 동기/비동기 실행 시간을 비교해 보자.

-------------

# asyncio 사용 체크리스트

- [ ] 작업이 **I/O 바운드** 인가? (CPU 바운드라면 multiprocessing)
- [ ] 사용하는 라이브러리가 **비동기를 지원**하는가?
- [ ] 코루틴 안에 `time.sleep()`, `requests` 같은 **블로킹 호출**이 없는가?
- [ ] 동시에 실행할 작업을 **태스크**(`gather`, `TaskGroup`)로 만들었는가?
- [ ] 외부 서버 보호를 위해 **동시 실행 수를 제한**(`Semaphore`)했는가?
- [ ] 응답이 없는 작업에 **타임아웃**을 걸었는가?
- [ ] `asyncio.run()` 은 진입점에서 **한 번만** 호출하는가?

-------------

# 실습 과제

1. `05_crawler.py` 에 `asyncio.Semaphore(2)` 를 적용해 동시 요청 수를 제한하시오.
2. `05_crawler.py` 에 존재하지 않는 URL 을 추가하고, `return_exceptions=True` 로 실패한 요청만 따로 출력하시오.
3. `05_blocking.py` 의 `bad()` 를 `to_thread()` 없이 고칠 수 있는 방법과, 고칠 수 없는 경우를 각각 설명하시오.
4. 03장의 생산자-소비자 패턴과 `httpx` 를 결합해, URL 큐를 3개의 소비자가 다운로드하는 크롤러를 작성하시오.
