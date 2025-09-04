// Mobile Menu Toggle
const hamburger = document.querySelector('.hamburger');
const navMenu = document.querySelector('.nav-menu');

hamburger.addEventListener('click', () => {
    navMenu.classList.toggle('active');
    hamburger.classList.toggle('active');
});

// Close mobile menu when clicking on a link
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => {
        navMenu.classList.remove('active');
        hamburger.classList.remove('active');
    });
});

// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Scroll to contact function
function scrollToContact() {
    const contactSection = document.querySelector('#contato');
    contactSection.scrollIntoView({
        behavior: 'smooth',
        block: 'start'
    });
}

// Header background on scroll
window.addEventListener('scroll', () => {
    const header = document.querySelector('.header');
    if (window.scrollY > 100) {
        header.style.background = 'rgba(10, 10, 10, 0.98)';
    } else {
        header.style.background = 'rgba(20, 20, 20, 0.95)';
    }
});

// Contact form submission to WhatsApp
document.getElementById('contactForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const nome = document.getElementById('nome').value;
    const telefone = document.getElementById('telefone').value;
    const mensagem = document.getElementById('mensagem').value;
    
    if (!nome || !telefone || !mensagem) {
        alert('Por favor, preencha todos os campos!');
        return;
    }
    
    const whatsappNumber = '5521996310471';
    const text = `Olá! Gostaria de fazer um pedido:\
\
*Nome:* ${nome}\
*Telefone:* ${telefone}\
*Mensagem:* ${mensagem}`;
    const whatsappUrl = `https://wa.me/${whatsappNumber}?text=${encodeURIComponent(text)}`;
    
    window.open(whatsappUrl, '_blank');
    
    // Clear form
    document.getElementById('contactForm').reset();
});

// Card buttons click handlers
document.querySelectorAll('.card-button').forEach(button => {
    button.addEventListener('click', function() {
        const card = this.closest('.card');
        const title = card.querySelector('.card-title').textContent;
        const price = card.querySelector('.card-price').textContent;
        
        const whatsappNumber = '5521996310471';
        const text = `Olá! Gostaria de pedir:\
\
*Produto:* ${title}\
*Preço:* ${price}\
\
Por favor, me informe sobre disponibilidade e entrega.`;
        const whatsappUrl = `https://wa.me/${whatsappNumber}?text=${encodeURIComponent(text)}`;
        
        window.open(whatsappUrl, '_blank');
    });
});

// Kit buttons click handlers
document.querySelectorAll('.kit-button').forEach(button => {
    button.addEventListener('click', function() {
        const kit = this.closest('.kit-card');
        const title = kit.querySelector('.kit-title').textContent;
        const price = kit.querySelector('.kit-price').textContent;
        const items = Array.from(kit.querySelectorAll('.kit-items li')).map(li => li.textContent).join('\
');
        
        const whatsappNumber = '5521996310471';
        const text = `Olá! Gostaria de pedir o:\
\
*Kit:* ${title}\
*Preço:* ${price}\
\
*Inclui:*\
${items}\
\
Por favor, me informe sobre disponibilidade e entrega.`;
        const whatsappUrl = `https://wa.me/${whatsappNumber}?text=${encodeURIComponent(text)}`;
        
        window.open(whatsappUrl, '_blank');
    });
});

// Intersection Observer for animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe elements for animation
document.querySelectorAll('.card, .kit-card, .section-title').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(30px)';
    el.style.transition = 'all 0.6s ease';
    observer.observe(el);
});

// Add loading animation
window.addEventListener('load', () => {
    document.body.classList.add('loaded');
});

// Add parallax effect to hero
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const heroImg = document.querySelector('.hero-img');
    if (heroImg) {
        heroImg.style.transform = `translateY(${scrolled * 0.5}px)`;
    }
});

// Add hover effects to cards
document.querySelectorAll('.card, .kit-card').forEach(card => {
    card.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-10px) scale(1.02)';
    });
    
    card.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0) scale(1)';
    });
});

console.log('HC Espetos - Site carregado com sucesso!');