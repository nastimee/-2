from django.shortcuts import render
from .models import MAMMALS, BIRDS


def mammal_list(request):
    """Список млекопитающих + поиск по названию и месту обитания."""
    query = request.GET.get('search', '').strip()   # что ввёл пользователь
    if query:
        filtered = []                                # сюда попадут подходящие
        for mammal in MAMMALS:
            if (query.lower() in mammal.get_name().lower()
                    or query.lower() in mammal.get_habitat().lower()):
                filtered.append(mammal)
    else:
        filtered = MAMMALS                           # пустой поиск — все
    return render(request, 'animals/mammal_list.html',
                  {'mammals': filtered, 'search_query': query})


def bird_list(request):
    """Список птиц + поиск по названию и размаху крыльев."""
    query = request.GET.get('search', '').strip()
    if query:
        filtered = []
        for bird in BIRDS:
            if (query.lower() in bird.get_name().lower()
                    or query.lower() in str(bird.get_wingspan()).lower()):
                filtered.append(bird)
    else:
        filtered = BIRDS
    return render(request, 'animals/bird_list.html',
                  {'birds': filtered, 'search_query': query})
