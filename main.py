import asyncio
from nekopoi import NekoPoi

async def main():
    client = NekoPoi()
    result = await client.get_recent()
    print(result)

asyncio.run(main())
