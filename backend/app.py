

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure email settings (you can set these in environment variables)
EMAIL_HOST = os.environ.get('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.environ.get('EMAIL_PORT', 587))
EMAIL_USER = os.environ.get('EMAIL_USER', '')
EMAIL_PASS = os.environ.get('EMAIL_PASS', '')
ADMIN_EMAIL = os.environ.get('ADMIN_EMAIL', 'admin@hcespetos.com')

@app.route('/')
def home():
    return jsonify({
        'message': 'HC Espetos API está funcionando!',
        'status': 'online',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/contact', methods=['POST'])
def contact():
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or not all(k in data for k in ('nome', 'telefone', 'mensagem')):
            return jsonify({
                'success': False,
                'message': 'Campos obrigatórios: nome, telefone, mensagem'
            }), 400
        
        nome = data['nome']
        telefone = data['telefone']
        mensagem = data['mensagem']
        
        # Log the contact for admin purposes
        contact_log = {
            'timestamp': datetime.now().isoformat(),
            'nome': nome,
            'telefone': telefone,
            'mensagem': mensagem
        }
        
        # In a real application, you would save this to a database
        print(f"Novo contato recebido: {contact_log}")
        
        # If email is configured, send notification
        if EMAIL_USER and EMAIL_PASS:
            try:
                send_email_notification(nome, telefone, mensagem)
            except Exception as e:
                print(f"Erro ao enviar email: {e}")
        
        return jsonify({
            'success': True,
            'message': 'Mensagem recebida com sucesso! Entraremos em contato em breve.',
            'whatsapp_redirect': True
        })
        
    except Exception as e:
        print(f"Erro no endpoint de contato: {e}")
        return jsonify({
            'success': False,
            'message': 'Erro interno do servidor'
        }), 500

@app.route('/api/order', methods=['POST'])
def order():
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or not all(k in data for k in ('tipo', 'produto', 'preco')):
            return jsonify({
                'success': False,
                'message': 'Campos obrigatórios: tipo, produto, preco'
            }), 400
        
        tipo = data['tipo']  # 'espeto' ou 'kit'
        produto = data['produto']
        preco = data['preco']
        nome = data.get('nome', '')
        telefone = data.get('telefone', '')
        
        # Log the order
        order_log = {
            'timestamp': datetime.now().isoformat(),
            'tipo': tipo,
            'produto': produto,
            'preco': preco,
            'nome': nome,
            'telefone': telefone
        }
        
        print(f"Novo pedido recebido: {order_log}")
        
        return jsonify({
            'success': True,
            'message': 'Pedido registrado com sucesso!',
            'order_id': f"HC{datetime.now().strftime('%Y%m%d%H%M%S')}",
            'whatsapp_redirect': True
        })
        
    except Exception as e:
        print(f"Erro no endpoint de pedido: {e}")
        return jsonify({
            'success': False,
            'message': 'Erro interno do servidor'
        }), 500

def send_email_notification(nome, telefone, mensagem):
    """Send email notification to admin"""
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_USER
        msg['To'] = ADMIN_EMAIL
        msg['Subject'] = f"Novo Contato - HC Espetos: {nome}"
        
        body = f"""
        Novo contato recebido no site HC Espetos:
        
        Nome: {nome}
        Telefone: {telefone}
        Mensagem: {mensagem}
        
        Data/Hora: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)
        server.quit()
        
        print("Email de notificação enviado com sucesso!")
        
    except Exception as e:
        print(f"Erro ao enviar email: {e}")
        raise

@app.route('/api/cardapio', methods=['GET'])
def cardapio():
    """Return menu items"""
    cardapio_items = [
        {
            'id': 1,
            'nome': 'Espeto de Carne Bovina',
            'descricao': 'Cubos suculentos de carne bovina temperada',
            'preco': 15.90,
            'imagem': 'espeto1.jpg'
        },
        {
            'id': 2,
            'nome': 'Espeto de Frango',
            'descricao': 'Pedaços de frango marinado no tempero especial',
            'preco': 12.90,
            'imagem': 'espeto2.jpg'
        },
        {
            'id': 3,
            'nome': 'Espeto de Linguiça',
            'descricao': 'Linguiça artesanal defumada em fatias',
            'preco': 13.90,
            'imagem': 'espeto3.jpg'
        },
        {
            'id': 4,
            'nome': 'Espeto Misto',
            'descricao': 'Combinação de carne, frango e linguiça',
            'preco': 17.90,
            'imagem': 'espeto4.jpg'
        }
    ]
    
    return jsonify({
        'success': True,
        'cardapio': cardapio_items
    })

@app.route('/api/kits', methods=['GET'])
def kits():
    """Return kit options"""
    kits_items = [
        {
            'id': 1,
            'nome': 'Kit Família',
            'descricao': 'Perfeito para 4-6 pessoas',
            'preco': 89.90,
            'itens': [
                '8 Espetos de Carne',
                '6 Espetos de Frango', 
                '4 Espetos de Linguiça',
                'Carvão Incluso'
            ],
            'imagem': 'kit1.jpg'
        },
        {
            'id': 2,
            'nome': 'Kit Amigos',
            'descricao': 'Ideal para 8-10 pessoas',
            'preco': 149.90,
            'itens': [
                '12 Espetos de Carne',
                '10 Espetos de Frango',
                '8 Espetos de Linguiça', 
                'Carvão + Acendedor'
            ],
            'imagem': 'kit2.jpg'
        },
        {
            'id': 3,
            'nome': 'Kit Premium',
            'descricao': 'Para grandes eventos - 15+ pessoas',
            'preco': 249.90,
            'itens': [
                '20 Espetos de Carne Premium',
                '15 Espetos de Frango',
                '12 Espetos de Linguiça',
                'Carvão Premium + Acessórios'
            ],
            'imagem': 'kit3.jpg',
            'premium': True
        }
    ]
    
    return jsonify({
        'success': True,
        'kits': kits_items
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)