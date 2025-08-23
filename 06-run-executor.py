import asyncio
from concurrent.futures import ThreadPoolExecutor
import random
import time


def long_function(id:str):
    time.sleep(random.randint(1, 4)) 
    print(f"Long function with id {id} completed")

executor = ThreadPoolExecutor(max_workers=3)

async def main():
    loop = asyncio.get_event_loop()
    f1 = loop.run_in_executor(executor, long_function, "1")
    f2 = loop.run_in_executor(executor, long_function, "2")
    f3 = loop.run_in_executor(executor, long_function, "3")
    f4 = loop.run_in_executor(executor, long_function, "4")

    results = await asyncio.gather(f1, f2, f3, f4)
    print("Done")

if __name__ == "__main__":
    asyncio.run(main())
