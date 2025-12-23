import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext

# Включаем логирование для отладки
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    level=logging.INFO)
logger = logging.getLogger(__name__)

# Функция старта бота
async def start(update: Update, context: CallbackContext):
    await update.message.reply_text('Привет! Отправь мне два числа через пробел (например, 200 70), и я их сохраню.')

# Функция обработки ошибок
def error(update: Update, context: CallbackContext):
    logger.warning('Ошибка: "%s" при обработке сообщения "%s"', context.error, update.message.text)

# Функция для сохранения двух чисел в переменные
async def get_numbers(update: Update, context: CallbackContext):
    try:
        # Получаем текст сообщения
        user_input = update.message.text

        # Разделяем строку по пробелу
        numbers = user_input.split()

        # Проверяем, что в сообщении два числа
        if len(numbers) == 2:
            # Преобразуем их в целые числа
            num1 = int(numbers[0])
            num2 = int(numbers[1])
            res=num1+num2

            # Вычисляем результат
            if(num2 == 130):
                percent = int(num1) / 100 * 3.9
            
            if(num2 == 120):
                percent = int(num1) / 100 * 3.5
            
            if(num2 == 100):
                percent = int(num1) / 100 * 3.15
            
            if(num2 == 85):
                percent = int(num1) / 100 * 2.25
                
            if(num2 == 70):
                percent = int(num) / 100 * 1.5
                
            tax = percent / 100 * 7.5
            result = percent - tax
            result= str(result).replace(".", "_")

            # Ответим пользователю
            await update.message.reply_text(result[0:6])

        else:
            await update.message.reply_text("Ошибка! Пожалуйста, отправьте два числа, разделенные пробелом. например 500 100 \n\n500 это сумма а 100сколько вы закрыли")

    except ValueError:
        # Если не удается преобразовать текст в числа
        await update.message.reply_text("Ошибка! Пожалуйста, отправьте только числа.")

# Основная функция
def main():
    # Вставьте свой API-ключ Telegram-бота
    API_KEY = '8022861782:AAH9HWdjDdXySkJTGspE1y_8FCWqUJ_3QzY'

    # Создаём объект application
    application = Application.builder().token(API_KEY).build()

    # Хендлеры команд
    application.add_handler(CommandHandler("start", start))

    # Хендлер для получения двух чисел от пользователя
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_numbers))

    # Хендлер ошибок
    application.add_error_handler(error)

    # Запуск бота
    application.run_polling()

if __name__ == '__main__':
    main()


    