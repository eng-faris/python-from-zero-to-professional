import asyncio


async def fetch(name, delay):
    await asyncio.sleep(delay)
    return f"{name} done"


async def main():
    print(await fetch("a", 0.01))

    async with asyncio.TaskGroup() as group:
        first = group.create_task(fetch("b", 0.02))
        second = group.create_task(fetch("c", 0.01))
    print(first.result(), second.result())

    results = await asyncio.gather(fetch("d", 0.02), fetch("e", 0.01))
    print(results)


asyncio.run(main())
