// Petite animation pour les inputs
document.addEventListener('DOMContentLoaded', () => {
    const inputs = document.querySelectorAll('.field-wrapper input');

    inputs.forEach(input => {
        input.addEventListener('focus', () => {
            input.style.backgroundColor = 'rgba(155, 89, 182, 0.05)';
        });
        input.addEventListener('blur', () => {
            input.style.backgroundColor = '';
        });
    });
});
