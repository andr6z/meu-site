"""
URL configuration for meu_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core.views import (
    hello,
    sobre,
    saudacao,
    detalhe_post,
    criar_post,
    editar_post,
    apagar_post,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', hello, name='hello'),
    path('sobre/', sobre, name='sobre'),
    path('saudacao/<str:name>/', saudacao, name='saudacao'),
    path('post/<int:post_id>/', detalhe_post, name='detalhe_post'),
    path('novo-post/', criar_post, name='criar_post'),
    path('post/<int:post_id>/editar/', editar_post, name='editar_post'),
    path('post/<int:post_id>/apagar/', apagar_post, name='apagar_post'),
]
