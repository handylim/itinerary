(function(){function t(sel){var e=document.querySelector(sel);return e?e.textContent.trim():'';}
var h1=t('h1');var addr=t('[data-item-id="address"]');var site=(document.querySelector('a[data-item-id="authority"]')||{}).href||'';
var oh=document.querySelector('[data-item-id="oh"]');var hours=oh?oh.innerText.replace(/\s+/g,' ').trim():'';
var phone=t('button[data-item-id^="phone:tel:"]');
var root=document.querySelector('#QA0Szd')||document.body;var lines=root.innerText.split('\n').map(function(x){return x.trim();}).filter(Boolean);
var rating='';for(var k=0;k<Math.min(lines.length,60);k++){if(/^[0-9]\.[0-9]$/.test(lines[k])){rating=lines[k];break;}}
var jp='';for(var k2=0;k2<Math.min(lines.length,80);k2++){if(/[\u3040-\u30ff\u3400-\u9fff]/.test(lines[k2])&&lines[k2].length<60&&lines[k2]!==addr){jp=lines[k2];break;}}
var first='';if(h1==='Results'||!h1){var as=document.querySelectorAll('a[href*="/maps/place/"]');for(var q=0;q<as.length;q++){if(!/Sponsored/i.test(as[q].textContent)){first=as[q].href;break;}}if(!first&&as[0])first=as[0].href;}
return JSON.stringify({first:first,url:location.href.split('?')[0],h1:h1,jp:jp,addr:addr,site:site,hours:hours,phone:phone,rating:rating,n:lines.length});})()
