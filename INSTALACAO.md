"# 📋 Guia de Instalação - HC Espetos

## 🎯 Opção 1: Apenas Frontend (Recomendado)

Esta é a opção mais simples para usar o site:

### Passos:
1. **Baixe todos os arquivos** da pasta `hc-espetos`
2. **Abra o arquivo** `frontend/index.html` no seu navegador
3. **Pronto!** O site está funcionando

### Para usar um servidor local:
```bash
# Navegue até a pasta frontend
cd frontend

# Inicie um servidor local (Python)
python -m http.server 8080

# Ou use Node.js se preferir
npx serve . -p 8080
```

Acesse: `http://localhost:8080`

---

## 🎯 Opção 2: Com Backend Python (Avançado)

Use esta opção se quiser funcionalidades extras como log de contatos.

### Pré-requisitos:
- Python 3.7+ instalado
- pip (gerenciador de pacotes Python)

### Passos:

#### 1. Instalar Dependências
```bash
# Navegue até a pasta backend
cd backend

# Instale as dependências
pip install -r requirements.txt
```

#### 2. Configurar Variáveis (Opcional)
Crie um arquivo `.env` na pasta `backend`:
```env
# Email configuration (opcional)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USER=seu-email@gmail.com
EMAIL_PASS=sua-senha-app
ADMIN_EMAIL=admin@hcespetos.com

# Server configuration
PORT=5000
DEBUG=True
```

#### 3. Executar o Backend
```bash
# Na pasta backend
python app.py
```

O servidor rodará em: `http://localhost:5000`

#### 4. Abrir o Frontend
Abra o arquivo `frontend/index.html` no navegador.

---

## 📁 Estrutura de Arquivos Detalhada

```
hc-espetos/
├── 📁 frontend/                 # Interface do usuário
│   ├── 📄 index.html           # ← ARQUIVO PRINCIPAL (abrir no navegador)
│   ├── 📁 css/
│   │   └── 📄 style.css        # Estilos do site
│   ├── 📁 js/
│   │   └── 📄 script.js        # Funcionalidades JavaScript
│   └── 📁 img/                 # Todas as imagens
│       ├── 🖼️ logo.png         # Logo da empresa
│       ├── 🖼️ hero-bg.jpg      # Fundo do banner
│       ├── 🖼️ espeto1.jpg      # Espeto de carne
│       ├── 🖼️ espeto2.jpg      # Espeto de frango
│       ├── 🖼️ espeto3.jpg      # Espeto de linguiça
│       ├── 🖼️ espeto4.jpg      # Espeto misto
│       ├── 🖼️ kit1.jpg         # Kit família
│       ├── 🖼️ kit2.jpg         # Kit amigos
│       ├── 🖼️ kit3.jpg         # Kit premium
│       └── 🖼️ sobre.jpg        # Imagem sobre nós
├── 📁 backend/                  # Servidor Python (opcional)
│   ├── 📄 app.py               # Aplicação Flask
│   └── 📄 requirements.txt     # Dependências Python
├── 📄 README.md                # Documentação principal
└── 📄 INSTALACAO.md            # Este arquivo
```

---

## 🔧 Personalizar o Site

### 1. Alterar Informações da Empresa
Edite o arquivo `frontend/index.html`:

```html
<!-- Alterar título da empresa -->
<h1 class=\"hero-title\">SEU NOME AQUI</h1>

<!-- Alterar subtítulo -->
<p class=\"hero-subtitle\">Sua mensagem aqui</p>
```

### 2. Alterar Número do WhatsApp
Edite o arquivo `frontend/js/script.js`:

```javascript
// Linha ~65 (aproximadamente)
const whatsappNumber = '5521996310471'; // ← ALTERE AQUI
```

### 3. Alterar Produtos e Preços
Edite no arquivo `frontend/index.html`:

```html
<!-- Seção Cardápio -->
<h3 class=\"card-title\">Nome do Produto</h3>
<p class=\"card-description\">Descrição do produto</p>
<div class=\"card-price\">R$ 00,00</div>
```

### 4. Substituir Logo
- Substitua o arquivo `frontend/img/logo.png`
- Mantenha o mesmo nome ou altere no HTML

### 5. Substituir Imagens
- Substitua qualquer imagem na pasta `frontend/img/`
- Mantenha os mesmos nomes ou altere no HTML

---

## 🌐 Publicar na Internet

### Opção 1: Netlify (Grátis)
1. Acesse [netlify.com](https://netlify.com)
2. Arraste a pasta `frontend` para o site
3. Pronto! Seu site estará online

### Opção 2: GitHub Pages (Grátis)  
1. Crie um repositório no GitHub
2. Faça upload da pasta `frontend`
3. Ative GitHub Pages nas configurações

### Opção 3: Vercel (Grátis)
1. Acesse [vercel.com](https://vercel.com)
2. Conecte seu GitHub ou faça upload
3. Deploy automático

---

## 📱 WhatsApp Business

O site está configurado para:
- ✅ Enviar mensagens automáticas
- ✅ Incluir dados do formulário
- ✅ Criar pedidos automáticos
- ✅ Funcionar em mobile e desktop

### Formato das Mensagens:
```
Olá! Gostaria de fazer um pedido:

*Nome:* João Silva
*Telefone:* (21) 99999-9999
*Mensagem:* Gostaria de 10 espetos de carne
```

---

## ❓ Suporte

### Problemas Comuns:

**Imagens não carregam:**
- Verifique se os arquivos estão na pasta `img/`
- Confira os nomes dos arquivos

**WhatsApp não funciona:**
- Verifique o número no arquivo `script.js`
- Teste em dispositivo móvel

**Site não abre:**
- Verifique se abriu o arquivo `index.html`
- Teste em navegador diferente

---

## 🚀 Próximos Passos

1. **Personalize** com suas informações
2. **Teste** todas as funcionalidades  
3. **Publique** na internet
4. **Compartilhe** com seus clientes
5. **Monitore** os pedidos pelo WhatsApp

**Sucesso com seu novo site!** 🔥"