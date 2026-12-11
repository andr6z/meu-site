from django import forms 
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['titulo', 'conteudo', 'publicado']
        labels = {
            'titulo': 'Título do Post',
            'conteudo': 'Conteúdo',
            'publicado': 'Publicar imediatamente?',
        }