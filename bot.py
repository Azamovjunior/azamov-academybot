import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN, ADMIN_ID, CHANNEL_LINK
from db import add_user, approve_user, set_chat, get_chat
from ai import ask_ai

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

class Form(StatesGroup):
    name = State()
    age = State()
    phone = State()

@dp.message(F.text == "/start")
async def start(msg: Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📝 Ro'yxatdan o'tish")],
            [KeyboardButton(text="🤖 AI bilan suhbat")]
        ],
        resize_keyboard=True
    )
    await msg.answer("Azamov Academy ga xush kelibsiz 🚀", reply_markup=kb)

@dp.message(F.text == "📝 Ro'yxatdan o'tish")
async def reg(msg: Message, state: FSMContext):
    await msg.answer("Ismingiz:")
    await state.set_state(Form.name)

@dp.message(Form.name)
async def name(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("Yoshingiz:")
    await state.set_state(Form.age)

@dp.message(Form.age)
async def age(msg: Message, state: FSMContext):
    await state.update_data(age=msg.text)
    await msg.answer("Telefon:")
    await state.set_state(Form.phone)

@dp.message(Form.phone)
async def phone(msg: Message, state: FSMContext):
    data = await state.get_data()

    add_user(msg.from_user.id, data['name'], data['age'], msg.text)

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Qabul", callback_data=f"ok_{msg.from_user.id}"),
            InlineKeyboardButton(text="❌ Rad", callback_data=f"no_{msg.from_user.id}")
        ],
        [
            InlineKeyboardButton(text="💬 Suhbat", callback_data=f"chat_{msg.from_user.id}")
        ]
    ])

    await bot.send_message(
        ADMIN_ID,
        f"{data['name']} | {data['age']} | {msg.text} | ID:{msg.from_user.id}",
        reply_markup=kb
    )

    await msg.answer("So'rovingiz yuborildi ⏳")
    await state.clear()

@dp.callback_query(F.data.startswith("ok_"))
async def approve(call: CallbackQuery):
    user_id = int(call.data.split("_")[1])
    approve_user(user_id)

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📢 Kanalga qo'shilish", url=CHANNEL_LINK)]
    ])

    await bot.send_message(user_id, "Qabul qilindingiz 🎉", reply_markup=kb)

@dp.callback_query(F.data.startswith("chat_"))
async def chat_start(call: CallbackQuery):
    user_id = int(call.data.split("_")[1])
    set_chat(ADMIN_ID, user_id)

    await bot.send_message(ADMIN_ID, "Suhbat boshlandi ✍️")
    await bot.send_message(user_id, "Admin siz bilan bog‘landi 💬")

@dp.message()
async def all_msg(msg: Message):
    chat = get_chat()

    if chat:
        admin_id, user_id = chat

        if msg.from_user.id == admin_id:
            await bot.send_message(user_id, f"👨‍💻 Admin:\n{msg.text}")
            return

        if msg.from_user.id == user_id:
            await bot.send_message(admin_id, f"👤 User:\n{msg.text}")
            return

    reply = ask_ai(msg.text)
    await msg.answer(reply)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
