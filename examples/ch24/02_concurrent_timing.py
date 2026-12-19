import asyncio
import time


async def wait_a_bit():
    await asyncio.sleep(0.1)


async def one_after_another():
    for _ in range(3):
        await wait_a_bit()


async def all_together():
    async with asyncio.TaskGroup() as group:
        for _ in range(3):
            group.create_task(wait_a_bit())


async def main():
    start = time.perf_counter()
    await one_after_another()
    sequential = time.perf_counter() - start

    start = time.perf_counter()
    await all_together()
    concurrent = time.perf_counter() - start

    print("sequential took more than 0.25 seconds:", sequential > 0.25)
    print("concurrent took less than 0.2 seconds:", concurrent < 0.2)


asyncio.run(main())
