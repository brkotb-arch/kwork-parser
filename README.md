# Kwork Parser + Telegram Bot

Автоматический парсер заказов с Kwork.ru и уведомления в Telegram.

**Стек:** Python, requests, BeautifulSoup, pyTelegramBotAPI, SQLite, Flask (health check).

**Возможности:**
- Парсинг новых заказов по ключевым словам и фильтрам
- Фильтрация по бюджету и времени
- Отправка уведомлений в Telegram с кнопкой «Откликнуться»
- Автоматическое обновление cookies
- Health-check сервер для стабильной работы на Render
- Встроенный пинг бота, чтобы не засыпал

**Как использовать:**
1. Клонируй репозиторий
2. Установи зависимости: `pip install -r requirements.txt`
3. Создай файл `.env` с переменными: `LOGIN`, `PASSWORD`, `TOKEN`, `USERID`
4. Запусти: `python main.py`

**Деплой на Render:**
- Репозиторий подключается как Web Service
- Flask-сервер отвечает на запросы и не даёт сервису заснуть

**Автор:** [brkotb](https://github.com/brkotb-arch)