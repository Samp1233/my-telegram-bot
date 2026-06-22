
from telegram import Bot
import asyncio
import random

TOKEN = "8739404070:AAEG1RnjV5wGr3uwh2MvB2dJaEmnUVJiaTA"

bot = Bot(token=TOKEN)

async def main():
    while True:
        signal = random.choice(["BIG", "SMALL"])

        await bot.send_message(
            chat_id=-1002675605646,
            text=signal
        )

        await asyncio.sleep(60)

asyncio.run(main())
