import asyncio
import aiohttp
import time

URL = "https://jsonplaceholder.typicode.com/todos/1"

async def fetch(session):
    async with session.get(URL) as resp:
        return await resp.json()

async def main():
    start = time.time()
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session) for _ in range(10)]
        results = await asyncio.gather(*tasks)
    print(results)
    print("Asyncio waktu:", time.time() - start)

asyncio.run(main())
