import telebot
from telebot import types
import requests
import json

token = 'ТОКЕН'
bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(message.chat.id,"Хочешь узнать погоду города? Тогда напиши свой город")

@bot.message_handler(content_types='text')
def city_message(message):
    CITY = message.text
    API = 'АПИ'
    res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API}&units=metric&lang=ru')

    data = res.json()
    temp = data['main']['temp']
    bot.send_message(message.chat.id,f"Погода в {CITY} {temp} градусов")
    
bot.infinity_polling()