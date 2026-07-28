from django.shortcuts import render

def home(request):
    films = [
    {
        'title': 'Дюна: Часть вторая',
        'genre': 'Фантастика',
        'rating': 8.6,
        'is_new': True,
        'is_available': True
    },
    {
        'title': 'Интерстеллар',
        'genre': 'Фантастика',
        'rating': 9.0,
        'is_new': False,
        'is_available': True
    },
    {
        'title': 'Мастер и Маргарита',
        'genre': 'Фэнтези',
        'rating': 7.8,
        'is_new': True,
        'is_available': False
    },
    {
        'title': 'Оппенгеймер',
        'genre': 'Биография',
        'rating': 8.5,
        'is_new': False,
        'is_available': True
    }
    ]
    
    return render(request, 'index.html', {'films': films})