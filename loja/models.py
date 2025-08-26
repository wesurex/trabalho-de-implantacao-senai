from django.db import models
from django.contrib.auth.models import User

class Categoria(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da Categoria")
    descricao = models.TextField(verbose_name="Descrição da Categoria", blank=True, null=True)

    def __str__(self):
        return self.nome
    
class Produto(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome do Produto")
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='produtos')
    foto = models.ImageField(upload_to='produtos/', verbose_name="Foto do Produto", blank=True, null=True)
    descricao = models.TextField(verbose_name="Descrição do Produto", blank=True, null=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço do Produto", default=0.00)
    url = models.URLField(verbose_name="URL do Produto", blank=True, null=True)
    

    def __str__(self):
        return self.nome
    
class Cliente(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    email = models.EmailField()
    telefone = models.CharField(max_length=15)
    endereco = models.CharField(max_length=255)

    def __str__(self):
        return self.user.username
    
class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    data_pedido = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return f"Pedido {self.id} - Cliente: {self.cliente.user.username}"
    
class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(default=1)
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"{self.quantidade} x {self.produto.nome} no Pedido {self.pedido.id}"
    
    def save(self, *args, **kwargs):
        self.subtotal = self.quantidade * self.preco_unitario
        super().save(*args, **kwargs)
        self.pedido.total = sum(item.subtotal for item in self.pedido.itens.all())
        self.pedido.save()
        
    class Meta:
        verbose_name = "Item do Pedido"
        verbose_name_plural = "Itens do Pedido"
        ordering = ['-pedido__data_pedido']
        
class Banner(models.Model):
    titulo = models.CharField(max_length=100, verbose_name="Título do Banner")
    imagem = models.ImageField(upload_to='banners/', verbose_name="Imagem do Banner")
    link = models.URLField(verbose_name="Link do Banner", blank=True, null=True)
    ativo = models.BooleanField(default=True, verbose_name="Ativo")

    def __str__(self):
        return self.titulo
    
    class Meta:
        verbose_name = "Banner"
        verbose_name_plural = "Banners"
        ordering = ['-id']
        
class Parceiros(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome do Parceiro")
    logo = models.ImageField(upload_to='parceiros/', verbose_name="Logo do Parceiro")
    site = models.URLField(verbose_name="Site do Parceiro", blank=True, null=True)
    ativo = models.BooleanField(default=True, verbose_name="Ativo")

    def __str__(self):
        return self.nome
    
    class Meta:
        verbose_name = "Parceiro"
        verbose_name_plural = "Parceiros"
        ordering = ['nome']