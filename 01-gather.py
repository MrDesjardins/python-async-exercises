import asyncio
import time

WAIT_SECOND = 1


async def long_task(id: int):
    print(f"Sub Task #1 for Task id {id}")
    await asyncio.sleep(WAIT_SECOND)
    print(f"Sub Task #2 for Task id {id}")
    await asyncio.sleep(WAIT_SECOND)


async def main():
    await asyncio.gather(long_task(1), long_task(2), long_task(3))


if __name__ == "__main__":

    start = time.perf_counter()
    asyncio.run(main())
    elapsed = time.perf_counter() - start
    print(f"{__file__} executed in {elapsed:0.2f} seconds.")
