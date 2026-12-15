(function(){
var A=__RECADRAGE__;
var W=440,cur=null,anchorY=0;
function panel(){return document.querySelector('genius-back-page');}
function zoomF(){return 1;}
function setup(id){
  var c=panel();if(!c)return;var m=A[id]||[90,690],T=m[0]-4,H=m[1]-m[0]+6,z=zoomF();
  c.style.setProperty('zoom',z,'important');
  c.style.setProperty('height',H+'px','important');
  var f=c.querySelector('iframe');if(f){f.style.setProperty('top',(-T)+'px','important');}
  if(!c.querySelector('.gx')){var b=document.createElement('button');b.className='gx';b.type='button';b.textContent='×';b.title='Fermer';
    b.addEventListener('click',function(e){e.stopPropagation();e.preventDefault();cur=null;document.body.dispatchEvent(new MouseEvent('click',{bubbles:true}));});c.appendChild(b);}
}
function place(){
  var c=panel();if(!c||!cur)return;var z=zoomF(),h=c.offsetHeight*z,top=anchorY,vt=window.scrollY,vh=window.innerHeight;
  try{var fe=window.frameElement;if(fe){var r=fe.getBoundingClientRect();vt=-r.top;vh=window.parent.innerHeight;}}catch(e){}
  var D=document.documentElement.scrollHeight;
  if(h<vh-24){top=Math.max(anchorY,vt+12);}else{top=Math.max(anchorY,Math.min(vt+12,anchorY));}
  top=Math.max(4,Math.min(top,D-h-4));
  c.style.setProperty('top',(top/z)+'px','important');
}
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('[data-genius-referent-id]');if(!a)return;
  var c=panel();
  if(c&&c.classList.contains('showing')&&!a.hasAttribute('data-genius-is-highlighted')){document.body.dispatchEvent(new MouseEvent('click',{bubbles:true}));}
  var id=a.getAttribute('data-genius-referent-id'),r=a.getBoundingClientRect(),z=zoomF();
  cur=id;anchorY=(z<1)?(r.bottom+window.scrollY+8):(r.top+window.scrollY-12);
  setup(id);place();setTimeout(function(){setup(id);place();},400);setTimeout(place,1200);
},true);
try{window.parent.addEventListener('scroll',place,{passive:true});window.parent.addEventListener('resize',place);}catch(e){}
window.addEventListener('scroll',place,{passive:true});
})();
