from django.shortcuts import render


def home(request):
    return render(request, 'core/home.html')


def about(request):
    context = {'texto': 'Soy Federico y este es mi blog simple de libros. Me gusta aprender Django y leer.'}
    return render(request, 'core/about.html', context)