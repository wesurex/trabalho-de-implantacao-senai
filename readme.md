Posso sim — gero o **conteúdo completo do `README.md`** aqui. Como não consigo anexar arquivos diretamente, cole e rode **um** dos comandos abaixo para criar o arquivo com o conteúdo certinho (sem nada “cortado”).

---

### 💻 Bash (Linux/macOS/Git Bash)

```bash
cat > README.md << 'EOF'
# Loja Funk Pop – Django E-commerce

Projeto de e-commerce simples para exibir produtos Funko Pop utilizando Django, com tema escuro, listagem por categorias e link externo para compra.

---

## Tecnologias utilizadas

- Python 3.10+
- Django 5.2.5
- Pillow 11.3.0
- SQLite (banco padrão do Django)
- Bootstrap 5 (via CDN)
- HTML com CSS inline (sem depender de arquivo CSS externo)

---

## Dependências

Arquivo `requirements.txt`:

```

asgiref==3.9.1
Django==5.2.5
pillow==11.3.0
sqlparse==0.5.3
tzdata==2025.2

````

---

## Como rodar o projeto localmente

1. **Clone o repositório:**
```bash
git clone https://github.com/seu-usuario/loja-funk-pop.git
cd loja-funk-pop
````

2. **Crie e ative um ambiente virtual:**

```bash
python -m venv venv

# Ativar:
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. **Instale as dependências:**

```bash
pip install -r requirements.txt
```

4. **Aplique as migrações:**

```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Crie um superusuário (opcional):**

```bash
python manage.py createsuperuser
```

6. **Execute o servidor:**

```bash
python manage.py runserver
```

7. **Acesse:**

* Loja: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
* Admin: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## Configuração de mídia (imagens)

No `settings.py` (se ainda não tiver):

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

No `urls.py` principal:

```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ... suas rotas
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

## Funcionalidades

* Cadastro e exibição de produtos com:

  * Nome, descrição, preço
  * Foto (upload via admin)
  * Categoria (relacionamento)
  * URL externa para compra (abre em nova aba)
* Listagem por categorias
* Tema escuro com CSS inline
* Templates responsivos (Bootstrap via CDN)
* Administração com Django Admin

---

## URLs principais

* `/` — listagem de produtos
* `/produto/<id>/` — detalhe do produto
* `/categoria/<id>/` — produtos filtrados por categoria
* `/admin/` — painel administrativo

---

## Modelos (resumo)

* **Categoria**: `nome`, `descricao`
* **Produto**: `nome`, `categoria(FK)`, `foto(ImageField)`, `descricao`, `preco`, `url`
* **Cliente**: `user(OneToOne)`, `email`, `telefone`, `endereco`
* **Pedido**: `cliente(FK)`, `data_pedido`, `total`
* **ItemPedido**: `pedido(FK)`, `produto(FK)`, `quantidade`, `preco_unitario`, `subtotal` (atualiza `total` do pedido no `save`)

---

## Exemplo de Produto (JSON)

```json
{
  "nome": "Funko Pop - Spider-Man",
  "preco": "119.90",
  "categoria": "Marvel",
  "foto": "upload...",
  "descricao": "Edição colecionável do Homem-Aranha.",
  "url": "https://exemplo.com/produto/spiderman"
}
```

---

## Roadmap (ideias)

* [ ] Carrinho de compras com `sessions`
* [ ] Checkout (Stripe/PagSeguro)
* [ ] Busca e filtros avançados
* [ ] Paginação
* [ ] Área do cliente e histórico de pedidos

---

## Licença

Este projeto está licenciado sob a [MIT License](LICENSE).
EOF

````

---

### 🪟 PowerShell (Windows)

```powershell
@'
# Loja Funk Pop – Django E-commerce

Projeto de e-commerce simples para exibir produtos Funko Pop utilizando Django, com tema escuro, listagem por categorias e link externo para compra.

---

## Tecnologias utilizadas

- Python 3.10+
- Django 5.2.5
- Pillow 11.3.0
- SQLite (banco padrão do Django)
- Bootstrap 5 (via CDN)
- HTML com CSS inline (sem depender de arquivo CSS externo)

---

## Dependências

Arquivo `requirements.txt`:

````

asgiref==3.9.1
Django==5.2.5
pillow==11.3.0
sqlparse==0.5.3
tzdata==2025.2

````

---

## Como rodar o projeto localmente

1. **Clone o repositório:**
```bash
git clone https://github.com/seu-usuario/loja-funk-pop.git
cd loja-funk-pop
````

2. **Crie e ative um ambiente virtual:**

```bash
python -m venv venv

# Ativar:
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. **Instale as dependências:**

```bash
pip install -r requirements.txt
```

4. **Aplique as migrações:**

```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Crie um superusuário (opcional):**

```bash
python manage.py createsuperuser
```

6. **Execute o servidor:**

```bash
python manage.py runserver
```

7. **Acesse:**

* Loja: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
* Admin: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## Configuração de mídia (imagens)

No `settings.py` (se ainda não tiver):

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

No `urls.py` principal:

```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ... suas rotas
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

## Funcionalidades

* Cadastro e exibição de produtos com:

  * Nome, descrição, preço
  * Foto (upload via admin)
  * Categoria (relacionamento)
  * URL externa para compra (abre em nova aba)
* Listagem por categorias
* Tema escuro com CSS inline
* Templates responsivos (Bootstrap via CDN)
* Administração com Django Admin

---

## URLs principais

* `/` — listagem de produtos
* `/produto/<id>/` — detalhe do produto
* `/categoria/<id>/` — produtos filtrados por categoria
* `/admin/` — painel administrativo

---

## Modelos (resumo)

* **Categoria**: `nome`, `descricao`
* **Produto**: `nome`, `categoria(FK)`, `foto(ImageField)`, `descricao`, `preco`, `url`
* **Cliente**: `user(OneToOne)`, `email`, `telefone`, `endereco`
* **Pedido**: `cliente(FK)`, `data_pedido`, `total`
* **ItemPedido**: `pedido(FK)`, `produto(FK)`, `quantidade`, `preco_unitario`, `subtotal` (atualiza `total` do pedido no `save`)

---

## Exemplo de Produto (JSON)

```json
{
  "nome": "Funko Pop - Spider-Man",
  "preco": "119.90",
  "categoria": "Marvel",
  "foto": "upload...",
  "descricao": "Edição colecionável do Homem-Aranha.",
  "url": "https://exemplo.com/produto/spiderman"
}
```

---

## Roadmap (ideias)

* [ ] Carrinho de compras com `sessions`
* [ ] Checkout (Stripe/PagSeguro)
* [ ] Busca e filtros avançados
* [ ] Paginação
* [ ] Área do cliente e histórico de pedidos

---

## Licença

Este projeto está licenciado sob a [MIT License](LICENSE).
'@ | Set-Content -Path README.md -Encoding UTF8

```

Pronto! Isso cria o arquivo **README.md** completo e formatado 100% em Markdown, sem nada cortar. Se quiser, faço também o `.gitignore` e a `LICENSE`.
```
