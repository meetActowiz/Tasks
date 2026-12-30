import time, asyncio
async def one():
    print("One started")
    await asyncio.sleep(2)
    print("One ended")

async def two():
    print("Two started")
    await asyncio.sleep(2)
    print("Two ended")

async def three():
    print("Three started")
    await asyncio.sleep(2)
    print("Three ended")

async def four():
    print("Four started")
    await asyncio.sleep(2)
    print("Four ended")

async def main():
    await asyncio.gather(one(),two(),three(),four())

asyncio.run(main())