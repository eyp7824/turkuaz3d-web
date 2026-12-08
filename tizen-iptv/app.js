(function(){
var $=function(i){return document.getElementById(i)};
var S={srv:'',usr:'',pwd:'',cats:[],chs:[],ci:0,hi:0,view:[],mode:'login',playing:false,fmt:'m3u8',cur:-1,tmo:null,fi:0};
var K={UP:38,DOWN:40,LEFT:37,RIGHT:39,OK:13,BACK:10009,ESC:27,BS:8};
function xhr(url,ok,err){var x=new XMLHttpRequest();x.open('GET',url,true);x.timeout=30000;
 x.onload=function(){if(x.status==200){try{ok(JSON.parse(x.responseText))}catch(e){err('Yanıt okunamadı')}}else err('Sunucu hatası '+x.status)};
 x.onerror=function(){err('Bağlantı kurulamadı')};x.ontimeout=function(){err('Zaman aşımı')};x.send()}
function api(a,ok,err){xhr(S.srv+'/player_api.php?username='+encodeURIComponent(S.usr)+'&password='+encodeURIComponent(S.pwd)+(a?'&action='+a:''),ok,err)}
function msg(t){$('msg').textContent=t}
function show(m){S.mode=m;$('login').style.display=m=='login'?'block':'none';$('main').style.display=m=='list'?'block':'none'}
function norm(s){s=s.replace(/\s+/g,'');if(!/^https?:\/\//i.test(s))s='http://'+s;return s.replace(/\/+$/,'')}
function load(){try{var d=JSON.parse(localStorage.getItem('iptv')||'{}');$('srv').value=d.srv||'';$('usr').value=d.usr||'';$('pwd').value=d.pwd||''}catch(e){}}
function login(){
 S.srv=norm($('srv').value);S.usr=$('usr').value.replace(/\s/g,'');S.pwd=$('pwd').value.replace(/\s/g,'');
 if(!S.srv||!S.usr||!S.pwd){msg('Tüm alanları doldurun');return}
 msg('Bağlanıyor...');
 api('',function(r){
  if(!r.user_info||r.user_info.auth==0){msg('Kullanıcı adı veya şifre hatalı');return}
  try{localStorage.setItem('iptv',JSON.stringify({srv:S.srv,usr:S.usr,pwd:S.pwd}))}catch(e){}
  msg('Kanallar yükleniyor...');
  api('get_live_categories',function(c){
   api('get_live_streams',function(s){
    S.cats=[{category_id:'',category_name:'Tüm Kanallar'}].concat(c||[]);S.chs=s||[];S.ci=0;S.hi=0;
    show('list');render();msg('')
   },msg)
  },msg)
 },msg)}
function filt(){var id=S.cats[S.ci].category_id;S.view=id===''?S.chs:S.chs.filter(function(x){return String(x.category_id)===String(id)})}
function win(list,idx,max){var st=Math.max(0,Math.min(idx-5,list.length-max));return{st:st,en:Math.min(list.length,st+max)}}
function render(){filt();var h='',w=win(S.cats,S.ci,12),i;
 for(i=w.st;i<w.en;i++)h+='<div class="it'+(i==S.ci?(S.mode=='list'&&S.fi==0?' sel':' act'):'')+'">'+esc(S.cats[i].category_name)+'</div>';
 $('cats').innerHTML=h;h='';w=win(S.view,S.hi,12);
 for(i=w.st;i<w.en;i++)h+='<div class="it'+(i==S.hi&&S.fi==1?' sel':'')+'">'+esc(S.view[i].name)+'</div>';
 $('chs').innerHTML=h;$('status').textContent=S.view.length+' kanal'}
function esc(t){return String(t||'').replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
function url(c){return S.srv+'/live/'+encodeURIComponent(S.usr)+'/'+encodeURIComponent(S.pwd)+'/'+c.stream_id+'.'+S.fmt}
function av(){return window.webapis&&webapis.avplay}
function stop(){try{if(av()){webapis.avplay.stop();webapis.avplay.close()}}catch(e){}var v=$('vid');if(v){v.pause();v.removeAttribute('src')}}
function osd(t){var o=$('osd');o.textContent=t;o.style.display='block';clearTimeout(S.tmo);S.tmo=setTimeout(function(){o.style.display='none'},3500)}
function play(i,retry){
 if(i<0||i>=S.view.length)return;S.cur=i;var c=S.view[i];stop();S.playing=true;
 $('main').style.display='none';osd((i+1)+'. '+c.name);var u=url(c);
 if(av()){
  try{webapis.avplay.open(u);webapis.avplay.setDisplayRect(0,0,1920,1080);
   webapis.avplay.setListener({onerror:function(){fail(i,retry)},onbufferingcomplete:function(){}});
   webapis.avplay.prepareAsync(function(){webapis.avplay.play()},function(){fail(i,retry)})}catch(e){fail(i,retry)}
 }else{var v=$('vid');if(!v){v=document.createElement('video');v.id='vid';v.style.cssText='position:absolute;left:0;top:0;width:1920px;height:1080px;background:#000';document.body.insertBefore(v,document.body.firstChild)}
  v.src=u;v.play()}}
function fail(i,retry){if(!retry){S.fmt=S.fmt=='m3u8'?'ts':'m3u8';play(i,true)}else{osd('Bu kanal oynatılamadı');S.fmt='m3u8'}}
function back(){stop();S.playing=false;show('list');render()}
function key(e){var k=e.keyCode;
 if(S.mode=='login'){var a=document.activeElement;
  if(k==K.BACK){try{tizen.application.getCurrentApplication().exit()}catch(x){}return}
  var f=['srv','usr','pwd','go'],ix=f.indexOf(a.id);
  if(k==K.DOWN){ix=Math.min(3,ix+1);$(f[ix]).focus();e.preventDefault()}
  else if(k==K.UP){ix=Math.max(0,ix-1);$(f[ix]).focus();e.preventDefault()}
  else if(k==K.OK&&a.id=='go'){login()}
  return}
 if(S.playing){
  if(k==K.BACK||k==K.ESC||k==K.BS){back();e.preventDefault()}
  else if(k==K.UP||k==33||427==k){play((S.cur+1)%S.view.length)}
  else if(k==K.DOWN||k==34||428==k){play((S.cur-1+S.view.length)%S.view.length)}
  else if(k==K.OK){osd((S.cur+1)+'. '+S.view[S.cur].name)}
  return}
 if(k==K.BACK||k==K.ESC){try{tizen.application.getCurrentApplication().exit()}catch(x){}return}
 if(k==K.LEFT){S.fi=0;render()}
 else if(k==K.RIGHT||(k==K.OK&&S.fi==0)){S.fi=1;S.hi=0;render()}
 else if(k==K.UP){if(S.fi==0){S.ci=Math.max(0,S.ci-1);S.hi=0}else S.hi=Math.max(0,S.hi-1);render()}
 else if(k==K.DOWN){if(S.fi==0){S.ci=Math.min(S.cats.length-1,S.ci+1);S.hi=0}else S.hi=Math.min(S.view.length-1,S.hi+1);render()}
 else if(k==K.OK&&S.fi==1){play(S.hi)}}
document.addEventListener('keydown',key);
$('go').addEventListener('click',login);
try{if(window.tizen&&tizen.tvinputdevice){['ChannelUp','ChannelDown'].forEach(function(n){try{tizen.tvinputdevice.registerKey(n)}catch(e){}})}}catch(e){}
load();$('srv').focus();
})();
