from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from .forms import PostForm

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

def detalhe_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, publicado=True)
    contexto = {
        'post': post,
    }
    return render(request, 'core/detalhe_post.html', contexto)

def criar_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('hello')
    else:
        form = PostForm()

    contexto = {
        'form': form,
    }
    return render(request, 'core/criar_post.html', contexto)

def editar_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('hello')
    else:
        form = PostForm(instance=post)

    contexto = {
        'form': form,
        'post': post,
    }
    return render(request, 'core/editar_post.html', contexto)

def apagar_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        post.delete()
        return redirect('hello')

    contexto = {
        'post': post,
    }
    return render(request, 'core/apagar_post.html', contexto)