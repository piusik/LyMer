from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup

def main_kb():
    kbb = [[KeyboardButton(text='Сладкое'),KeyboardButton(text='Колорийное')],
           [KeyboardButton(text='Напитки'),KeyboardButton(text='Полезная еда')]

    ]
    keyboard = ReplyKeyboardMarkup(keyboard=kbb, resize_keyboard=True, one_time_keyboard=True)
    return keyboard
#клавиатура сладкое
def sweet():
    kv = [[KeyboardButton(text='Пироженное'), KeyboardButton(text='Чизкейк'), KeyboardButton(text='Вафли')],
          [KeyboardButton(text='Торт'), KeyboardButton(text='Терамису'), KeyboardButton(text='Мороженное')]

    ]
    keyboard1 = ReplyKeyboardMarkup(keyboard=kv, resize_keyboard=True, one_time_keyboard=True)
    return keyboard1
#клавиатура колорийное
def color():
    kkd = [[KeyboardButton(text='Бургер'), KeyboardButton(text='Тако'), KeyboardButton(text='Стейк')],
          [KeyboardButton(text='Пицца'), KeyboardButton(text='Картошка фри'), KeyboardButton(text='Донер')]

    ]
    keyboard2 = ReplyKeyboardMarkup(keyboard=kkd, resize_keyboard=True, one_time_keyboard=True)
    return keyboard2
#клавиатура напитки
def drinks():
    xxo = [[KeyboardButton(text='Кола'),KeyboardButton(text='Чай'),KeyboardButton(text='Баблти')],
           [KeyboardButton(text='Вода'),KeyboardButton(text='Энергетик'), KeyboardButton(text='Коктель')]

    ]
    keyboard3 = ReplyKeyboardMarkup(keyboard=xxo, resize_keyboard=True, one_time_keyboard=True)
    return keyboard3
#клавиатура полезная еда
def healthy_food():
    vvd = [[KeyboardButton(text='Овощной суп'), KeyboardButton(text='Рыба'), KeyboardButton(text='Морепродукты')],
           [KeyboardButton(text='Овощи на гриле'),KeyboardButton(text='Фрукты'), KeyboardButton(text='Суп из морепродуктов')]

    ]
    keyboard4 = ReplyKeyboardMarkup(keyboard=vvd, resize_keyboard=True, one_time_keyboard=True)
    return keyboard4
def pp():
    xll = [[InlineKeyboardButton(text= 'Перейти к оплате', url='https://habr.com/ru/articles/820877/')]]
    return InlineKeyboardMarkup(inline_keyboard=xll)