
document.querySelectorAll('.all').forEach(input => {
  input.addEventListener('focus', () => {
    input.style.boxShadow = '0 0 8px rgba(212, 163, 115, 0.4)';
  });
  input.addEventListener('blur', () => {
    input.style.boxShadow = 'inset 3px 3px 6px #e7dac7, inset -2px -2px 5px #ffffff';
  });
});
