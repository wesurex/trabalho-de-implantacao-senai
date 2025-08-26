# loja/admin.py
from django.contrib import admin
from .models import Produto, Categoria, Cliente, Pedido, ItemPedido, Banner, Parceiros

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'categoria', 'preco')
    search_fields = ('nome', 'categoria__nome')
    list_filter = ('categoria',)

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'descricao')
    search_fields = ('nome',)

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'ativo')
    search_fields = ('titulo',)


admin.site.register(Parceiros)
admin.site.register(Cliente)
admin.site.register(Pedido)
admin.site.register(ItemPedido)
