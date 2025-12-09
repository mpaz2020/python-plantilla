
from django.shortcuts import render


def simple(request):
    return render(request, 'simple.html', {})


def dinamico(request, name):
    categorias = ['Categoria 1', 'Categoria 2', 'Categoria 3']
    context = {'name': name, 'categorias': categorias}
    return render(request=request, template_name="dinamico.html", context=context)


def estaticos(request):
    return render(request, 'estatico.html', {})


def herencia(request):
    return render(request, 'herencia.html', {})


def index(request):
    return render(request, 'index.html')


def portfolio(request):
    return render(request, 'portfolio.html')
