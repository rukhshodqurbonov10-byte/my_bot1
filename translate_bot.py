import asyncio
from googletrans import Translator
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

TOKEN = "8634806542:AAHYYjpY-im5MvjdelUPRrbDSUmYSiqJOG4"


bot = Bot(token=TOKEN)
dp = Dispatcher()

translator = Translator()


keyboard_01 = ReplyKeyboardMarkup(
    keyboard = [
        [
            KeyboardButton(text="🇷🇺 Русский")
        ],
        [
            KeyboardButton(text="🇬🇧 Английский"), KeyboardButton(text="🇹🇯 Таджикский")
        ],
        [
            KeyboardButton(text="🇩🇪 Немецкий"), KeyboardButton(text="🇫🇷 Французский")
        ],
        [
            KeyboardButton(text="🇸🇦 Арабский"), KeyboardButton(text="🇨🇳 Китайский")
        ],
        [
            KeyboardButton(text="🇹🇷 Турецкий"), KeyboardButton(text="🇺🇿 Узбекский")
        ],
        [
            KeyboardButton(text="🇪🇸 Испанский"), KeyboardButton(text="🇮🇷 Персидский")
        ]
    ],
    resize_keyboard=True
)

class TransForm(StatesGroup):
    text = State()

@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Вы можете выбрать, на какой язык будет переведен ваш текст, используя кнопки ниже.", reply_markup=keyboard_01)

@dp.message(F.text == "🇷🇺 Русский")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="ru")
    await message.answer("Введите текст.")
    await state.set_state(TransForm.text)

@dp.message(F.text == "🇬🇧 Английский")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="en")
    await message.answer("Enter the text.")
    await state.set_state(TransForm.text)

@dp.message(F.text == "🇩🇪 Немецкий")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="de")
    await message.answer("Введите текст.")
    await state.set_state(TransForm.text)

@dp.message(F.text == "🇸🇦 Арабский")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="ar")
    await message.answer("Введите текст.")
    await state.set_state(TransForm.text)

@dp.message(F.text == "🇹🇷 Турецкий")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="tr")
    await message.answer("Введите текст.")
    await state.set_state(TransForm.text)

@dp.message(F.text == "🇪🇸 Испанский")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="es")
    await message.answer("Введите текст.")
    await state.set_state(TransForm.text)

@dp.message(F.text == "🇹🇯 Таджикский")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="tg")
    await message.answer("Введите текст.")
    await state.set_state(TransForm.text)

@dp.message(F.text == "🇫🇷 Французский")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="fr")
    await message.answer("Введите текст.")
    await state.set_state(TransForm.text)

@dp.message(F.text == "🇨🇳 Китайский")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="zh-cn")
    await message.answer("Введите текст.")
    await state.set_state(TransForm.text)

@dp.message(F.text == "🇺🇿 Узбекский")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="uz")
    await message.answer("Введите текст.")
    await state.set_state(TransForm.text)

@dp.message(F.text == "🇮🇷 Персидский")
async def russ(message: Message, state: FSMContext):
    await state.update_data(lang="fa")
    await message.answer("Матнатонро ворид кунед.")
    await state.set_state(TransForm.text)


@dp.message(TransForm.text)
async def translate(message: Message, state: FSMContext):
    data = await state.get_data()
    result = translator.translate(message.text, dest=data["lang"])
    await message.answer(f"✅ Перевод:\n\n{result.text}")
    await state.clear()



async def main():
    await dp.start_polling(bot)

asyncio.run(main())