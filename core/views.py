from django.shortcuts import render

def hello(request):
    return render(request, 'core/hello.html')

def sobre(request):
    contexto = {
        'autor': 'André',
        'status_blog': 'Em desenvolvimento',
    }
    return render(request, 'core/sobre.html', contexto)

def saudacao(request, name):
    contexto = {
        'usuario': name,
    }
    return render(request, 'core/saudacao.html', contexto)