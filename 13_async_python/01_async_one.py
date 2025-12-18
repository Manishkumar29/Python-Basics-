import asyncio
from time import sleep

async def brew_chai():
    print("bewing CHai...")
    await asyncio.sleep(3)
    print("Chai is ready...")


asyncio.run(brew_chai())