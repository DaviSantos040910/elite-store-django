# 💎 Élite Store - Premium E-commerce Django

Um sistema completo de e-commerce premium desenvolvido com Django e Tailwind CSS, com design sofisticado inspirado em glass morphism e experiência de usuário de alta qualidade.

## ✨ Funcionalidades

### 🏠 Homepage
- Banner promocional responsivo
- Seção de categorias com ícones
- Carrossel de produtos em destaque (até 8 itens)
- Seção de recursos (entrega, segurança, suporte)

### 🛍️ Produtos
- Listagem com filtros avançados (categoria, marca, faixa de preço, busca)
- Página de detalhes com imagem grande, descrição e botões de ação
- Sistema de favoritos com ícone de coração
- Carrinho de compras baseado em sessão
- Checkout completo com formulário de dados pessoais

### 👤 Usuários
- Sistema de autenticação (login, cadastro, logout)
- Página de perfil com histórico de pedidos
- Lista de favoritos (/favoritos/)
- Integração com django.contrib.auth

### 🛒 E-commerce
- Carrinho com atualização de quantidades
- Checkout com múltiplas formas de pagamento (PIX, Cartão, Boleto)
- Página de sucesso com detalhes do pedido
- Sistema de pedidos completo

### 🎨 Design
- Interface responsiva com Tailwind CSS
- Design mobile-first
- Navegação fixa com menu hamburger
- Animações suaves e transições
- Inspirado no design da C&A

## 🛠️ Tecnologias

- **Backend**: Django 5.2.4
- **Frontend**: Tailwind CSS, Font Awesome, Google Fonts
- **Banco de Dados**: SQLite (desenvolvimento) / PostgreSQL (produção)
- **Containerização**: Docker & Docker Compose
- **Deploy**: Preparado para Railway
- **Hot Reload**: django-browser-reload

## 📋 Modelos

### Category
- `name`: Nome da categoria
- `slug`: URL amigável

### Brand
- `name`: Nome da marca
- `slug`: URL amigável

### Product
- `name`: Nome do produto
- `slug`: URL amigável
- `image`: Imagem do produto
- `description`: Descrição
- `price`: Preço
- `category`: Categoria (FK)
- `brand`: Marca (FK)
- `featured`: Produto em destaque
- `active`: Produto ativo
- `created_at`: Data de criação

### Order
- `name`: Nome do cliente
- `email`: E-mail
- `phone`: Telefone
- `address`: Endereço
- `payment_method`: Método de pagamento
- `date`: Data do pedido
- `total`: Total
- `user`: Usuário (opcional, FK)
- `status`: Status do pedido

### OrderItem
- `order`: Pedido (FK)
- `product`: Produto (FK)
- `quantity`: Quantidade
- `price`: Preço

### Favorite
- `product`: Produto (FK)
- `user`: Usuário (FK)

## 🚀 Instalação e Execução

### Pré-requisitos
- Python 3.11+
- Git

### 1. Clone o repositório
```bash
git clone <repository-url>
cd loja_virtual
```

### 2. Crie o ambiente virtual
```bash
python -m venv venv
```

### 3. Ative o ambiente virtual
```bash
# Windows
.\venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 4. Instale as dependências
```bash
pip install -r requirements.txt
```

### 5. Configure as variáveis de ambiente
Crie um arquivo `.env` na raiz do projeto:
```env
DEBUG=True
SECRET_KEY=sua-chave-secreta-aqui
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0
```

### 6. Execute as migrações
```bash
python manage.py migrate
```

### 7. Crie um superusuário
```bash
python manage.py createsuperuser
```

### 8. Execute o servidor
```bash
python manage.py runserver
```

Acesse: http://127.0.0.1:8000

## 🐳 Docker

### Desenvolvimento com Docker Compose
```bash
docker-compose up --build
```

### Build para produção
```bash
docker build -t loja-virtual .
docker run -p 8000:8000 loja-virtual
```

## 🌐 Deploy no Railway

1. Conecte seu repositório ao Railway
2. Configure as variáveis de ambiente:
   - `DEBUG=False`
   - `SECRET_KEY=sua-chave-secreta-segura`
   - `DATABASE_URL=postgresql://...` (Railway fornece automaticamente)
   - `ALLOWED_HOSTS=*.railway.app,seu-dominio.com`

3. O Railway detectará automaticamente o Dockerfile e fará o deploy

## 📱 Páginas Implementadas

- `/` - Homepage
- `/produtos/` - Listagem de produtos
- `/produto/<slug>/` - Detalhes do produto
- `/carrinho/` - Carrinho de compras
- `/checkout/` - Finalizar compra
- `/pedido-sucesso/<id>/` - Página de sucesso
- `/perfil/` - Perfil do usuário
- `/favoritos/` - Lista de favoritos
- `/login/` - Login
- `/cadastro/` - Cadastro
- `/logout/` - Logout
- `/admin/` - Painel administrativo

## 🎯 Funcionalidades Principais

### Carrinho de Compras
- Baseado em sessão (não requer login)
- Adicionar/remover produtos
- Atualizar quantidades
- Cálculo automático de totais

### Sistema de Favoritos
- Requer autenticação
- Adicionar/remover com AJAX
- Página dedicada para gerenciar favoritos

### Filtros de Produtos
- Por categoria
- Por marca
- Por faixa de preço
- Busca por nome/descrição
- Paginação

### Checkout
- Formulário completo de dados
- Múltiplas formas de pagamento
- Validação de dados
- Criação automática de pedidos

## 🔧 Configurações

### Static Files
- Configurado com WhiteNoise para servir arquivos estáticos
- Tailwind CSS customizado
- Font Awesome para ícones

### Media Files
- Upload de imagens de produtos
- Configurado para desenvolvimento e produção

### Banco de Dados
- SQLite para desenvolvimento
- PostgreSQL para produção
- Migrações automáticas

## 🎨 Personalização

### Tailwind CSS
O arquivo `static/css/output.css` contém classes customizadas:
- `.btn-primary` - Botão primário
- `.btn-secondary` - Botão secundário
- `.card` - Card de produto
- `.input-field` - Campo de formulário
- `.nav-link` - Link de navegação

### Cores
- Primária: Azul (#2563eb)
- Secundária: Cinza
- Sucesso: Verde
- Erro: Vermelho
- Aviso: Amarelo

## 📋 TODO / Melhorias Futuras

- [ ] Sistema de avaliações de produtos
- [ ] Cupons de desconto
- [ ] Cálculo de frete
- [ ] Integração com gateway de pagamento
- [ ] Sistema de notificações
- [ ] Relatórios de vendas
- [ ] API REST
- [ ] PWA (Progressive Web App)
- [ ] Testes automatizados

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Suporte

Para suporte, envie um email para contato@lojavirtual.com ou abra uma issue no GitHub.

---

Desenvolvido com ❤️ usando Django e Tailwind CSS
