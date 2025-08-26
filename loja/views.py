from django.shortcuts import render, get_object_or_404
from .models import Produto, Categoria

def home(request):
    produtos = Produto.objects.all()
    categorias = Categoria.objects.all()
    return render(request, 'loja/home.html', {'produtos': produtos, 'categorias': categorias})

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
