# Практическое занятие №14. Разработка пользовательского интерфейса (HTML/CSS)

Копия страницы поисковика, сделанная на HTML и CSS в проекте Django.

## Запуск (терминал PyCharm, папка с manage.py)
    python3 -m pip install django
    python3 manage.py runserver

Открыть: http://127.0.0.1:8000/

## Где что лежит
- `site_project/settings.py` — приложение `main` добавлено в INSTALLED_APPS
- `site_project/urls.py`     — маршрут главной страницы
- `main/views.py`            — функция `index`, отдаёт страницу
- `main/templates/main/index.html` — HTML-разметка (хедер, поиск, кнопки, футер)
- `main/static/main/styles.css`    — CSS-оформление

## Что вложить в отчёт
1. Скриншот оригинала (google.com) и скриншот вашей страницы
2. Ссылка на GitHub с проектом
3. Скриншот при наведении на поисковую строку (появляется тень)
