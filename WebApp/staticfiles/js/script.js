window.addEventListener('scroll', () => {
    const categories = document.querySelector('.categories');
    const popular = document.querySelector('.popular');
    const scrollPosition = window.scrollY + window.innerHeight;

    if (scrollPosition > categories.offsetTop + 200) {
        categories.style.opacity = '1';
        categories.style.transform = 'translateY(0)';
    }

    if (scrollPosition > popular.offsetTop + 200) {
        const products = document.querySelectorAll('.product-item');
        products.forEach((product, index) => {
            setTimeout(() => {
                product.style.opacity = '1';
                product.style.transform = 'translateY(0)';
            }, index * 100);
        });
    }
});

// Пример: кнопка "Добавить в корзину"
document.querySelectorAll('.cart-btn').forEach(button => {
    button.addEventListener('click', (e) => {
        e.target.style.background = '#2ecc71';
        setTimeout(() => {
            e.target.style.background = '#FF6B6B';
        }, 500);
    });
});
