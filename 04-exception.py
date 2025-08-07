from asyncio import gather, run, sleep
import random

async def failing_function():
    delay = random.randint(500, 1000)/1000
    await sleep(delay)
    raise RuntimeError("Failing in failing function")


async def main():
    try:
        await failing_function()
    except RuntimeError as e:
        print(f"The error catched is: " + str(e))

if __name__ == "__main__":
    run(main())
