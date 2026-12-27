let count = 0;
for (const id of ['add', 'add2']) {
  document.getElementById(id).addEventListener('click', () => {
    document.getElementById('cart').textContent = 'Cart (' + (++count) + ')';
  });
}
