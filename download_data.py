import datetime
from telethon import TelegramClient
import os 
from dotenv import load_dotenv
from telethon.tl.functions.channels import GetFullChannelRequest
from telethon.tl.functions.messages import GetFullChatRequest
from telethon.tl.types import Chat, Channel

load_dotenv()

api_id = os.getenv("API_ID")
api_hash = os.getenv("API_HASH")
client = TelegramClient('anon', api_id, api_hash)

async def main():
    me = await client.get_me()
    eligible_chats = []
    one_year_ago = datetime.now(timezone.utc) - timedelta(days=365)
    async for dialog in client.iter_dialogs():
        # I want to only check the last year of data 
        if dialog.date < one_year_ago: 
            continue
        # I want to keep groups and DMs  
        if dialog.is_group or dialog.is_user:
            eligible_chats.append(dialog.id)

    print(eligible_chats)


with client:
    client.loop.run_until_complete(main())
