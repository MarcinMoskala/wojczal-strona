addEventListener('DOMContentLoaded', function () {
  var b = document.querySelector('.menu-b'), m = document.querySelector('.menu');
  if (b && m) {
    var ustaw = function (o) { m.classList.toggle('otwarte', o); b.setAttribute('aria-expanded', o); };
    b.addEventListener('click', function () { ustaw(!m.classList.contains('otwarte')); });
    m.addEventListener('click', function (e) { if (e.target.closest('a')) ustaw(false); });
    m.addEventListener('focusout', function (e) { if (e.relatedTarget && e.relatedTarget !== b && !m.contains(e.relatedTarget)) ustaw(false); });
    addEventListener('keydown', function (e) { if (e.key === 'Escape' && m.classList.contains('otwarte')) { ustaw(false); b.focus(); } });
  }
  // Projekt strony: formularz zapisu jeszcze nigdzie nie wysyła adresu.
  document.querySelectorAll('form.zapis').forEach(function (f) {
    f.querySelector('button').disabled = false;
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      f.querySelector('.info').textContent = 'To projekt strony. Zapisy na newsletter jeszcze nie działają.';
    });
  });
});
