"# HC Espetos & Kits de Churrasco

Site moderno e responsivo para empresa de espetos congelados e kits de churrasco.

## 🏗️ Estrutura do Projeto

```
hc-espetos/
├── frontend/           # Interface do usuário (HTML, CSS, JS)
│   ├── index.html     # Página principal
│   ├── css/
│   │   └── style.css  # Estilos principais
│   ├── js/
│   │   └── script.js  # Funcionalidades JavaScript
│   └── img/           # Imagens do site
│       ├── logo.png   # Logo da empresa
│       ├── hero-bg.jpg # Imagem de fundo do banner
│       ├── espeto1.jpg # Espeto de carne
│       ├── espeto2.jpg # Espeto de frango
│       ├── espeto3.jpg # Espeto de linguiça
│       ├── espeto4.jpg # Espeto misto
│       ├── kit1.jpg   # Kit família
│       ├── kit2.jpg   # Kit amigos
│       ├── kit3.jpg   # Kit premium
│       └── sobre.jpg  # Imagem sobre nós
├── backend/           # Servidor Python (Flask)
│   ├── app.py        # Aplicação principal
│   └── requirements.txt # Dependências Python
└── README.md         # Este arquivo
```

## 🎨 Design

- **Cores principais:** Laranja (#ff8a00), Preto (#000000), Branco (#ffffff)
- **Fundo:** Preto com gradientes sutis
- **Navbar:** Grafite escuro com transparência
- **Destaques:** Laranja iluminado com efeito glow
- **Tipografia:** Poppins (Google Fonts)

## 📱 Funcionalidades

### Frontend
- ✅ Design responsivo (mobile, tablet, desktop)
- ✅ Navegação suave entre seções
- ✅ Formulário de contato integrado com WhatsApp
- ✅ Cards de produtos interativos
- ✅ Botões de pedido direto pelo WhatsApp
- ✅ Animações e efeitos visuais
- ✅ Menu mobile hamburger

### Backend (Opcional)
- ✅ API REST com Flask
- ✅ Endpoint de contato
- ✅ Endpoint de pedidos
- ✅ Log de contatos e pedidos
- ✅ Integração com email (configurável)

## 🚀 Como Executar

### Apenas Frontend (HTML + CSS + JS)
1. Abra o arquivo `frontend/index.html` diretamente no seu navegador
2. Ou use um servidor local:
```bash
cd frontend
python -m http.server 8080
# Acesse http://localhost:8080
```

### Com Backend Python (Flask)
1. Instale as dependências:
```bash
cd backend
pip install -r requirements.txt
```

2. Execute o servidor:
```bash
python app.py
```

3. Abra o frontend e configure para usar a API (opcional)

## 📞 Integração WhatsApp

O site está configurado para enviar mensagens para o WhatsApp número: **+55 21 99631-0471**

### Como funciona:
- Formulário de contato envia dados via WhatsApp
- Botões de produtos criam mensagens automáticas
- Botões de kits incluem detalhes dos produtos

## 🛠️ Personalização

### Alterar Número do WhatsApp
Edite o arquivo `frontend/js/script.js` e altere:
```javascript
const whatsappNumber = '5521996310471'; // Seu número aqui
```

### Alterar Cores
Edite o arquivo `frontend/css/style.css` e procure por:
```css
/* Cor laranja principal */
#ff8a00

/* Cor laranja clara */  
#ffb347
```

### Substituir Logo
Substitua o arquivo `frontend/img/logo.png` pela sua logo

### Alterar Produtos/Preços
Edite diretamente no arquivo `frontend/index.html` nas seções:
- `#cardapio` - para espetos
- `#kits` - para kits de churrasco

## 📸 Imagens Incluídas

Todas as imagens estão na pasta `frontend/img/`:

- **hero-bg.jpg** - Fundo do banner principal
- **espeto1.jpg** - Espeto de carne bovina
- **espeto2.jpg** - Espeto de frango  
- **espeto3.jpg** - Espeto de linguiça
- **espeto4.jpg** - Espeto misto
- **kit1.jpg** - Kit família
- **kit2.jpg** - Kit amigos
- **kit3.jpg** - Kit premium
- **sobre.jpg** - Imagem seção sobre nós
- **logo.png** - Logo da empresa (fictícia)

## 🌐 Funcionalidades Web

- ✅ Site totalmente responsivo
- ✅ Navegação por ancoragem (#inicio, #cardapio, etc.)
- ✅ Formulário funcional
- ✅ Integração WhatsApp Business
- ✅ Efeitos de scroll e animações
- ✅ Menu mobile
- ✅ SEO friendly

## 📝 Desenvolvido por

**Jeniffer Maximo | Dev**
- Todos os direitos reservados
- Site criado com HTML5, CSS3, JavaScript e Python

---

### 💡 Dicas de Uso

1. **Para usar em produção:** Hospede os arquivos da pasta `frontend` em qualquer servidor web
2. **Para desenvolvimento:** Use o servidor local Python ou qualquer servidor de desenvolvimento
3. **Para customizar:** Edite os arquivos HTML, CSS e JS conforme necessário
4. **Para integrar backend:** Configure as variáveis de ambiente no arquivo `.env`

**O site está pronto para uso!** 🔥"# site-HabeasCopos
