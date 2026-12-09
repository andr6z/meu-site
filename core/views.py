from django.shortcuts import render
from .models import Post

def hello(request):
    posts = Post.objects.filter(publicado=True).order_by('-criado_em')
    contexto = {
        'posts': posts,
    }
    return render(request, 'core/hello.html', contexto)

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