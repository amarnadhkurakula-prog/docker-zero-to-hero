'use strict';
const plans = {
 prepaid:[
 {id:'p1',name:'Everyday',price:199,period:'28 days',data:'1.5 GB/day',valid:'28 days',desc:'For everyday chats and browsing',benefits:['Unlimited calls','100 SMS/day','4G & 5G access']},
 {id:'p2',name:'Power Plus',price:349,period:'28 days',data:'2.5 GB/day',valid:'28 days',desc:'More data for streaming and sharing',benefits:['Unlimited calls','100 SMS/day','5G access','Extra entertainment bundle'],featured:true},
 {id:'p3',name:'Long Weekend',price:799,period:'84 days',data:'2 GB/day',valid:'84 days',desc:'Stay connected for longer',benefits:['Unlimited calls','100 SMS/day','5G access','84-day validity']}],
 postpaid:[
 {id:'m1',name:'Essential',price:399,period:'month',data:'40 GB',valid:'Monthly',desc:'Simple monthly connectivity',benefits:['Unlimited calls','100 SMS/day','Data rollover']},
 {id:'m2',name:'Smart Family',price:699,period:'month',data:'100 GB',valid:'Monthly',desc:'Share more with your family',benefits:['Unlimited calls','2 family lines','Data rollover'],featured:true},
 {id:'m3',name:'Unlimited Life',price:999,period:'month',data:'150 GB',valid:'Monthly',desc:'Extra data for heavy usage',benefits:['Unlimited calls','3 family lines','Entertainment bundle']}],
 addon:[
 {id:'a1',name:'Quick Boost',price:29,period:'1 day',data:'2 GB',valid:'1 day',desc:'A small extra data boost',benefits:['Data only','Requires active base plan']},
 {id:'a2',name:'Stream Boost',price:79,period:'7 days',data:'10 GB',valid:'7 days',desc:'More room for your downloads',benefits:['Data only','Requires active base plan'],featured:true},
 {id:'a3',name:'Mega Boost',price:149,period:'30 days',data:'25 GB',valid:'30 days',desc:'Extra data for the whole month',benefits:['Data only','Requires active base plan']}]
};
const allPlans=Object.values(plans).flat();
const $=s=>document.querySelector(s);
const money=n=>'₹'+n.toLocaleString('en-IN');
let type='prepaid', selected=new Set(), speed=100, toastTimer;
function read(key,fallback){try{return JSON.parse(localStorage.getItem(key))??fallback}catch{return fallback}}
function save(key,val){try{localStorage.setItem(key,JSON.stringify(val))}catch{}}
let history=read('nova-history',[]); if(!Array.isArray(history)) history=[];
function notify(msg){$('#toast').textContent=msg;$('#toast').classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('#toast').classList.remove('show'),3200)}
function renderPlans(){
 let list=[...plans[type]], sort=$('#sort').value;
 if(sort==='low')list.sort((a,b)=>a.price-b.price);if(sort==='high')list.sort((a,b)=>b.price-a.price);
 $('#plan-grid').innerHTML=list.map(p=>`<article class="plan ${p.featured?'featured':''}"><div class="plan-top"><h3>${p.name}</h3>${p.featured?'<span class="pill">Popular pick</span>':''}</div><div class="price">${money(p.price)} <small>/ ${p.period}</small></div><p class="plan-desc">${p.desc}</p><div class="features"><div><b>${p.data}</b><small>Data</small></div><div><b>${p.valid}</b><small>Validity</small></div></div><ul>${p.benefits.map(b=>'<li>'+b+'</li>').join('')}</ul><button class="button" data-plan="${p.id}">${type==='postpaid'?'Select plan':'Recharge'}</button><label><input type="checkbox" data-compare="${p.id}" ${selected.has(p.id)?'checked':''}> Compare plan</label></article>`).join('');
 $('#compare-count').textContent=selected.size;$('#compare-open').disabled=selected.size<2;
}
document.querySelectorAll('[data-type]').forEach(b=>b.addEventListener('click',()=>{type=b.dataset.type;document.querySelectorAll('[data-type]').forEach(x=>{x.classList.toggle('active',x===b);x.setAttribute('aria-pressed',x===b)});renderPlans()}));
$('#sort').addEventListener('change',renderPlans);
$('#plan-grid').addEventListener('click',e=>{const b=e.target.closest('[data-plan]');if(b)recharge(allPlans.find(p=>p.id===b.dataset.plan))});
$('#plan-grid').addEventListener('change',e=>{const box=e.target.closest('[data-compare]');if(!box)return;if(box.checked&&selected.size>=3){box.checked=false;notify('Compare up to three plans at a time.');return}box.checked?selected.add(box.dataset.compare):selected.delete(box.dataset.compare);$('#compare-count').textContent=selected.size;$('#compare-open').disabled=selected.size<2});
const modal=$('#modal');
function openModal(title,body,wide=false){$('#modal-title').textContent=title;$('#modal-body').innerHTML=body;modal.classList.toggle('wide',wide);if(!modal.open)modal.showModal()}
$('#modal-close').addEventListener('click',()=>modal.close());
function record(action){history.unshift({action,date:new Date().toLocaleString()});history=history.slice(0,10);save('nova-history',history)}
function complete(action){record(action);modal.close();notify('Demo successful — '+action)}
const phoneField='<label>Mobile number<input name="phone" type="tel" placeholder="10-digit number" pattern="[0-9]{10}" maxlength="10" inputmode="numeric" required></label>';
function recharge(p){
 const initial=p||plans.prepaid[1];const isPostpaid=initial.id.startsWith('m');
 const choices=isPostpaid?plans.postpaid:[...plans.prepaid,...plans.addon];
 openModal(isPostpaid?'Select postpaid plan':'Quick recharge',`<p>Choose a sample plan. No payment will be processed.</p><form id="recharge-form" class="modal-form">${phoneField}<label>Plan<select name="plan">${choices.map(x=>`<option value="${x.id}" ${x.id===initial.id?'selected':''}>${x.name} · ${money(x.price)} · ${x.data}</option>`).join('')}</select></label><div class="summary-box">Total <strong id="recharge-total">${money(initial.price)}</strong></div><button class="button primary">Confirm demo ${isPostpaid?'selection':'recharge'}</button></form>`);
 const f=$('#recharge-form');f.elements.plan.addEventListener('change',()=>$('#recharge-total').textContent=money(allPlans.find(x=>x.id===f.elements.plan.value).price));f.addEventListener('submit',e=>{e.preventDefault();const x=allPlans.find(x=>x.id===f.elements.plan.value);complete((isPostpaid?'Plan selected: ':'Recharged ')+x.name+' · '+money(x.price))});
}
$('#compare-open').onclick=()=>{const chosen=allPlans.filter(p=>selected.has(p.id));const rows=[['Price','price'],['Data','data'],['Validity','valid'],['Benefits','benefits']];openModal('Compare selected plans',`<div class="compare-scroll"><table class="compare-table"><thead><tr><th>Feature</th>${chosen.map(p=>'<th>'+p.name+'</th>').join('')}</tr></thead><tbody>${rows.map(([label,k])=>'<tr><th>'+label+'</th>'+chosen.map(p=>'<td>'+ (k==='price'?money(p[k])+' / '+p.period:k==='benefits'?p[k].join('<br>'):p[k])+'</td>').join('')+'</tr>').join('')}</tbody></table></div><button class="button outline" id="clear-compare" style="margin-top:18px">Clear comparison</button>`,true);$('#clear-compare').onclick=()=>{selected.clear();renderPlans();modal.close()}};
function account(){openModal('My demo account',`<p>Sample profile · not linked to a real number.</p><div class="summary-box"><b>Sample daily plan</b><p>1.2 GB remaining today · 2 GB sample allowance</p></div><h3 class="history">Recent demo activity</h3><ul class="history" id="history"></ul><button class="button primary" id="account-recharge">Recharge</button>`);const ul=$('#history');if(history.length){history.forEach(h=>{const li=document.createElement('li');li.textContent=h.action+' — '+h.date;ul.append(li)})}else{const li=document.createElement('li');li.textContent='No recent transactions.';ul.append(li)}$('#account-recharge').onclick=()=>recharge()}
function payBill(){openModal('Pay demo bill',`<p>Illustrative postpaid balance. No real money is charged.</p><form id="bill-form" class="modal-form">${phoneField}<div class="summary-box">Sample amount due <strong>₹399</strong></div><button class="button primary">Confirm demo payment</button></form>`);$('#bill-form').onsubmit=e=>{e.preventDefault();complete('Sample bill paid · ₹399')}}
function requestConnection(fiber=false){openModal(fiber?'Request home internet':'Request a new SIM',`<p>Submit a demo request. Contact information is not stored or sent.</p><form id="request-form" class="modal-form"><label>Your name<input required placeholder="Name" maxlength="60"></label>${phoneField}<label>Area PIN code<input pattern="[0-9]{6}" inputmode="numeric" maxlength="6" required placeholder="6-digit PIN code"></label>${fiber?'<div class="summary-box">Selected speed: '+(speed===1000?'1 Gbps':speed+' Mbps')+' · '+money(fiberPrices[speed])+'/month</div>':''}<button class="button primary">Submit demo request</button></form>`);$('#request-form').onsubmit=e=>{e.preventDefault();complete(fiber?'Fiber request created':'New SIM request created')}}
document.querySelectorAll('[data-action]').forEach(b=>b.onclick=()=>{switch(b.dataset.action){case'recharge':recharge();break;case'account':account();break;case'bill':payBill();break;case'sim':requestConnection()}});
const fiberPrices={100:499,300:799,1000:1499};document.querySelectorAll('[data-speed]').forEach(b=>b.onclick=()=>{speed=Number(b.dataset.speed);document.querySelectorAll('[data-speed]').forEach(x=>{x.classList.toggle('active',x===b);x.setAttribute('aria-pressed',x===b)});$('#fiber-price').textContent=money(fiberPrices[speed])});$('#fiber-book').onclick=()=>requestConnection(true);
$('#coverage-form').onsubmit=e=>{e.preventDefault();const pin=$('#pin').value;const metro=['500','560','400','110','600','700'];$('#coverage-result').textContent=metro.includes(pin.slice(0,3))?'Illustrative result: Mobile 5G and fiber shown as available for this sample area.':'Illustrative result: Mobile 4G shown as available; fiber requires a manual check. This is not actual coverage.'};
const nav=$('#nav-links'), menu=$('#menu');menu.onclick=()=>{const o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o)};nav.querySelectorAll('a').forEach(a=>a.onclick=()=>{nav.classList.remove('open');menu.setAttribute('aria-expanded','false')});
function theme(dark){document.body.classList.toggle('dark',dark);$('#theme-toggle').textContent=dark?'☀':'☾';save('nova-dark',dark)}theme(read('nova-dark',false)===true);$('#theme-toggle').onclick=()=>theme(!document.body.classList.contains('dark'));
const chat=$('#chat');function toggleChat(open){chat.hidden=!open;if(open)$('#chat-input').focus()}$('#chat-toggle').onclick=()=>toggleChat(chat.hidden);$('#chat-close').onclick=()=>toggleChat(false);$('#open-chat').onclick=()=>toggleChat(true);
function message(text,role){const p=document.createElement('p');p.className=role;p.textContent=text;$('#messages').append(p);$('#messages').scrollTop=$('#messages').scrollHeight}
function reply(q){message(q,'user');const k=q.toLowerCase();let ans='This demo assistant can help with recharge, data usage, home internet and coverage. Try one of those topics.';if(/recharge|payment|bill/.test(k))ans='Choose a mobile plan or Quick recharge. Enter a 10-digit number and confirm a demo transaction.';else if(/data|usage/.test(k))ans='Open My account to see the sample daily data allowance and recent activity. For more data, explore Data add-ons.';else if(/fiber|internet|wifi/.test(k))ans='Visit Home internet, select your preferred speed, and request a demo connection.';else if(/coverage|network|5g/.test(k))ans='Use the coverage checker with a six-digit PIN code. Results are illustrative, not live network information.';message(ans,'bot')}
document.querySelectorAll('[data-topic]').forEach(b=>b.onclick=()=>reply(b.dataset.topic));$('#chat-form').onsubmit=e=>{e.preventDefault();const input=$('#chat-input');if(input.value.trim())reply(input.value.trim());input.value=''};
renderPlans();
