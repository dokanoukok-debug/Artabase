// PROJET_DJANGO/projet_hn/mini_babelio/static/mini_babelio/js/base.js

window.onload = function() {
  let button = document.getElementById('haut_de_page');
  window.scrollY ? button.classList.remove('d-none') : button.classList.add('d-none');
  document.addEventListener('scroll', function() {
    window.scrollY > 100 ? button.classList.remove('d-none') : button.classList.add('d-none');
  });
  button.addEventListener('click', function() {
    window.scrollTo(0, 0);
  });
}
