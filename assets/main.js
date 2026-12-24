// Menu mobile
(function(){
  var b=document.querySelector('.menu-btn'),n=document.querySelector('nav.main');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Chiudi il menu':'Apri il menu')})}
  document.querySelectorAll('nav.main .sub-btn').forEach(function(s){var li=s.parentNode;
    s.addEventListener('click',function(e){e.stopPropagation();var o=li.classList.toggle('open');s.setAttribute('aria-expanded',o)});
    document.addEventListener('click',function(e){if(!li.contains(e.target)&&li.classList.contains('open')){li.classList.remove('open');s.setAttribute('aria-expanded','false')}});
    li.addEventListener('keydown',function(e){if(e.key==='Escape'){li.classList.remove('open');s.setAttribute('aria-expanded','false');s.focus()}});
  });
})();
// Consenso cookie (Linee guida Garante 10/6/2021): nulla di non tecnico si carica senza consenso
(function(){
  var C=window.CV_CONSENT;if(!C)return;
  var K='cvConsent',MESI6=182*864e5,b=document.getElementById('cb'),scelta=null;
  try{var v=JSON.parse(localStorage.getItem(K)||'null');if(v&&v.cats===C.cats&&Date.now()-v.ts<MESI6)scelta=v}catch(e){}
  window.CV_SCELTA=scelta;
  function caricaGA(){
    if(!C.ga4||window.gtag)return;
    window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
    var m=scelta&&scelta.mkt?'granted':'denied';
    gtag('consent','default',{analytics_storage:'granted',ad_storage:m,ad_user_data:m,ad_personalization:m});
    gtag('js',new Date());gtag('config',C.ga4);
    var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(C.ga4);document.head.appendChild(s);
  }
  function caricaPixel(){
    if(!C.px||window.fbq)return;
    var n=window.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};
    if(!window._fbq)window._fbq=n;n.push=n;n.loaded=true;n.version='2.0';n.queue=[];
    var s=document.createElement('script');s.async=true;s.src='https://connect.facebook.net/it_IT/fbevents.js';document.head.appendChild(s);
    fbq('init',C.px);fbq('track','PageView');
  }
  function applica(){if(!scelta)return;if(scelta.stat)caricaGA();if(scelta.mkt)caricaPixel()}
  function cancellaCookie(){
    document.cookie.split(';').forEach(function(c){
      var n=c.split('=')[0].trim();if(!/^(_ga|_gid|_gat|_fbp|_fbc)/.test(n))return;
      var h=location.hostname.split('.');
      for(var i=0;i<h.length;i++){var d=h.slice(i).join('.');
        document.cookie=n+'=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/;domain=.'+d;document.cookie=n+'=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/'}
    });
  }
  function salva(stat,mkt){
    var prima=scelta;scelta={stat:!!stat,mkt:!!mkt,cats:C.cats,ts:Date.now()};
    try{localStorage.setItem(K,JSON.stringify(scelta))}catch(e){}
    b.hidden=true;document.dispatchEvent(new Event('cv:consenso'));
    if(prima&&((prima.stat&&!stat)||(prima.mkt&&!mkt))){cancellaCookie();location.reload();return}
    applica();
  }
  function mostra(pers){
    var f=b.querySelector('.cb-pref');f.hidden=!pers;
    b.querySelector('[data-cb="personalizza"]').hidden=!!pers;b.querySelector('[data-cb="salva"]').hidden=!pers;
    if(scelta){var s=f.elements.stat,m=f.elements.mkt;if(s)s.checked=scelta.stat;if(m)m.checked=scelta.mkt}
    b.hidden=false;
  }
  if(!b)return;
  b.addEventListener('click',function(e){
    var a=e.target.closest('[data-cb]');if(!a)return;var f=b.querySelector('.cb-pref');
    switch(a.getAttribute('data-cb')){
      case 'accetta':salva(C.cats.indexOf('s')>-1,C.cats.indexOf('m')>-1);break;
      case 'rifiuta':salva(false,false);break;
      case 'personalizza':mostra(true);break;
      case 'salva':salva(f.elements.stat&&f.elements.stat.checked,f.elements.mkt&&f.elements.mkt.checked);break;
    }
  });
  document.addEventListener('click',function(e){if(e.target.closest('[data-cookie-prefs]')){e.preventDefault();mostra(true)}});
  if(scelta)applica();else mostra(false);
  // Eventi di contatto (solo se il visitatore ha accettato)
  document.addEventListener('click',function(e){
    var a=e.target.closest('a[href^="tel:"],a[href*="wa.me/"],a[href^="mailto:"]');if(!a)return;
    var h=a.getAttribute('href'),ev=h.indexOf('tel:')===0?'click_chiama':(h.indexOf('mailto:')===0?'click_email':'click_whatsapp');
    if(window.gtag)gtag('event',ev,{link_url:h,page_path:location.pathname});
    if(window.fbq)fbq('track','Contact');
  });
  document.querySelectorAll('form.lead').forEach(function(f){f.addEventListener('submit',function(){
    if(!f.checkValidity())return;
    if(window.gtag)gtag('event','generate_lead',{form:'richiesta_sopralluogo',comune:(f.elements.comune||{}).value||''});
    if(window.fbq)fbq('track','Lead');
  })});
})();

// Modulo sopralluogo: compone il messaggio e lo apre su WhatsApp (oppure email)
(function(){
  var WA='393278804426',MAIL='ceravoloinfissi@gmail.com';
  function build(f){
    var g=function(n){var e=f.elements[n];return e?String(e.value||'').trim():''};
    var t='Buongiorno, vorrei un sopralluogo gratuito.\n'+
      'Nome: '+g('nome')+'\nTelefono: '+g('telefono')+'\nComune: '+g('comune')+
      '\nIntervento: '+g('intervento')+(g('messaggio')?'\nNote: '+g('messaggio'):'');
    return t;
  }
  document.querySelectorAll('form.lead').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      if(!f.reportValidity())return;
      window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(build(f)),'_blank','noopener');
    });
    var m=f.querySelector('[data-mail]');
    if(m)m.addEventListener('click',function(e){
      e.preventDefault();
      if(!f.reportValidity())return;
      location.href='mailto:'+MAIL+'?subject='+encodeURIComponent('Richiesta sopralluogo gratuito')+'&body='+encodeURIComponent(build(f));
    });
  });
})();

// Fumetto WhatsApp: compare dopo qualche secondo, si chiude con la X
(function(){
  var p=document.getElementById('wa-pop');if(!p)return;
  var k='waPopChiuso',chiuso=false;
  try{chiuso=sessionStorage.getItem(k)==='1'}catch(e){}
  function apri(){if(!chiuso)setTimeout(function(){var cb=document.getElementById('cb');if(cb&&!cb.hidden)return;p.hidden=false},4000)}
  var cb=document.getElementById('cb');
  if(cb&&!window.CV_SCELTA)document.addEventListener('cv:consenso',apri,{once:true});else apri();
  p.querySelector('.wa-x').addEventListener('click',function(){p.hidden=true;try{sessionStorage.setItem(k,'1')}catch(e){}});
})();

// Footer a tendina su cellulare
(function(){document.querySelectorAll('footer.site .ftog').forEach(function(b){b.addEventListener('click',function(){if(window.matchMedia('(min-width:761px)').matches)return;var c=b.closest('.fcol'),o=c.classList.toggle('open');b.setAttribute('aria-expanded',o)})})})();
