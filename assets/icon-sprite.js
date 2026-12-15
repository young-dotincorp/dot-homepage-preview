/* 아이콘 공통 부품을 문서 안에 넣기 (12/16)
   왜: 아이콘은 <use href="assets/icons.svg#i-…"> 로 바깥 파일을 가리킨다. 일부 브라우저 · 앱 안 브라우저 · 보안 설정에서는
   바깥 SVG 를 가리키는 <use> 가 그려지지 않아(특히 화면이 바뀔 때 새로 생기는 멈춤/재생 · 올리기 아이콘) 빈 동그라미만 보였다.
   업계 방식: svg4everybody · GitHub Primer · GOV.UK — 스프라이트를 한 번 불러와 문서 안에 숨겨 두고 <use> 를 #i-… 로 바꾼다.
   같은 문서 안을 가리키는 <use> 는 모든 브라우저가 그린다. 나중에 생기는 아이콘(React 상태 변화)은 MutationObserver 로 바로 바꾼다.
   불러오기에 실패하면 아무것도 바꾸지 않는다(원래 방식 그대로). */
(function () {
  var RE = /(?:^|\/)icons\.svg(?:\?[^#]*)?#(i-[\w-]+)$/;
  var loaded = false, sprite = null;
  function hrefOf(u) { return u.getAttribute('href') || u.getAttribute('xlink:href') || ''; }
  function fix(root) {
    if (!loaded) return;
    var list = root.querySelectorAll ? root.querySelectorAll('use') : [];
    if (root.tagName && root.tagName.toLowerCase() === 'use') list = [root];
    for (var i = 0; i < list.length; i++) {
      var u = list[i], m = hrefOf(u).match(RE);
      if (m && sprite.querySelector('#' + m[1])) { u.setAttribute('href', '#' + m[1]); u.removeAttribute('xlink:href'); }
    }
  }
  function start() {
    var first = null, uses = document.getElementsByTagName('use');
    for (var i = 0; i < uses.length; i++) { if (RE.test(hrefOf(uses[i]))) { first = uses[i]; break; } }
    var url = first ? hrefOf(first).split('#')[0] : (document.querySelector('script[src*="icon-sprite.js"]') || {}).src;
    if (!url) return;
    if (!first) url = url.replace(/icon-sprite\.js.*$/, 'icons.svg?v=1209a');
    fetch(url, { credentials: 'same-origin' }).then(function (r) { if (!r.ok) throw 0; return r.text(); }).then(function (t) {
      if (t.indexOf('<symbol') < 0) return;
      sprite = document.createElement('div');
      sprite.setAttribute('aria-hidden', 'true');
      sprite.style.cssText = 'position:absolute;width:0;height:0;overflow:hidden';
      sprite.innerHTML = t;
      document.body.insertBefore(sprite, document.body.firstChild);
      loaded = true;
      fix(document);
      new MutationObserver(function (ms) {
        for (var i = 0; i < ms.length; i++) {
          var m = ms[i];
          if (m.type === 'attributes') fix(m.target);
          else for (var j = 0; j < m.addedNodes.length; j++) if (m.addedNodes[j].nodeType === 1) fix(m.addedNodes[j]);
        }
      }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['href', 'xlink:href'] });
    }).catch(function () {});
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
