
# Django Calculator

Приложение "Калькулятор" (Django) — реализовано через views, формы и шаблоны.

Краткое описание реализованного функционала:
- Операции: сложение, вычитание, умножение, деление, возведение в степень, квадратный корень.
- Поддержка дробных чисел через `DecimalField` (высокая точность).
- История вычислений: для авторизованных пользователей — сохраняется в БД (`History` модель); для анонимных — в сессии (последние 10).
- Шаблоны: `base.html`, `calculator.html`, `history.html`.
- API (DRF + JWT): CRUD для истории (`/calculator/api/history/`), получение токенов `/api/token/` и `/api/token/refresh/`.

Запуск (Windows PowerShell):

```powershell
# в корне проекта
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте в браузере:

- Главная (калькулятор): `http://127.0.0.1:8000/calculator/`
- История: `http://127.0.0.1:8000/calculator/history/`
- Админка: `http://127.0.0.1:8000/admin/` (superuser см. ниже)

Учётные записи для тестирования:
- Админ: `admin` / `admin1234`
- Тестовый пользователь: `testuser` / `testpass123`

API (JWT):
- Получение токена (POST JSON): `http://127.0.0.1:8000/api/token/` {"username": "testuser", "password": "testpass123"}
- Обновление токена (POST): `http://127.0.0.1:8000/api/token/refresh/` {"refresh": "<refresh_token>"}
- История через API (требуется Authorization header `Bearer <access>`):
	- GET/POST `http://127.0.0.1:8000/calculator/api/history/`
	- GET/PUT/PATCH/DELETE `http://127.0.0.1:8000/calculator/api/history/<id>/`

```powershell
Особенности реализации:
- Основные view-функции: `calculator_view`, `calculate`, `history_view`.
- Валидация: используются `DecimalField` — вход проверяется формой; при некорректном вводе отображаются ошибки.
- Обработка ошибок: деление на ноль, sqrt отрицательного числа и ошибки Decimal обрабатываются и показываются пользователю.
- История: для авторизованных пользователей записи сохраняются в БД и доступны через API и админку; для анонимных — временно в сессии.
- Админ может просматривать/редактировать/удалять любые записи (через админку и API).

