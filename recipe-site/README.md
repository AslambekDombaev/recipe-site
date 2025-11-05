# Сайт рецептов на Django

Простой сайт для публикации кулинарных рецептов.

## Установка

1. Установите зависимости: `pip install -r requirements.txt`
2. Выполните миграции: `python manage.py migrate`
3. Создайте суперпользователя: `python manage.py createsuperuser`
4. Запустите сервер: `python manage.py runserver`

## Наполнение данными

Для добавления тестовых данных выполните:
`python create_sample_data.py`