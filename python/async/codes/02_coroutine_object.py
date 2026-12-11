import asyncio

async def greet(name):
    await asyncio.sleep(0.5)
    return f'Hello, {name}'

# 1) 코루틴 함수를 호출하면 실행되지 않고 '코루틴 객체'만 생성된다.
coro = greet('python')
print(type(coro))          # <class 'coroutine'>
coro.close()               # 사용하지 않은 코루틴 정리 (경고 방지)

# 2) 코루틴은 await 하거나 이벤트 루프(asyncio.run)로 실행해야 한다.
async def main():
    msg = await greet('asyncio')   # 결과가 나올 때까지 main은 일시 중단
    print(msg)

asyncio.run(main())
