from django.shortcuts import render, get_object_or_404
from .models import Produto, Categoria, Banner, Parceiros

def home(request):
    banners = Banner.objects.filter(ativo=True).order_by('-id')
    parceiros = Parceiros.objects.filter(ativo=True).order_by('nome')
    novidades = Produto.objects.order_by('-id')[:12]
    categorias = Categoria.objects.all()
    return render(request, 'loja/home.html', {
        'banners': banners,
        'parceiros': parceiros,
        'novidades': novidades,
        'categorias': categorias,
    })

def produto_detalhe(request, id):
    produto = get_object_or_404(Produto, id=id)
    return render(request, 'loja/produto_detalhe.html', {'produto': produto})

def produtos_por_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    produtos = Produto.objects.filter(categoria=categoria)
    return render(request, 'loja/categoria.html', {
        'categoria': categoria,
        'produtos': produtos
    })
