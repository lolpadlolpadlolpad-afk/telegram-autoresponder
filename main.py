import asyncio
from telethon import TelegramClient, events

# Ваши данные от my.telegram.org
API_ID = 23902361  # Ваши цифры уже тут
API_HASH = '1f13b632943bdf483bdf7b03bd5142be'  # Ваш хэш уже тут

client = TelegramClient('session_cloud', API_ID, API_HASH)
DELAY_TIME = 1800  # 30 минут ожидания

@client.on(events.NewMessage(incoming=True))
async def handler(event):
    if not event.is_private:
        return
    chat_id = event.chat_id
    await asyncio.sleep(DELAY_TIME)
    
    async for msg in client.iter_messages(chat_id, limit=5):
        if msg.out:
            return
        break 

    text = event.text.lower().strip()
    if text == "привет":
        await event.reply("Привет")
    elif text == "как дела":
        await event.reply("Норм, а у тебя как?")
    elif text in ["что делаешь", "что делаешь?"]:
        await event.reply("Гуляю, а ты что делаешь?")

print("Скрипт готов к авторизации...")
client.start()
client.run_until_disconnected()
