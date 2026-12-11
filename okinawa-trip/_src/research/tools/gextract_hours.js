(function(){var root=document.querySelector('#QA0Szd')||document.body;var lines=root.innerText.split('\n').map(function(x){return x.trim();}).filter(Boolean);
var R=/(\d{1,2}:\d{2})|\u55b6\u696d|\u5b9a\u4f11|\u7d42\u65e5|\u4e88\u7d04|Prices|\u00a5/;
var out=[];for(var k=0;k<lines.length;k++){if(R.test(lines[k])&&lines[k].length<70){out.push(lines[k]+(lines[k+1]&&R.test(lines[k+1])&&lines[k+1].length<50?' | '+lines[k+1]:''));}}
var rating='';for(var k2=0;k2<Math.min(lines.length,80);k2++){if(/^[0-9]\.[0-9]$/.test(lines[k2])){rating=lines[k2];break;}}
var rev='';for(var k3=0;k3<Math.min(lines.length,80);k3++){if(/^[0-9,]+\s/.test(lines[k3])&&/^[0-9,]+\s[^\d]/.test(lines[k3])&&lines[k3].length<24){rev=lines[k3];break;}}
return JSON.stringify({h1:(document.querySelector('h1')||{}).textContent,rating:rating,rev:rev,n:lines.length,lines:out.slice(0,16)});})()