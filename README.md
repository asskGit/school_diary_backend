# School Diary Backend

Готовый backend-проект по ТЗ для школьной системы электронного дневника.

## Что реализовано
- Django + DRF + PostgreSQL
- JWT авторизация через SimpleJWT
- Custom User Model с ролями: student / parent / teacher / admin
- `/api/auth/register/` только для `admin`
- `/api/auth/login/`
- `/api/auth/refresh/`
- `/api/auth/me/`
- `/api/grades/`
- `/api/grades/{id}/`
- `/api/homework/`
- `/api/schedule/`
- `/api/notifications/`
- `/api/notifications/{id}/read/`
- RBAC по ролям
- Логирование ошибок
- CORS для Next.js
- Тесты

## Важный момент по удалению пользователей
По ТЗ отдельный API endpoint для удаления пользователя не указан.
Поэтому удаление пользователя оставлено через Django Admin (`/admin/`), где `admin` может удалять users.
Это соответствует требованию: только админ может убирать пользователя, без изменения списка API-эндпоинтов.

## Запуск
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

pip install -r requirements.txt
cp .env.example .env
```

Потом укажи свои данные PostgreSQL в `.env` и выполни:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Тесты
```bash
python manage.py test
```
