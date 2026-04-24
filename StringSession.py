# generate_string_session.py
import asyncio
from pyrogram import Client

API_ID = 23598202   # عدد خودت
API_HASH = "27c57538146f68a1c52a2651b51ec43c"
PHONE = "+989010883258"  # شماره به همراه کد کشور

async def main():
    # بجای :memory: از یه اسم فایل استفاده کن
    async with Client("my_session", api_id=API_ID, api_hash=API_HASH, phone_number=PHONE) as app:
        string_session = await app.export_session_string()
        print("\n=== STRING SESSION ===\n", string_session, "\n======================")

asyncio.run(main())