(function () {
  function fallbackCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly', '');
    ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
    document.body.appendChild(ta); ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(ta);
    return ok;
  }
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).then(function () { return true; }, function () { return fallbackCopy(text); });
    }
    return Promise.resolve(fallbackCopy(text));
  }
  document.querySelectorAll('.copy').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var el = document.getElementById(btn.getAttribute('data-target'));
      var lbl = btn.querySelector('.lbl');
      copyText(el.textContent.replace(/\n$/, '') + '\n').then(function (ok) {
        lbl.textContent = ok ? 'Tersalin ✓' : 'Gagal, salin manual';
        btn.classList.toggle('done', ok);
        setTimeout(function () { lbl.textContent = 'Copy Code'; btn.classList.remove('done'); }, 2000);
      });
    });
  });
})();
