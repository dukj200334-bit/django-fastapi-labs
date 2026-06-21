# django_log — Лабораторная работа №9. Логирование в Django

## Структура проекта

```
django_log/
├── manage.py
├── requirements.txt
├── warning.log              # создаётся автоматически при первом WARNING/ERROR
├── django_log/               # основной проект
│   ├── settings.py           # содержит итоговую конфигурацию LOGGING
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── log/                       # приложение, демонстрирующее логирование
    ├── views.py               # my_view (Пример 1) и welcome_page (Пример 2)
    ├── urls.py
    ├── models.py
    ├── admin.py
    ├── apps.py
    └── migrations/
```

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate.bat        # Windows
# или
source .venv/bin/activate         # Linux/macOS

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
```

## Проверка работы

| URL | Что происходит |
|-----|-----------------|
| http://127.0.0.1:8000/        | Отображает приветствие и пишет WARNING в консоль и в `warning.log` |
| http://127.0.0.1:8000/test/   | Отображает "Hello, world!" и пишет INFO/WARNING/ERROR в консоль |

После нескольких обращений к страницам в корне проекта появится/обновится
файл `warning.log` со строками вида:

```
WARNING 2026-06-21 14:25:40,424 views Homepage was accessed at 2026-06-21 14:25:40.424901 hours!
```

а в консоли (terminal, где запущен `runserver`) появятся строки вида:

```
INFO This is an information message.
WARNING This is a warning message.
ERROR This is an error message.
```
