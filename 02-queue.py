from asyncio import Queue, gather, run, sleep
import random

WAIT_SECOND = 1
consume_fast = False


async def producer(queue: Queue):
    while True:
        delay = random.randint(250, 1500) / 1000
        await sleep(delay)
        print(f"Writing {delay}")
        await queue.put(delay)


async def consumer(queue: Queue):
    global consume_fast
    while True:
        queue_size = queue.qsize()
        if queue_size > 5:
            consume_fast = True
        elif queue_size == 0:
            consume_fast = False
        if consume_fast:
            delay = random.randint(200, 600) / 1000
        else:
            delay = random.randint(1000, 2000) / 1000
        await sleep(delay)
        data = await queue.get()
        print(f"Reading {data} and the queue still has {queue.qsize()} elements")


async def main():
    queue = Queue()
    await gather(producer(queue), consumer(queue))


if __name__ == "__main__":
    run(main())
