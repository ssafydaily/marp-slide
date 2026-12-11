import asyncio
from contextlib import asynccontextmanager

# 1) 클래스로 구현: __aenter__ / __aexit__
class AsyncConnection:
    def __init__(self, name):
        self.name = name

    async def __aenter__(self):
        await asyncio.sleep(0.2)
        print(f'[{self.name}] 연결')
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await asyncio.sleep(0.2)
        print(f'[{self.name}] 연결 종료')

    async def query(self, sql):
        await asyncio.sleep(0.1)
        return f'{sql} 결과'

# 2) 데코레이터로 구현: @asynccontextmanager
@asynccontextmanager
async def open_session(name):
    print(f'<{name}> 세션 시작')
    try:
        yield name.upper()
    finally:
        print(f'<{name}> 세션 정리')

async def main():
    async with AsyncConnection('db') as conn:
        print(await conn.query('SELECT 1'))
    async with open_session('web') as s:
        print('세션 값:', s)

asyncio.run(main())
