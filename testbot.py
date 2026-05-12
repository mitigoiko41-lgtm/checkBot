import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message

TOKEN = "8687792779:AAEsKej1cHon-HBuIgi8VI4VP03KEaxz0e4"

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message()
async def ai(message: Message):

    text = message.text.lower()

    if text == "dinozavr":
        await message.answer(
            "Dinozavrlar million yillar oldin yashagan ulkan sudralib yuruvchilardir 🦖"
        )
    elif text == "salom":
        await message.answer(
            "Salom men Testbotman menga savol bering men u haqida oz muncha ma'lumot beraman😊"
        )

    elif text == "python":
        await message.answer(
            "Python — mashhur dasturlash tili 🐍. Uni Guido Van Rossum ismli kishi yaratgan.Shuningdek python tili eng oson va eng kerakli til hisoblanadi"
        )
    elif text == "everest":
        await message.answer(
            "Everest bu dunyodagi eng baland cho'qqi hisoblanadi uning balandligi 8,848m bo'lib uni Himolay cho'qqisi deb ham ataladi. Buning sababi Everest cho'qqisiga chiqqan eng 1-odamning ismiga quyilgan"
        )
    else:
        await message.answer(
            "Bu haqida hali bilmayman 🙂"
         )


async def main():
    await dp.start_polling(bot)


asyncio.run(main())