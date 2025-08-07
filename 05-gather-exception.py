from asyncio import gather, run, sleep
import random

async def success_finction():
    delay = random.randint(500, 1000)/1000
    await sleep(delay)

async def failing_function():
    delay = random.randint(500, 1000)/1000
    await sleep(delay)
    raise RuntimeError(f"Failing in failing function with delay {delay:.3f} seconds")


async def main():
    
    results = await gather(failing_function(), failing_function(), success_finction(), return_exceptions=True)
    list_exception = [str(e) for e in results if isinstance(e, RuntimeError)]
    if list_exception:
        print("The error catched are: ")
        for err in list_exception:
            print(err)

if __name__ == "__main__":
    run(main())
