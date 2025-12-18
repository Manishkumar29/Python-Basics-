import asyncio
from concurrent.futures import ProcessPoolExecutor
from unittest import result

def ecncrypt(data):
    return f" lock {data[::-1]}"



async def main():
    loop = asyncio._get_running_loop()
    with ProcessPoolExecutor() as pool:
        result = await loop.run_in_executor(pool,ecncrypt,"credit_card_1234")
        print(f"{result}")



if __name__ == "__main__":
    asyncio.run(main())
