import asyncio
import time

async def task_a():
    print("Task A started")
    await asyncio.sleep(3)
    print("Task A finished")

async def task_b():
    print("Task B started")
    await asyncio.sleep(2)
    print("Task B finished")

async def main():
    start = time.perf_counter()

    await asyncio.gather(task_a(), task_b())

    print(f"Total time: {time.perf_counter() - start:.2f} seconds")

asyncio.run(main())
