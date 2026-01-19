# 💎 Élite Store - Premium E-commerce Django

Um sistema completo de e-commerce premium desenvolvido com Django e Tailwind CSS, com design sofisticado, funcionalidades modernas e integrações profissionais.

## ✨ Novas Funcionalidades (Refatoração Recente)

### 💳 Pagamentos com Stripe
- Integração completa com **Stripe Checkout**.
- Pagamentos seguros e modernos.
- Webhooks configurados para atualização automática do status do pedido.
- Captura de detalhes do cliente (endereço, telefone) diretamente do checkout.

### 🤖 Chat com IA (Gemini)
- Assistente virtual integrado powered by **Google Gemini AI**.
- Contexto dos produtos da loja: a IA conhece o catálogo e pode responder dúvidas técnicas e comerciais.
- Widget de chat moderno e flutuante em todas as páginas.

### 🔐 Autenticação Social
- Login e Cadastro com **Google** (via `django-allauth`).
- Sistema robusto de autenticação de usuários.
- Páginas de login e cadastro customizadas.

### 📧 E-mails Transacionais (SendGrid)
- Envio automático de e-mails de confirmação de pedido.
- Templates HTML profissionais para e-mails.
- Integração via API do **SendGrid**.

---

## ✨ Funcionalidades Principais

### 🏠 Homepage
- Banner promocional responsivo
- Seção de categorias com ícones
- Carrossel de produtos em destaque
- Chat Widget integrado

### 🛍️ Produtos
- Listagem com filtros avançados
- Página de detalhes rica em informações
- Sistema de favoritos
- Carrinho de compras persistente na sessão

### 🛒 E-commerce
- Carrinho dinâmico
- **Checkout Integrado ao Stripe**
- Página de sucesso com detalhes do pedido e confirmação por e-mail
- Histórico de pedidos no perfil do usuário

## 🛠️ Tecnologias

- **Backend**: Django 5.2.4
- **Frontend**: Tailwind CSS (Build process via npm), Font Awesome
- **Banco de Dados**: SQLite (dev) / PostgreSQL (prod)
- **Pagamentos**: Stripe API
- **AI**: Google Generative AI (Gemini)
- **E-mail**: SendGrid API
- **Auth**: Django Allauth (Google OAuth2)

## 🚀 Instalação e Execução

### Pré-requisitos
- Python 3.11+
- Git
- Node.js & npm (para build do CSS)

### 1. Clone o repositório
```bash
git clone <repository-url>
cd loja_virtual
```

### 2. Crie o ambiente virtual
```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure as Variáveis de Ambiente
Crie um arquivo `.env` na raiz do projeto e configure as chaves das APIs. Você precisará de contas no Stripe, Google Cloud (para Gemini e OAuth), e SendGrid.

```env
DEBUG=True
SECRET_KEY=sua-chave-secreta-aqui
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0

# Stripe Configuration
STRIPE_PUBLIC_KEY=pk_test_...
STRIPE_SECRET_KEY=sk_test_...
STRIPE_WEBHOOK_SECRET=whsec_...

# Google Gemini AI
GOOGLE_API_KEY=AIzaSy...

# SendGrid Email
SENDGRID_API_KEY=SG....
FROM_EMAIL=seu-email@dominio.com

# Google OAuth (Opcional se usar apenas login local)
# Configurado via Django Admin > Social Applications, mas keys podem ser necessárias dependendo do setup
```

### 5. Setup do Banco de Dados
```bash
python manage.py migrate
```

### 6. Crie um Superusuário
```bash
python manage.py createsuperuser
```

### 7. Build do Frontend (Tailwind CSS)
Para gerar o arquivo CSS final com as classes utilizadas:
```bash
npm install
npm run build-css-prod
```

### 8. Colete Arquivos Estáticos
```bash
python manage.py collectstatic --noinput
```

### 9. Execute o Servidor
```bash
python manage.py runserver
```

Acesse: http://127.0.0.1:8000

## 🔧 Configuração do Webhook Stripe (Desenvolvimento)
Para testar os webhooks localmente:
1. Instale o Stripe CLI.
2. Login: `stripe login`
3. Forward: `stripe listen --forward-to localhost:8000/stripe/webhook/`
4. Copie o segredo de assinatura (`whsec_...`) para o seu `.env` na variável `STRIPE_WEBHOOK_SECRET`.

## 🤝 Contribuição
1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/NovaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona NovaFeature'`)
4. Push para a branch (`git push origin feature/NovaFeature`)
5. Abra um Pull Request

## 📄 Licença
Este projeto está sob a licença MIT.
