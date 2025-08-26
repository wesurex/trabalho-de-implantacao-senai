
# Found Funko — Catálogo de Ofertas/Produtos

**Found Funko** é um catálogo de produtos Funko Pop com curadoria.  
A ideia é simples: concentrar os itens em um só lugar e, ao clicar em **Ver Produto**, direcionar o usuário para a **URL vinculada ao item** (loja/parceiro), sempre em uma nova aba. O projeto **não** processa vendas; funciona como **indicador/curador**.

> Criadores: **Andressa K. Barros, Leonardo Giovanella, Rafael Simon e Wesley Reinert**

---

## ✨ Principais recursos

- **Home destacada**
  - **Banner full width** (100% da tela), **transição com fade**, autoplay, **sem setas/indicadores**.
  - **Faixa de parceiros** com **background #FFD700**, logos em **tamanho padronizado**, rolando em **carrossel infinito**.
  - **Novidades**: últimos **12** produtos (grid **4 por linha** em telas médias+), com **botão “Ver Produto”** (abre a URL do item em nova aba) e **Detalhes**.
- **Tema dark** (preto, textos brancos, destaques em amarelo ouro).
- **Admin do Django** com thumbs de imagens para Banners/Produtos/Parceiros.
- **Modelagem simples** e extensível (Categoria, Produto, Banner, Parceiros).

---

## 🧱 Modelos (resumo)

- **Categoria**
  - `nome`, `descricao`
- **Produto**
  - `nome`, `categoria (FK)`, `foto (ImageField)`, `descricao`, `preco`, `url`  
  - O botão **Ver Produto** abre `produto.url` em nova aba (sem exibir nome da loja).
- **Banner**
  - `titulo`, `imagem (ImageField)`, `link (opcional)`, `ativo (bool)`
- **Parceiros**
  - `nome`, `logo (ImageField)`, `site (opcional)`, `ativo (bool)`

> Observação: o projeto contém modelos de e-commerce (Cliente/Pedido/ItemPedido) que **não são necessários** para o catálogo, mas podem ser aproveitados futuramente.

---

## 🧰 Stack & Dependências

- **Python** 3.10+
- **Django** 5.2.5
- **Pillow** (upload de imagens)
- **Bootstrap 5** (CDN)

`requirements.txt` (mínimo):

```

asgiref==3.9.1
Django==5.2.5
pillow==11.3.0
sqlparse==0.5.3
tzdata==2025.2

````

> Produção (opcional): `whitenoise`, `gunicorn` (ou `uvicorn`/`daphne`), `django-environ`, `psycopg2-binary`.

---

## 🚀 Como rodar localmente

1) **Clone** e entre na pasta:
```bash
git clone <seu-repositorio.git>
cd found-funko
````

2. **Ambiente virtual**:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. **Instale** as dependências:

```bash
pip install -r requirements.txt
```

4. **Migrações**:

```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Usuário admin** (opcional, para cadastrar banners/produtos/parceiros):

```bash
python manage.py createsuperuser
```

6. **Executar**:

```bash
python manage.py runserver
```

* App: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
* Admin: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 🖼️ Configuração de mídia/estáticos

No `settings.py`:

```python
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

STATIC_URL = '/static/'
# se tiver a pasta "static" na raiz do projeto:
STATICFILES_DIRS = [ BASE_DIR / 'static' ]
```

No `urls.py` principal:

```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ... suas rotas
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

**Favicon** (para evitar 404):

```html
<link rel="icon" href="{% static 'favicon.ico' %}" type="image/x-icon">
```

---

## 🧭 Rotas principais (exemplo)

* `/` — Home (banner com fade, parceiros em faixa amarela, novidades 12 itens)
* `/produto/<id>/` — Detalhe do produto (botão **Ver Produto** → `produto.url`)
* `/categoria/<id>/` — Produtos filtrados por categoria
* `/admin/` — Painel administrativo

> (Opcional) `/lancamentos/` — página de “ver mais” para as novidades; pode ser adicionada posteriormente.

---

## 🧑‍💼 Fluxo de conteúdo (admin)

1. **Banners** → ative 2+ para ver o **carrossel com fade**.
2. **Parceiros** → cadastre `nome`, `logo` e (se quiser) `site`. As logos aparecem padronizadas na faixa **#FFD700** com rolagem infinita.
3. **Categorias** → crie as categorias (ex.: Marvel, DC, Animações…).
4. **Produtos** → cadastre itens com `foto`, `preco`, `url` (o botão **Ver Produto** usará este link).

---

## 🖥️ UI da Home (o que entregamos)

* **Banner**: ocupa 100% da largura, altura responsiva, **transição com fade**, autoplay, sem setas/bullets.
* **Parceiros**: faixa **amarela #FFD700**, logos com **altura fixa**, **rolagem contínua** (marquee CSS).
* **Novidades**: grid responsivo (4 colunas em telas médias+), máximo 12 itens, cada card com:

  * Imagem (ou placeholder),
  * Nome e preço,
  * **Ver Produto** (nova aba),
  * **Detalhes** (página interna).

---

## 🧩 Estrutura de pastas (resumo)

```
found-funko/
├─ loja/
│  ├─ models.py        # Categoria, Produto, Banner, Parceiros (+ecommerce opcional)
│  ├─ views.py         # home, produto_detalhe, categoria, etc.
│  ├─ urls.py
│  ├─ admin.py         # thumbs e filtros
│  └─ templates/loja/
│     ├─ base.html
│     ├─ home.html
│     ├─ produto_detalhe.html
│     └─ categoria.html
├─ static/
│  └─ loja/
│     └─ img/          # logo, favicon, etc.
└─ media/
   ├─ produtos/
   ├─ banners/
   └─ parceiros/
```

---

## 🧪 Dicas & Troubleshooting

* **Carrossel não troca?**
  Garanta que o **Bootstrap JS bundle** está carregado no `base.html`:

  ```html
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"
          integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz"
          crossorigin="anonymous"></script>
  ```

  E que há **2+ banners ativos**.

* **Imagens não aparecem?**
  Verifique `MEDIA_URL`/`MEDIA_ROOT` e o mapeamento em `urls.py` (ver seção de mídia acima).

* **URL sem http/https**
  Prefira salvar `produto.url` com protocolo (`https://...`) para evitar bloqueios do navegador.

---

## 📈 Roadmap (ideias futuras)

* Busca por nome/categoria, paginação de lançamentos.
* Posição/ordem de banners e parceiros.
* Score de destaque para novidades (preço, recência).
* Painel de curadoria com métricas de clique.

---

## 👥 Autoria

* **Andressa K. Barros**
* **Leonardo Giovanella**
* **Rafael Simon**
* **Wesley Reinert**

---

## 📄 Licença

Projeto acadêmico/demonstrativo.

