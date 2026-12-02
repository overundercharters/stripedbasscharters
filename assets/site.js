// Shared page behaviour: footer year, solid header on scroll, reveal-on-scroll,
// and the GHL chat widget opened from our own "Ask" buttons (its bubble is hidden).
(function(){
  var yr=document.getElementById('yr');if(yr)yr.textContent=new Date().getFullYear();
  var h=document.getElementById('hdr');if(h){var s=function(){h.classList.toggle('solid',scrollY>40)};s();addEventListener('scroll',s,{passive:true})}
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});document.querySelectorAll('.rv').forEach(function(el){io.observe(el)})}else{document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')})}
  var hide=function(){var w=document.querySelector('chat-widget');var sr=w&&w.shadowRoot;if(!sr)return false;if(!sr.getElementById('ou-hide')){var st=document.createElement('style');st.id='ou-hide';st.textContent='.lc_text-widget--bubble,.lc_text-widget_prompt--msg-bubble,.lc_text-widget_prompt--prompt-close{display:none!important}';sr.appendChild(st)}return true};
  var t=setInterval(function(){if(hide())clearInterval(t)},300);setTimeout(function(){clearInterval(t)},40000);
  // Load the GHL chat widget only after the visitor interacts (or after 6s), so it doesn't slow the first view.
  var me=document.currentScript||document.querySelector('script[data-chat]');var chatId=me&&me.getAttribute('data-chat');var loaded=false;
  var load=function(){if(loaded||!chatId)return;loaded=true;var s=document.createElement('script');s.src='https://widgets.leadconnectorhq.com/loader.js';s.setAttribute('data-resources-url','https://widgets.leadconnectorhq.com/chat-widget/loader.js');s.setAttribute('data-widget-id',chatId);s.async=true;document.body.appendChild(s)};
  ['scroll','touchstart','mousemove','keydown'].forEach(function(ev){addEventListener(ev,load,{once:true,passive:true})});setTimeout(load,6000);
  var open=function(tries){var cw=window.leadConnector&&window.leadConnector.chatWidget;if(cw&&cw.openWidget){hide();cw.openWidget();return}if(tries>0)setTimeout(function(){open(tries-1)},300)};
  document.addEventListener('click',function(e){var a=e.target.closest('.js-ask');if(!a||!chatId)return;e.preventDefault();load();open(40)});
})();
