// The small working page of music at the top of each site.
// A page is a list of bars. A note is [written note, beats, sound, syllable]; null for the note is a rest.
function musicPage(o){
  const svg=document.getElementById('music'), say=document.getElementById('say'), listen=document.getElementById('listen'), again=document.getElementById('again');
  const flat=o.bars.flat(), notes=flat.filter(n=>n[0]);
  let at=o.start||0, wrong=new Set(), timer=0, playing=-1, sounds=[];
  const G=c=>String.fromCodePoint(c), step=n=>+n[1]*7+'CDEFGAB'.indexOf(n[0]);
  const plain=n=>n[2].replace(/^[a-z]/,'');

  function sound(id,ms){
    hush();
    const a=new Audio('snd/'+id+'.mp3'); sounds.push(a); a.play().catch(()=>{});
    if(ms)setTimeout(()=>fade(a),ms);
  }
  function fade(a){let v=a.volume;const t=setInterval(()=>{v-=.15;if(v<=0){clearInterval(t);a.pause()}else a.volume=v},16)}
  function hush(){sounds.forEach(fade);sounds=[]}

  function draw(){
    const w=svg.clientWidth; if(!w)return;
    const k=w>520?1.45:1.18, W=w/k, per=w>520&&o.bars.length<=4&&!o.two?(W>430?4:2):2, H=o.syl?92:o.low?90:80, top=26;
    const lines=[]; for(let i=0;i<o.bars.length;i+=per)lines.push(o.bars.slice(i,i+per));
    let s='', i=0;
    lines.forEach((bars,l)=>{
      const y0=top+l*H; let x=36+(o.flat||o.sharp?11:0)+(l?0:22);
      for(let j=0;j<5;j++)s+=`<path d="M0 ${y0+j*10}H${W}" stroke="#1c1c1a" stroke-width=".9"/>`;
      s+=`<text class="mus" x="4" y="${y0+30}">${G(o.low?0xE052:0xE050)}</text>`;
      if(o.flat)s+=`<text class="mus" x="33" y="${y0+20}">${G(0xE260)}</text>`;
      if(o.sharp)s+=`<text class="mus" x="33" y="${y0}">${G(0xE262)}</text>`;
      if(!l)s+=`<text class="mus" x="${x-18}" y="${y0+10}">${G(0xE084)}</text><text class="mus" x="${x-18}" y="${y0+30}">${G(0xE084)}</text>`;
      const room=(W-x-4)/bars.length;
      bars.forEach((bar,b)=>{
        const units=bar.reduce((t,n)=>t+Math.sqrt(n[1]),0); let nx=x+room*b+10;
        bar.forEach(n=>{
          const wide=(room-14)*Math.sqrt(n[1])/units;
          if(!n[0])s+=`<text class="mus" x="${nx}" y="${y0+20}">${G(0xE4E5)}</text>`;
          else{
            const y=y0+40-(step(n[0])-30)*5, up=step(n[0])<34, hot=(playing<0?at:playing)===i;
            const gone=o.phrase?0:playing<0?i<at:i<playing, bad=o.phrase&&at>=notes.length&&wrong.has(i);
            const c=gone?'#a3a39e':'#1c1c1a';
            if(hot)s+=`<rect x="${nx-6}" y="${y0-14}" width="24" height="68" fill="#cbcbc5"/>`;
            s+=`<text class="mus" x="${nx}" y="${y}" fill="${c}">${G(n[1]>=4?0xE0A2:n[1]>=2?0xE0A3:0xE0A4)}</text>`;
            if(n[1]<4)s+=`<path d="M${up?nx+11.2:nx+.6} ${y+(up?-1.6:1.6)}v${up?-33:33}" stroke="${c}" stroke-width="1.3"/>`;
            if(n[3])s+=`<text class="syl" x="${nx+6}" y="${y0+68}" fill="#5c5c58">${n[3]}</text>`;
            if(bad)s+=`<path d="M${nx} ${y0-18}l12 10m0-10l-12 10" stroke="#1c1c1a" stroke-width="2"/>`;
            i++;
          }
          nx+=wide;
        });
        const bx=x+room*(b+1), last=l===lines.length-1&&b===bars.length-1;
        s+=`<path d="M${last?W-6:Math.min(bx,W-.5)} ${y0}v40" stroke="#1c1c1a" stroke-width="1.1"/>`+(last?`<path d="M${W-1.8} ${y0}v40" stroke="#1c1c1a" stroke-width="3.6"/>`:'');
      });
    });
    const h=top+lines.length*H-(o.syl?14:o.low?16:20);
    svg.setAttribute('viewBox',`0 0 ${W} ${h}`); svg.style.height=h*k+'px'; svg.innerHTML=s;
  }
  function stop(){clearTimeout(timer);playing=-1;listen.textContent='Listen';hush()}
  function play(id,name){
    if(playing>=0)stop();
    if(at>=notes.length){at=0;wrong.clear()}
    sound(id); if(o.onNote)o.onNote(id);
    const right=notes[at][2]===id;
    if(o.phrase){ if(!right)wrong.add(at); at++; say.textContent=at<notes.length?'Listening to the whole phrase.':wrong.size?`${notes.length-wrong.size} of ${notes.length} notes right.`:`All ${notes.length} notes right.` }
    else if(right){at++;say.textContent=at<notes.length?'':'All notes heard.'}
    else say.textContent=`Heard ${name}. The page waits for you.`;
    draw();
  }
  listen.onclick=()=>{
    if(playing>=0){stop();draw();return}
    listen.textContent='Stop';say.textContent='';
    let j=0,i=0;(function next(){
      if(j>=flat.length){stop();draw();return}
      const n=flat[j++], ms=n[1]*o.beat;
      if(n[0]){playing=i++;sound(n[2],ms-60);if(o.onNote)o.onNote(n[2]);draw()}
      timer=setTimeout(next,ms);
    })();
  };
  again.onclick=()=>{stop();at=0;wrong.clear();say.textContent=o.hello;draw()};
  document.addEventListener('visibilitychange',()=>{if(document.hidden){stop();draw()}});
  addEventListener('pagehide',stop);
  say.textContent=o.hello;
  const ro=new ResizeObserver(draw);ro.observe(svg);
  document.fonts.load('40px Bravura',G(0xE050)).then(draw,draw);
  return play;
}
if(parent!==self)parent.postMessage({sightread:document.body.className},'*');
