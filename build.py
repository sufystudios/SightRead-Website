import math,os
# Writes the pages of this site. Change the words here, then run: python3 build.py
D=os.path.dirname(os.path.abspath(__file__))+'/'
# Set an app to True on the day it is in the App Store and on Google Play: its store buttons then appear.
RELEASED=dict(guitar=False,flute=False,voice=False)
H='https://sufystudios.github.io/'
def phone(i,alt):return f'<div class="phone"><img src="img/{i}.webp" width="640" height="1061" alt="{alt}"></div>'
def rows(g):return ''.join(f'<h3>{h}</h3>'+''.join(f'<div class="row"><span>{a}</span><i>{b}</i></div>' for a,b in r) for h,r in g)
def sheet(title,tip):return f'''<div class="sheet"><header><h2>{title}</h2><button id="listen">Listen</button><button id="again">Start again</button></header>
<svg id="music" role="img" aria-label="{title}, a short page of music" height="160"></svg><p class="say" id="say" aria-live="polite"></p><p class="tip">{tip}</p></div>'''
def page(p):
    k=p['k'];N='SightRead '+k.title();help_=H+{'guitar':'sightread/','flute':'sightread-flute/','voice':'sightread-voice/'}[k]
    join='<div class="join">'+''.join(f'<a class="btn{" full" if i==0 else ""}" href="{u}">{t}</a>' for i,(t,u) in enumerate(p['join']))+'</div>' if RELEASED[k] else '<p class="soon">Coming soon to iPhone, iPad and Android</p>'
    nav='<a class="keep" href="#get">Get the app</a>' if RELEASED[k] else ''
    sib=''.join(f'<a href="{x}.html">SightRead {x.title()}</a>' for x in('guitar','flute','voice') if x!=k)
    html=f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{N}</title><meta name="description" content="{p['lead']}">
<link rel="canonical" href="{H}SightRead-Website/{k}.html"><meta property="og:title" content="{N}"><meta property="og:description" content="{p['lead']}"><meta property="og:image" content="{H}SightRead-Website/img/icon-{k}.webp">
<link rel="icon" href="img/icon-{k}.webp"><link rel="stylesheet" href="site.css"></head>
<body class="{k}">
<div class="hero"><nav class="in"><b><a href="./">{N}</a></b><a href="#how">How it works</a><a href="#inside">{p['navin']}</a><a class="keep" href="#questions">Questions</a>{nav}</nav>
<div class="in top"><div><h1>{p['h1']}</h1><p class="lead">{p['lead']}</p>{join}<p class="small">{p['dev']}</p></div>{sheet(*p['sheet'])}</div>
{p['art']}</div>
<section id="how"><div class="in how"><div><h2>{p['how']}</h2><ul>{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in p['steps'])}</ul></div><div class="pair">{p['phones']}</div></div></section>
<section class="toc" id="inside"><div class="in"><div><h2>{p['inh']}</h2>{p['intro']}</div><div>{rows(p['toc'])}</div></div></section>
<section class="quiet"><div class="in"><h2>{p['ph']}</h2><div>{p['priv']}<p><a href="{help_}#privacy">Read the privacy page</a></p></div></div></section>
<section class="ask" id="questions"><div class="in"><h2>Questions</h2><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in p['faq'])}</dl></div></section>
<section class="end" id="get"><div class="in"><div class="disc"><img src="img/icon-{k}.webp" alt=""></div><div><h2>{p['endh']}</h2><p class="lead">{p['endp']}</p>{join}</div></div></section>
<footer><div class="in"><span>Made by <a href="{H}">Sufy Studios</a></span>{sib}<a href="{help_}">Help</a><a href="mailto:DroneSynthSupport@icloud.com">DroneSynthSupport@icloud.com</a></div></footer>
<script src="site.js"></script><script>{p['js']}</script></body></html>'''
    open(D+k+'.html','w').write(html)

# guitar: neck, strings and rosette
frets=[14,32,50,67,83]; mid=[None]+[(frets[i]+frets[i+1])/2 for i in range(4)]
fx=lambda f:7 if f==0 else mid[f]
r=[]
for rad,w,c in((248,14,'#1c1c1a'),(234,7,'#efefea'),(226,6,'#1f6156'),(200,44,'#efefea'),(174,6,'#1f6156'),(166,10,'#1c1c1a')):r.append(f'<circle cx="260" cy="260" r="{rad}" fill="none" stroke="{c}" stroke-width="{w}"/>')
n=36
for i in range(n):
    a=i*360/n
    if i%2==0:r.append(f'<path transform="rotate({a} 260 260)" d="M260 43l14 17-14 17-14-17z" fill="#1f6156"/>')
    else:r.append(f'<path transform="rotate({a} 260 260)" d="M250 44l20 32M270 44l-20 32" stroke="#1c1c1a" stroke-width="7"/>')
rose='<svg class="rose" viewBox="0 0 520 520" aria-hidden="true"><circle cx="260" cy="260" r="166" fill="#0d1513"/>'+''.join(r)+'</svg>'
keys=[(1,0,'E4','g64'),(2,0,'B3','g59'),(2,1,'C4','g60'),(2,3,'D4','g62'),(3,0,'G3','g55'),(3,2,'A3','g57'),(4,2,'E3','g52')]
ys=lambda s:(s-.5)/6*100
neck='<div class="neck" role="group" aria-label="Guitar strings to tap">'+rose+'<div class="board">'+''.join(f'<i style="left:{x}%"></i>' for i,x in enumerate(frets))
neck+=''.join(f'<button class="fret" data-s="{s}" data-id="{i}" data-n="{nm}" style="left:{fx(f)}%;top:{ys(s)}%">{nm[0]}</button>' for s,f,nm,i in keys)+'</div>'
neck+=''.join(f'<span class="str" id="s{s}" style="top:calc({ys(s)}% - {h/2}px);height:{h}px"></span>' for s,h in((1,1.5),(2,2),(3,2.6),(4,3),(5,3.8),(6,4.8)))+'</div>'
page(dict(k='guitar',h1='Read music on the classical guitar',lead='You see the notes, you play them, and the app listens and waits for you.',
 join=[('iPhone and iPad','https://apps.apple.com/app/idFILL_IN')  # Guitar's App Store number is needed here
 ,('Android','https://play.google.com/store/apps/details?id=xyz.sufystudios.sightread.guitar')],
 dev='iOS 17 or later, or Android 8 or later.',navin='The books',sheet=('Open G and B','Try it: tap the next note on the strings below. In the app, you play your own guitar.'),art=neck,
 how='Put it on the music stand and play',steps=[('It waits for each note','The grey block marks the note to play. When the app hears it, the note turns pale and the block moves on.'),('One short lesson a day','Today picks a lesson of about five minutes. You can ask for something shorter, or choose your own. Two days a week can be rest days.'),('Listen first, if you like','Every study can be played for you on a real, recorded nylon guitar.'),('Keep time when you are ready','Find has no clock. Elastic follows your tempo with a gentle beat. Flow keeps a steady metronome.')],
 phones=phone('g-score','Andantino in C by Carcassi on the practice page')+phone('g-neck','A lesson on finding the same G on two strings'),
 inh='From open strings to classical pieces',intro='<p>Books 1 to 6 are graded studies. Each adds a little: a new string, a key, a bass line, a second voice.</p><p>Books 7 to 11 are real pieces. They have more notes at once, so the app may miss one now and then.</p><p>Not sure where to begin? Find my place asks a few questions, hears you play some short lines, and suggests a book.</p>',
 toc=[('Studies',[('Book 1','Open strings and landmarks'),('Book 2','Treble strings, first position'),('Book 3','First-position melody'),('Book 4','Open bass and melody'),('Book 5','Two voices and pickups'),('Book 6','Independence and arpeggios')]),('Pieces',[('Book 7','First pieces'),('Book 8','A step further'),('Book 9','Busier pieces'),('Book 10','Fuller chords'),('Book 11','Full chords, high frets')])],
 ph='No account, no ads, no tracking',priv='<p>The app listens on your own device and works without the internet. Your playing is kept only if you turn on Save my playing.</p>',
 faq=[('Do I need a pickup or a cable?','No. Put the phone or tablet in front of you, within about a metre, and tune your guitar first.'),('Does it know which string I used?','No. It hears the pitch, not the string. Low notes, and notes over ringing strings, can be misheard now and then.'),('What if a note does not light?','Let the other strings go quiet and play it again, a little louder. Or touch the next note and play on.'),('Can I start in the middle?','Yes. Every book is open from the first day.')],
 endh='Tune up and play the first page',endp='It has five different notes, and no clock.',
 js='''{const play=musicPage({low:1,beat:750,start:2,hello:'The grey block marks the next note.',bars:[[['B4',2,'g59'],['D5',1,'g62'],['C5',1,'g60']],[['A4',2,'g57'],['C5',1,'g60'],['B4',1,'g59']],[['G4',1,'g55'],[null,1],['A4',1,'g57'],['B4',1,'g59']],[['C5',4,'g60']]],
onNote(id){const b=document.querySelector(`[data-id=${id}]`),s=document.getElementById('s'+b.dataset.s);s.classList.remove('go');void s.offsetWidth;s.classList.add('go')}});
document.querySelectorAll('.fret').forEach(b=>b.onclick=()=>play(b.dataset.id,b.dataset.n))}'''))

# flute, drawn flat like the emblem
T='#1f6156';I='#1c1c1a'
def key(x,id,rr=23):return f'<path d="M{x} 34v14" stroke="{I}" stroke-width="6"/><circle class="key" data-k="{id}" cx="{x}" cy="72" r="{rr}" stroke="{I}" stroke-width="4"/><circle cx="{x}" cy="72" r="{rr-9}" fill="none" stroke="{T}" stroke-width="3"/>'
fl=f'''<svg class="pipe" viewBox="0 0 1240 150" aria-hidden="true"><path d="M20 126h1200" stroke="#0002" stroke-width="10" stroke-linecap="round"/>
<rect x="12" y="50" width="1216" height="46" rx="6" fill="{T}"/><rect x="12" y="56" width="1216" height="7" fill="#ffffff55"/><rect x="12" y="84" width="1216" height="12" fill="#0003"/>
<rect x="6" y="46" width="22" height="54" rx="5" fill="{I}"/><rect x="350" y="44" width="12" height="58" fill="{I}"/><rect x="366" y="44" width="44" height="58" fill="{T}"/><rect x="414" y="44" width="12" height="58" fill="{I}"/><rect x="1052" y="44" width="12" height="58" fill="{I}"/><rect x="1216" y="46" width="14" height="54" rx="4" fill="{I}"/>
<ellipse cx="190" cy="70" rx="74" ry="32" fill="#efefea" stroke="{I}" stroke-width="4"/><ellipse cx="190" cy="68" rx="24" ry="14" fill="{I}"/>
<path d="M470 34H1010M1080 34h110" stroke="{I}" stroke-width="6" stroke-linecap="round"/>{key(500,'1')}{key(562,'2')}{key(624,'3')}
<g><path class="key" data-k="T" d="M520 108h64a11 11 0 010 22h-64a11 11 0 010-22z" stroke="{I}" stroke-width="4"/></g>
{key(730,'r1')}{key(792,'r2')}{key(854,'r3')}{key(940,'t1',18)}{key(990,'t2',18)}{key(1110,'E',20)}{key(1164,'c',20)}</svg>'''
fart=fl+'<div class="in tones"><button data-id="f71" data-n="B">B</button><button data-id="f69" data-n="A">A</button><button data-id="f67" data-n="G">G</button><p>Black keys are pressed. The long key underneath is for the thumb.</p></div>'
page(dict(k='flute',h1='Learn to read music on the flute',lead='You see the notes, you play them, and the app listens and waits for you.',
 join=[('iPhone and iPad','https://apps.apple.com/app/id6852999003'),('Android','https://play.google.com/store/apps/details?id=xyz.sufystudios.sightread.flute')],dev='iOS 17 or later, or Android 7 or later.',navin='The books',sheet=('First three notes','Try it: press B, A or G on the flute below. In the app, you play your own.'),art=fart,
 how='Play a note, and the page moves on',steps=[('It waits for each note','There is no clock to chase. Every note turns pale as it is heard.'),('Look up any fingering','Each note from low C to high G has its own picture, with a tip where one helps.'),('Hear the page first','Listen plays it on a real, recorded flute while the marker follows the score.'),('Concert, alto or bass','Tell the app which flute you play. Listen then plays that flute too.')],
 phones=phone('f-score','Minuet in G minor by Petzold on the practice page')+phone('f-finger','Fingering pictures for low C and C sharp'),
 inh='113 pages in eleven books',intro='<p>Books 1 to 6 are studies and tunes that begin with three notes: B, A and G.</p><p>Books 7 to 11 are passages from real flute music.</p><p>If you play already, Find my place takes about four minutes and suggests where to begin.</p>',
 toc=[('Studies and tunes',[('Book 1','First notes'),('Book 2','First octave'),('Book 3','Dotted and slurred'),('Book 4','Keys and phrases'),('Book 5','High G and short notes'),('Book 6','Compound time and trills')]),('Real pieces',[('Book 7','First pieces'),('Book 8','A step further'),('Book 9','Dances and slow tunes'),('Book 10','Many small notes'),('Book 11','Long lines and high notes')])],
 ph='Practice is never recorded',priv='<p>The app listens on your own device. Practice needs no internet connection. There is no account, no advertising and no tracking.</p><p>Only the short lines you play in Find my place are recorded, and they stay on your device.</p>',
 faq=[('Where do I put the phone or iPad?','In front of you, within about a metre, in a quiet room without much echo.'),('Does my flute need to be in tune?','Yes, close to A = 440 Hz. Warm it up first. A flute that is far out is heard as another note.'),('A note does not count. Why?','It may be too breathy or too short. Play it again, a little more clearly, and hold it for a moment.'),('Can I start in the middle?','Yes. You can choose any page at any time.')],
 endh='Begin with B, A and G',endp='Three notes are enough for the first page.',
 js='''{const F={f71:'T1E',f69:'T12E',f67:'T123E'};
const press=id=>document.querySelectorAll('.key').forEach(k=>k.classList.toggle('on',F[id].includes(k.dataset.k)));
const play=musicPage({sharp:1,beat:750,start:2,hello:'The grey block marks the next note.',onNote:press,bars:[[['B4',2,'f71'],['A4',2,'f69']],[['B4',2,'f71'],['G4',2,'f67']],[['A4',1,'f69'],['B4',1,'f71'],['A4',2,'f69']],[['G4',4,'f67']]]});
press('f69');document.querySelectorAll('.tones button').forEach(b=>b.onclick=()=>play(b.dataset.id,b.dataset.n))}'''))

st=[('do','f65',36),('re','f67',49),('mi','f69',62),('fa','f70',75),('so','f72',90)]
stair='<div class="stair" role="group" aria-label="Notes to tap">'+''.join(f'<button data-id="{i}" style="height:{h}%">{s}</button>' for s,i,h in st)+'<div class="disc"><img src="img/icon-voice.webp" alt="A small teal bird singing on a branch"></div></div>'
page(dict(k='voice',h1='Sing music you have never seen before',lead='You hear the start, you sing a short phrase, and the app tells you which notes were right. For adults who are beginning.',
 join=[('iPhone and iPad','https://apps.apple.com/app/id6853010500'),('Android','https://play.google.com/store/apps/details?id=xyz.sufystudios.sightread.voice')],dev='iOS 17 or later, or Android 7 or later.',navin='The pages',sheet=('There and back','Try it: tap the steps below in place of singing. In the app, you sing.'),art=stair,
 how='It listens to the whole phrase, then answers',steps=[('Find your notes','Tap or sing a low note and a high one that feel easy. Every page is then put where your voice is comfortable.'),('Sing any syllable','“Ah”, “da”, or do, re, mi. The app listens to the pitch only, not the rhythm or the words.'),('Drift a little, and it still counts','If you slide away from the key but keep the tune, the notes are right, and the app tells you so.'),('Lost? Take a hint','Hint plays the next note for you, in the key you are singing in.')],
 phones=phone('v-notes','Choosing a comfortable low note')+phone('v-page','There and back, ready to sing'),
 inh='Start with one note',intro='<p>You do not need to read music yet. The first page is a single note to copy.</p><p>Then come two notes, then steps, then small skips, until you can sing a whole phrase of an old tune.</p><p>There is also a lesson on vibrato, in ten short steps.</p>',
 toc=[('First pages',[('Copy one note','Sing it back'),('Two notes','One step up'),('Three steps','do, re, mi'),('Miss one out','Your first skip'),('The home chord','do, mi, so')]),('Further steps',[('Three beats','Three beats in a bar'),('Low la','A new note'),('High do','A new note')]),('Songs with words',[('Au clair de la lune','Steps and one skip'),('All Through the Night','Below do'),('Ode to Joy','Coming home')])],
 ph='Your voice stays with you',priv='<p>The app listens on your own device, and does not keep what you sing. There is no account, no advertising and no tracking.</p><p>Your lowest and highest note, and the pages you have sung, are remembered on your device.</p>',
 faq=[('Do I need a good voice?','No. A plain, comfortable sound is best. Sing a little louder if the app does not hear you.'),('Do I need to read music?','No. The names do, re, mi stand under the notes until you choose to hide them.'),('Can children use it?','Not yet. The listening does not work well enough with a soft child’s voice.'),('What if singing hurts?','Stop, and rest your voice.')],
 endh='Begin with one note',endp='Hear it, sing it back, and go on from there.',
 js='''{const play=musicPage({flat:1,syl:1,two:1,phrase:1,beat:620,hello:'Begin on do.',bars:[[['F4',1,'f65','do'],['G4',1,'f67','re'],['A4',1,'f69','mi'],['B4',1,'f70','fa']],[['C5',2,'f72','so'],['A4',2,'f69','mi']],[['C5',1,'f72','so'],['B4',1,'f70','fa'],['A4',1,'f69','mi'],['G4',1,'f67','re']],[['F4',4,'f65','do']]],
onNote(id){document.querySelectorAll('.stair button').forEach(b=>b.classList.toggle('on',b.dataset.id===id))}});
document.querySelectorAll('.stair button').forEach(b=>b.onclick=()=>play(b.dataset.id))}'''))

panels=''.join(f'''<a class="{k}" href="{k}.html"><span class="disc"><img src="img/icon-{k}.webp" alt=""></span><span><b>{k.title()}</b>{t}</span></a>''' for k,t in(('guitar','Read music on the classical guitar'),('flute','Learn to read music on the flute'),('voice','Sing music you have never seen before')))
open(D+'index.html','w').write(f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SightRead</title><meta name="description" content="Three apps for learning to read music: guitar, flute and voice."><link rel="canonical" href="{H}SightRead-Website/"><link rel="icon" href="img/icon-guitar.webp"><link rel="stylesheet" href="site.css"></head>
<body class="home"><header class="in"><h1>SightRead</h1><p class="lead">Three apps for learning to read music. Choose yours.</p></header><main>{panels}</main>
<footer><div class="in"><span>Made by <a href="{H}">Sufy Studios</a></span><a href="mailto:DroneSynthSupport@icloud.com">DroneSynthSupport@icloud.com</a></div></footer></body></html>''')
