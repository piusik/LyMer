from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from keyboards import main_kb, sweet, color, drinks, healthy_food, pp

router = Router()

#основные команды
@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Здравствуйте! \n этот бот преднозначен для заказа еды в магазине LyMer \n Список команд:\n /start Перезапуск бота \n /info Информация о боте \n /chapter Выбрать раздел еды \n /support тех поддержка')

@router.message(Command('info'))
async def cmd_info(message: Message):
    await message.answer('Бот создан для удобного заказа еды из магазина "LyMer" \n Если у вас возникли вопросы задайте их с помощью команды /support \n С уваением LyMer')

@router.message(Command('chapter'))
async def cmd_chapter(message: Message):
    await message.answer('Вот доступные котегории: ',reply_markup=main_kb())

@router.message(Command('support'))
async def cmd_support(message: Message):
    await message.answer('Задайте вопрос нашему админу: @условныйЮЗ')

#клавиатура main_kb
@router.message(F.text == "Сладкое")
async def cmd_support(message: Message):
    await message.answer('Пожалуйста выберите еду: ',reply_markup=sweet())

@router.message(F.text == "Напитки")
async def cmd_support(message: Message):
    await message.answer('Пожалуйста выберите напиток: ',reply_markup=drinks())

@router.message(F.text == "Колорийное")
async def cmd_support(message: Message):
    await message.answer('Пожалуйста выберите еду: ',reply_markup=color())

@router.message(F.text == "Полезная еда")
async def cmd_support(message: Message):
    await message.answer('Пожалуйста выберите еду: ',reply_markup=healthy_food())

#Сладкое
@router.message(F.text == "Пироженное")
async def a(message: Message):
    await message.answer('Вы выбрали Пироженное! ', reply_markup=pp())

@router.message(F.text == "Чизкейк")
async def a(message: Message):
    await message.answer('Вы выбрали Чизкейк! ', reply_markup=pp())

@router.message(F.text == "Торт")
async def a(message: Message):
    await message.answer('Вы выбрали Торт! ', reply_markup=pp())

@router.message(F.text == "Терамису")
async def a(message: Message):
    await message.answer('Вы выбрали Терамису! ', reply_markup=pp())

@router.message(F.text == "Мороженное")
async def a(message: Message):
    await message.answer('Вы выбрали Мороженное! ', reply_markup=pp())

@router.message(F.text == "Вафли")
async def a(message: Message):
    await message.answer('Вы выбрали Вафли! ', reply_markup=pp())

#Напитки
@router.message(F.text == "Кола")
async def a(message: Message):
    await message.answer('Вы выбрали Колу! ', reply_markup=pp())

@router.message(F.text == "Чай")
async def a(message: Message):
    await message.answer('Вы выбрали Чай! ', reply_markup=pp())

@router.message(F.text == "Баблти")
async def a(message: Message):
    await message.answer('Вы выбрали Баблти! ', reply_markup=pp())

@router.message(F.text == "Вода")
async def a(message: Message):
    await message.answer('Воду! ', reply_markup=pp())

@router.message(F.text == "Энергетик")
async def a(message: Message):
    await message.answer('Вы выбрали Энергетик! ', reply_markup=pp())

@router.message(F.text == "Коктель")
async def a(message: Message):
    await message.answer('Вы выбрали Коктель! ', reply_markup=pp())

#Колорийное
@router.message(F.text == "Бургер")
async def a(message: Message):
    await message.answer('Вы выбрали Бургер! ', reply_markup=pp())

@router.message(F.text == "Тако")
async def a(message: Message):
    await message.answer('Вы выбрали Тако! ', reply_markup=pp())

@router.message(F.text == "Стейк")
async def a(message: Message):
    await message.answer('Вы выбрали Стейк! ', reply_markup=pp())

@router.message(F.text == "Пицца")
async def a(message: Message):
    await message.answer('Вы выбрали Пиццу! ', reply_markup=pp())

@router.message(F.text == "Картошка фри")
async def a(message: Message):
    await message.answer('Вы выбрали Кортошку фри! ', reply_markup=pp())

@router.message(F.text == "Донер")
async def a(message: Message):
    await message.answer('Вы выбрали Донер! ', reply_markup=pp())

#Полезная еда
@router.message(F.text == "Овощной суп")
async def a(message: Message):
    await message.answer('Вы выбрали Овощной суп! ', reply_markup=pp())

@router.message(F.text == "Рыба")
async def a(message: Message):
    await message.answer('Вы выбрали Рыбу! ', reply_markup=pp())

@router.message(F.text == "Морепродукты")
async def a(message: Message):
    await message.answer('Вы выбрали Морепродукты! ', reply_markup=pp())

@router.message(F.text == "Овощи на гриле")
async def a(message: Message):
    await message.answer('Вы выбрали Овощи на гриле! ', reply_markup=pp())

@router.message(F.text == "Фрукты")
async def a(message: Message):
    await message.answer('Вы выбрали Фрукты! ', reply_markup=pp())

@router.message(F.text == "Суп из морепродуктов")
async def a(message: Message):
    await message.answer('Вы выбрали Суп из морепродуктов! ', reply_markup=pp())
