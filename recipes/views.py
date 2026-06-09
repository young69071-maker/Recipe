from django.shortcuts import render

# Mock data since models are not required
RECIPES = [
    {
        'id': 1,
        'title': 'Classic Pancakes',
        'description': 'Fluffy and delicious pancakes perfect for breakfast.',
        'ingredients': ['1 cup flour', '1 tbsp sugar', '1 cup milk', '1 egg', '2 tbsp butter'],
        'instructions': 'Mix dry ingredients. Whisk wet ingredients. Combine and cook on a griddle until golden brown.'
    },
    {
        'id': 2,
        'title': 'Spaghetti Bolognese',
        'description': 'A hearty Italian pasta dish with a rich meat sauce.',
        'ingredients': ['200g spaghetti', '100g ground beef', '1 can tomato sauce', '1 onion', '2 cloves garlic'],
        'instructions': 'Boil pasta. Sauté onion and garlic. Brown beef. Add sauce and simmer. Serve over pasta.'
    },
    {
        'id': 3,
        'title': 'Greek Salad',
        'description': 'A fresh and healthy salad with feta and olives.',
        'ingredients': ['2 tomatoes', '1 cucumber', '50g feta cheese', '10 olives', 'Olive oil'],
        'instructions': 'Chop vegetables. Combine in a bowl. Add feta and olives. Drizzle with olive oil and serve.'
    }
]

def home(request):
    return render(request, 'recipes/home.html')

def recipe_list(request):
    return render(request, 'recipes/list.html', {'recipes': RECIPES})

def recipe_detail(request, recipe_id):
    recipe = next((r for r in RECIPES if r['id'] == recipe_id), None)
    return render(request, 'recipes/detail.html', {'recipe': recipe})
