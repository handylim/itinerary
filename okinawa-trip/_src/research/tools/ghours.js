new Promise(function(res){function t(sel){var e=document.querySelector(sel);return e?e.textContent.trim():'';}
function done(){var labels=Array.from(document.querySelectorAll('[aria-label]')).map(function(e){return e.getAttribute('aria-label');}).filter(function(s){return /Monday|Tuesday|月曜|火曜|Mon |Tue /.test(s);});
var oh=document.querySelector('[data-item-id="oh"]');res(JSON.stringify({h1:t('h1'),labels:labels.slice(0,1).join(' ').slice(0,900),txt:oh?oh.innerText.replace(/\s+/g,' ').trim().slice(0,700):''}));}
function go(){var oh=document.querySelector('[data-item-id="oh"]');if(oh){oh.click();setTimeout(done,3000);}else done();}
setTimeout(go,2500);})