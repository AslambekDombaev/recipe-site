import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'recipe_site.settings')
django.setup()

from django.contrib.auth.models import User
from recipes.models import Category, Recipe

def create_sample_data():
    # Создаем пользователей
    user1 = User.objects.create_user('chef_ivan', 'ivan@example.com', 'testpass123')
    user2 = User.objects.create_user('baker_maria', 'maria@example.com', 'testpass123')
    
    # Создаем категории
    breakfast = Category.objects.create(name='Завтраки')
    lunch = Category.objects.create(name='Обеды')
    
    # Создаем рецепты
    Recipe.objects.create(
        title='Омлет с овощами',
        description='Вкусный и полезный завтрак',
        ingredients='Яйца, помидоры, перец, соль',
        cooking_steps='1. Взбить яйца\n2. Добавить овощи\n3. Жарить на сковороде',
        cooking_time=15,
        author=user1,
        category=breakfast,
        difficulty='easy'
    )
    
    Recipe.objects.create(
        title='Спагетти Карбонара',
        description='Классический итальянский рецепт',
        ingredients='Спагетти, бекон, сыр, яйца',
        cooking_steps='1. Отварить спагетти\n2. Обжарить бекон\n3. Смешать все ингредиенты',
        cooking_time=25,
        author=user2,
        category=lunch,
        difficulty='medium'
    )
    
    print("Тестовые данные созданы!")

if __name__ == '__main__':
    create_sample_data()