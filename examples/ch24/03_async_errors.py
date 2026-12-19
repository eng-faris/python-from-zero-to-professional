import asyncio


async def works():
    await asyncio.sleep(0.01)
    return 1


async def fails():
    await asyncio.sleep(0.005)
    raise ValueError("bad input")


async def main():
    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(works())
            group.create_task(fails())
    except* ValueError as group_error:
        print("caught", [str(error) for error in group_error.exceptions])

    try:
        async with asyncio.timeout(0.01):
            await asyncio.sleep(1)
    except TimeoutError:
        print("timed out")

    total = await asyncio.to_thread(sum, range(1000))
    print(total)


asyncio.run(main())
