import asyncio
import logging
from aiogram import Bot, Dispatcher, executor, types
from aiogram.dispatcher.filters import Command

# သင့် Bot Token
TOKEN = '8727351308:AAGB4yqtG2FzbNfgcX_VRua2Ej_p9nUnbyo'

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# spam.txt ဖိုင်ကို ဖတ်ခြင်း
try:
    with open('spam.txt', 'r', encoding='utf-8') as f:
        MY_SCRIPT = [line.strip() for line in f.readlines()]
except FileNotFoundError:
    MY_SCRIPT = ["spamming..."]

@dp.message_handler(Command("attack"))
async def attack_handler(message: types.Message):
    # reply လုပ်ထားတဲ့ message ကို စစ်ဆေးခြင်း
    if not message.reply_to_message:
        error_msg = await message.answer("❌ ကျေးဇူးပြု၍ user တစ်ဦးကို reply လုပ်၍ command ပေးပါ။")
        await asyncio.sleep(2)
        await bot.delete_message(message.chat.id, error_msg.message_id)
        return

    target = message.reply_to_message.from_user
    await message.answer("🚀 Spam စတင်ပါပြီ။")
    
    # Spam စတင်ခြင်း
    while True:
        for spam_text in MY_SCRIPT:
            try:
                await bot.send_message(
                    message.chat.id, 
                    f"[{target.first_name}](tg://user?id={target.id}) {spam_text}", 
                    parse_mode='Markdown'
                )
                await asyncio.sleep(2)
            except Exception as e:
                print(f"Error: {e}")
                return # loop ထွက်သွားအောင် ပြင်ထားပါသည်
        await asyncio.sleep(2)

if __name__ == "__main__":
    print("🤖 Bot is running...")
    executor.start_polling(dp, skip_updates=True)

