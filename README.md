# 🎬 Kinopoisk-UI-API-tests

Дипломный проект по автоматизации тестирования (курс «Инженер по тестированию», Skypro).
Автотесты на Python для сайта [Кинопоиск](https://www.kinopoisk.ru/) (UI) и неофициального API ПоискКино (бывший kinopoisk.dev).

## 🧰 Стек
Python 3.13 · pytest · Selenium WebDriver · requests · Allure · python-dotenv

## 📁 Структура
```
tests/
├── config.py      # настройки: адреса, ключ API из .env
├── conftest.py    # фикстуры: браузер, заголовок с API-ключом
├── test_api.py    # API-тесты
└── test_ui.py     # UI-тесты
.env.example       # шаблон файла .env
pytest.ini         # маркеры ui / api
requirements.txt   # зависимости
```

## 📦 Подготовка окружения
1. Установить зависимости:
```bash
pip install -r requirements.txt
```

2. Создать в корне проекта файл `.env` по образцу `.env.example`:
```env
BASE_URL=https://api.poiskkino.dev/v1.4
API_TOKEN=<ваш API-ключ>
```
API-ключ выдаёт Telegram-бот @poiskkinodev_bot. Без ключа API-тесты пропускаются (skip).

3. Установить Google Chrome. Драйвер скачивать не нужно: Selenium сам подбирает chromedriver под версию браузера.

4. Установить Allure CLI (Windows):
```powershell
choco install allure
allure --version
```

## 🚀 Запуск тестов
```bash
# Все тесты
pytest -v

# Только UI
pytest -m ui -v

# Только API
pytest -m api -v
```

## 📊 Allure-отчёт
```bash
pytest --alluredir=allure-results --clean-alluredir
allure serve allure-results
```

## ✅ Покрытие тестами (10 проверок)

### UI (5)
- Заголовок главной страницы
- Строка поиска отображается
- Поиск «Оно»: в результатах есть фильм
- Страница популярных фильмов
- Кнопка «Войти» отображается

### API (5)
- Поиск по названию: «Оно», «Интерстеллар» (параметризованный тест)
- Параметр `limit=1` возвращает один фильм
- Пустой `query` помечен `xfail`: известный баг, API возвращает фильмы вместо пустого списка
- Неверный API-ключ: `401 Unauthorized`

## ⚠️ Известные особенности
- При частых запусках Кинопоиск может показать капчу «Вы не робот?». Тесты ждут до 2 минут, пока капчу пройдут вручную в открывшемся браузере.
- Капча — защита сайта, а не ошибка тестов.

## 📊 Результаты (03.12.2026): 9 passed, 1 xfailed
<img width="1551" height="547" alt="image" src="https://github.com/user-attachments/assets/10a8e74f-1a8d-45b0-91dc-6dadc4102172" />
<img width="1916" height="914" alt="image" src="https://github.com/user-attachments/assets/329bcc2a-b185-4440-b019-bcd2a18e2137" />
