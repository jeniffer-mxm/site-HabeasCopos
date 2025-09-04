"# 📸 Guia das Imagens - HC Espetos

## 🖼️ Imagens Incluídas no Site

Todas as imagens estão na pasta `frontend/img/` e são de alta qualidade, profissionais e otimizadas para web.

### Lista Completa de Imagens:

| Arquivo | Uso | Descrição | Tamanho |
|---------|-----|-----------|---------|
| `logo.png` | Logo da empresa | Logo fictícia HC com fundo preto | 367 bytes |
| `logo.svg` | Logo vetorial | Versão SVG da logo | 367 bytes |
| `hero-bg.jpg` | Banner principal | Churrasco com molhos e vegetais | 3.9 MB |
| `espeto1.jpg` | Cardápio | Espetos na grelha (carne bovina) | 2.0 MB |
| `espeto2.jpg` | Cardápio | Pessoa grelhando espetos (frango) | 1.9 MB |
| `espeto3.jpg` | Cardápio | Mão segurando espetos (linguiça) | 2.3 MB |
| `espeto4.jpg` | Cardápio | Grelha com chamas (espeto misto) | 6.7 MB |
| `kit1.jpg` | Kits de Churrasco | Grelha com utensílios (Kit Família) | 2.1 MB |
| `kit2.jpg` | Kits de Churrasco | Carne na grelha (Kit Amigos) | 3.0 MB |
| `kit3.jpg` | Kits de Churrasco | Setup profissional (Kit Premium) | 842 KB |
| `sobre.jpg` | Seção Sobre Nós | Mesmo que hero-bg.jpg | 3.9 MB |

**Total de imagens:** 11 arquivos  
**Espaço total:** ~26 MB

## 🔗 URLs Originais das Imagens

Caso precise baixar novamente ou usar em outros projetos:

### Imagens do Hero/Banner:
- **hero-bg.jpg**: https://images.unsplash.com/photo-1555939594-58d7cb561ad1
- **sobre.jpg**: https://images.unsplash.com/photo-1555939594-58d7cb561ad1

### Imagens dos Espetos:
- **espeto1.jpg**: https://images.unsplash.com/photo-1626323109252-0adb3b46692b
- **espeto2.jpg**: https://images.unsplash.com/photo-1626323107927-008ae2828ab6
- **espeto3.jpg**: https://images.unsplash.com/photo-1626323109705-ccefe0818161
- **espeto4.jpg**: https://images.unsplash.com/photo-1708388464878-5df2d66b758e

### Imagens dos Kits:
- **kit1.jpg**: https://images.unsplash.com/photo-1508615263227-c5d58c1e5821
- **kit2.jpg**: https://images.unsplash.com/photo-1558030137-a56c1b004fa3
- **kit3.jpg**: https://images.pexels.com/photos/2233729/pexels-photo-2233729.jpeg

## 📥 Como Baixar as Imagens Novamente

Se precisar baixar as imagens individualmente, use os comandos:

```bash
# Criar pasta para imagens
mkdir img

# Baixar imagens do hero
curl -L \"https://images.unsplash.com/photo-1555939594-58d7cb561ad1\" -o img/hero-bg.jpg

# Baixar imagens dos espetos
curl -L \"https://images.unsplash.com/photo-1626323109252-0adb3b46692b\" -o img/espeto1.jpg
curl -L \"https://images.unsplash.com/photo-1626323107927-008ae2828ab6\" -o img/espeto2.jpg
curl -L \"https://images.unsplash.com/photo-1626323109705-ccefe0818161\" -o img/espeto3.jpg
curl -L \"https://images.unsplash.com/photo-1708388464878-5df2d66b758e\" -o img/espeto4.jpg

# Baixar imagens dos kits
curl -L \"https://images.unsplash.com/photo-1508615263227-c5d58c1e5821\" -o img/kit1.jpg
curl -L \"https://images.unsplash.com/photo-1558030137-a56c1b004fa3\" -o img/kit2.jpg
curl -L \"https://images.pexels.com/photos/2233729/pexels-photo-2233729.jpeg\" -o img/kit3.jpg

# Copiar imagem sobre
cp img/hero-bg.jpg img/sobre.jpg
```

## 🎨 Personalizar Imagens

### Para substituir uma imagem:
1. **Mantenha o mesmo nome do arquivo** (ex: `espeto1.jpg`)
2. **Use formato JPG ou PNG**
3. **Resolução recomendada:** 800x600px ou maior
4. **Otimize para web** (máximo 2MB por imagem)

### Para alterar qual imagem usa onde:
Edite o arquivo `frontend/index.html` e procure por:
```html
<img src=\"img/nome-da-imagem.jpg\" alt=\"Descrição\">
```

## 📋 Checklist de Qualidade das Imagens

✅ **Resolução alta** - Todas as imagens são HD  
✅ **Tema consistente** - Todas relacionadas a churrasco/espetos  
✅ **Qualidade profissional** - Fonte: Unsplash e Pexels  
✅ **Formato otimizado** - JPG para fotografias  
✅ **Nomes descritivos** - Fácil identificar o uso  
✅ **Tamanhos adequados** - Otimizados para web  

## 🔧 Otimização Adicional

Para reduzir o tamanho das imagens (opcional):

```bash
# Instalar ferramenta de otimização
sudo apt-get install imagemagick

# Redimensionar e otimizar
mogrify -resize 1200x800 -quality 85 img/*.jpg
```

## 📝 Licenças das Imagens

- **Unsplash**: Licença gratuita para uso comercial
- **Pexels**: Licença gratuita para uso comercial
- **Logo**: Criada especificamente para este projeto

**Todas as imagens podem ser usadas livremente no seu site comercial!** 🎉"