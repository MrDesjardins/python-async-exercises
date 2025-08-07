from asyncio import gather, run, sleep
import random

async def get_numbers():
    for i in range(0,100):
        delay = random.randint(50, 500)/1000
        await sleep(delay)
        yield i
        i+=1

async def main():
    async for number in get_numbers():
        print(f"Receiving: {number}")


if __name__ == "__main__":
    run(main())
