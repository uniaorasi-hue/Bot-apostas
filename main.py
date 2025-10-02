import os
from aiogram import Bot, Dispatcher, executor, types

# pega o token da variável de ambiente (Render)
API_TOKEN = os.getenv("API_TOKEN")

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# quando receber uma imagem
@dp.message_handler(content_types=['photo'])
async def handle_docs_photo(message: types.Message):
    await message.reply("Recebi seu print ✅\n\n(Futuramente aqui vai a lógica de calcular lucro).")

# comando /start
@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    await message.reply("Salve! 👊 Manda os prints das apostas que eu calculo o resultado depois.")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)