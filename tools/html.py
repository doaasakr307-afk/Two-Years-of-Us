# writes index.html (all story text lives here)
S={'mall':(960,1280),'evening':(960,1280),'graduation':(960,1280),'palms':(960,1280),'pout':(720,1280),'pink':(720,1280),'cafe':(1280,720),'ride':(1280,720),'cinema':(1280,720),'store':(720,1280),'mirror':(720,1280),'bue':(960,1280),'sunny':(1280,720)}
ALT='Aly and Doaa'
def img(n,eager=False): w,h=S[n]; return f'<img src="./images/{n}.webp" width="{w}" height="{h}" alt="{ALT}" {"" if eager else "loading=\"lazy\""} decoding="async">'
def pol(n,cap='',cls='',rot=0):
    return f'<figure class="polaroid {cls}" style="--r:{rot}deg"><i class="tape"></i>{img(n)}<figcaption>{cap}</figcaption></figure>'
def P(*t,cls=''): return ''.join(f'<p class="rv {cls}">{x}</p>' for x in t)
letter=["My dearest Loly,","Happy second anniversary, Habiby.","Two years. Two whole years of having you in my life.","And what a journey it has been.",
"I know this past year wasn't easy for us. Being far away from each other, missing each other, dealing with problems, and going through difficult moments wasn't something we always knew how to handle.",
"But we did it.","We got through the hard days, and we're still here, still together, and still looking forward to everything waiting for us.",
"I want you to know how much I appreciate you and everything you've been to me.","You are the sweetest person, and I feel so lucky that I get to call you mine.",
"I know life won't always be perfect. There will be challenges, unexpected situations, and days that won't go as planned.","But I want you to know that I want to face all of it with you.",
"I want to celebrate your achievements, support you when things get difficult, laugh with you over the smallest things, travel with you, make memories with you, and build a beautiful life together.",
"Inshallah, the coming years will be so much kinder to us.","I can't wait for February 5th.","I can't wait to start this new chapter.",
"Soon, you'll officially be my Khateeby, and one day, my husband.",
"And I hope that years from now, we'll look back at these two years and smile because we'll know that every difficult moment was just a small part of the beautiful life we built together.",
"I don't just want the easy days with you.","I want all of them.","The whole lifetime.","I love you, Aly. More than words can ever explain."]
cal=''.join('<span></span>' for _ in range(0))  # 1 Feb 2027 is a Monday
def grad(i,a,b,c): return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{9 if i=='ag' else 25}" y1="11" x2="{35 if i=='ag' else 51}" y2="37"><stop offset="0" stop-color="{a}"/><stop offset=".45" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
rings=('<svg class="rings" viewBox="0 0 60 44" aria-hidden="true"><defs>'+grad('au','#a87a24','#fbe7a1','#b8860b')+grad('ag','#7d858e','#f4f7fa','#8b939c')+'</defs>'
 '<g class="sl"><circle cx="22" cy="24" r="13" stroke="url(#ag)"/></g>'
 '<g class="gd"><circle cx="38" cy="24" r="13" stroke="url(#au)"/><path class="gem" d="M38 4l5 5-5 5-5-5z"/></g>'
 '<g class="sl"><path d="M26.4 11.8A13 13 0 0 1 32.6 16.5" stroke="url(#ag)" stroke-linecap="butt"/></g>'
 '<path class="tw t1" d="M8 3l1.4 4.6L14 9l-4.600 1.4L8 15l-1.4-4.600L2 9l4.600-1.4z"/><path class="tw t2" d="M54 30l1 3 3 1-3 1-1 3-1-3-3-1 3-1z"/></svg>')
cal+=''.join(f'<span class="the-day" aria-label="5 February, our engagement">{rings}<em>5</em></span>' if d==5 else f'<span>{d}</span>' for d in range(1,29))
html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#efe3d0">
<title>Aly &amp; Doaa — Two years of us</title>
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><text y='26' font-size='28' fill='%23a8824a'>♡</text></svg>">
<script type="module" src="/src/main.js"></script>
</head>
<body class="locked">
<canvas id="dust" aria-hidden="true"></canvas>
<div class="grain" aria-hidden="true"></div>

<div id="welcome">
  <div class="orb o1"></div><div class="orb o2"></div><div class="orb o3"></div>
  <p class="eyebrow">A love letter for my Loly</p>
  <h1 class="names">Aly <em>&amp;</em> Doaa</h1>
  <div class="envelope" aria-hidden="true">
    <div class="env-back"></div>
    <div class="env-card">{img('evening',True)}<span>for you, Habiby</span></div>
    <div class="env-front"></div>
    <div class="env-flap"></div>
    <div class="seal">A<small>&amp;</small>D</div>
  </div>
  <p class="subtitle">Two years of us, a lifetime to go.</p>
  <button id="open" class="btn">Open our story ♡</button>
</div>

<button id="play" class="btn play" hidden>Play our song ♫</button>
<button id="music" aria-label="Play music" aria-pressed="false"><b></b><b></b><b></b><b></b></button>

<main>
<section id="two-years">
  <div class="count rv"><span id="days">730</span></div>
  <h2 class="rv">730 days of us.</h2>
  <div class="prose">{P("Two years.","Two years of memories, laughter, little moments, endless conversations, and a love that keeps growing.","Two years of choosing each other, learning about each other, and creating a story that belongs only to us.","It hasn't always been easy, but every single part of this journey has brought us here.","And if I could go back to the beginning, knowing everything we would go through, I would still choose you.")}</div>
  <div class="duo">
    <div class="frame arch par" data-speed="5">{img('store')}</div>
    <div class="frame gilt par" data-speed="-5">{img('mirror')}</div>
  </div>
  <div class="dates"><span class="rv">02.01.2025</span><i></i><span class="rv">02.01.2027</span></div>
  <p class="script big rv">Happy 2nd Anniversary, my Loly.</p>
</section>

<section id="loly">
  <h2 class="script huge rv">To my Loly.</h2>
  <div class="split">
    <div class="stack">
      {pol('sunny','','solo',-3)}
    </div>
    <div class="prose">{P("You have no idea how much happiness you bring into my life.","You are the kindest heart, the warmest hug, and the person who makes everything feel a little easier.","Thank you for being patient with me, caring for me, making me laugh, and loving me.","Thank you for being my person through the good days and the difficult ones.","You are my favorite human, my safe place, and my forever Khateeby.","I hope you never forget how special you are to me.")}</div>
  </div>
</section>

<section id="little">
  <p class="eyebrow rv">Our scrapbook</p>
  <h2 class="rv">All the little things</h2>
  <p class="hint rv">tap a photo to hold it closer</p>
  <div class="board">
    {pol('cafe','My favorite smile.','wide',-2)}
    {pol('pink','Us being us.','tall',3)}
    {pol('bue','My favorite memories.','',-3)}
    {pol('cinema','Every little moment matters.','wide',2)}
    {pol('pout','More memories, please.','tall',4)}
  </div>
</section>

<section id="distance">
  <div class="stars"></div>
  <h2 class="rv">One year apart,<br><em>but never apart at heart.</em></h2>
  <div class="map">
    <svg viewBox="0 0 600 300" role="img" aria-label="Two places joined by a glowing line">
      <g class="globe"><ellipse cx="300" cy="150" rx="290" ry="140"/><ellipse cx="300" cy="150" rx="190" ry="140"/><ellipse cx="300" cy="150" rx="80" ry="140"/><path d="M10 150H590M50 80H550M50 220H550"/></g>
      <path id="arc" d="M90 205 C190 20 410 20 510 125"/>
      <circle class="spark" r="5"/>
      <g class="pin"><circle cx="90" cy="205" r="7"/><circle class="ring" cx="90" cy="205" r="7"/><text x="90" y="245">Loly</text></g>
      <g class="pin"><circle cx="510" cy="125" r="7"/><circle class="ring" cx="510" cy="125" r="7"/><text x="510" y="165">Dudyy</text></g>
    </svg>
    <p class="script big rv">Different places, same heart.</p>
  </div>
  <div class="prose">{P("Nobody said long distance would be easy.","This past year tested us in ways we probably never expected.","Missing you, wishing you were here, wanting to share the smallest moments in person, and having to deal with so many things while being miles away from each other.","It wasn't our easiest chapter.","We had our difficult days, our problems, our misunderstandings, and moments when everything felt harder than it should.","But somehow, through everything, we made it here.","We got through it together.")}</div>
  <div class="apart">
    {pol('mall','still us','left',-5)}{pol('ride','always us','right',5)}
  </div>
  <div class="prose">{P("And I think that's what makes our story even more special.","Because love isn't just about the beautiful and easy days.","It's also about choosing each other when things get difficult.","Thank you for not giving up on us.","Thank you for being my person, even from far away.","And I hope you know that no distance could ever change how much I want a lifetime with you.")}</div>
  <p class="quote rv">Distance was only a chapter, never the whole story.</p>
</section>

<section id="made-it">
  <svg class="paths" viewBox="0 0 400 500" preserveAspectRatio="none" aria-hidden="true">
    <path d="M10 0 C10 190 195 250 195 400 L195 500"/><path d="M390 0 C390 190 205 250 205 400 L205 500"/>
  </svg>
  <h2 class="rv">Look at us now.</h2>
  <div class="prose">{P("After everything, we're still here.","Two people who have been through so much, learned so much, and grown so much together.","We didn't have the easiest year, but we made it through.","And now, instead of counting the days until we see each other again, we're getting closer to the day we officially start building our future together.","I'm so proud of us.","And I'm even more excited about what's coming.")}</div>
  <div class="frame arch glow rv">{img('graduation')}</div>
</section>

<section id="next">
  <div class="reel"><div class="sticky">
    <div class="rays"></div>
    <p>Two years of love...</p><p>One year of distance...</p><p>A thousand memories...</p><p>And a lifetime waiting for us.</p>
  </div></div>
  <div class="reveal">
    <p class="eyebrow rv">Our next chapter</p>
    <div class="calendar rv">
      <h3>February 2027</h3>
      <div class="grid"><b>Mo</b><b>Tu</b><b>We</b><b>Th</b><b>Fr</b><b>Sa</b><b>Su</b>{cal}</div>
    </div>
    <p class="date" aria-label="05.02.2027">05.02.2027</p>
    <p class="caps rv">THE DAY WE START OUR NEXT CHAPTER.</p>
    <p id="countdown" class="script rv"></p>
    <div class="prose">{P("From boyfriend and girlfriend to Khateeb and Khateeba.","From counting the days until we see each other to looking forward to spending our lives together.","From two people trying to make distance work to two people getting ready to build a home, a future, and a lifetime together.","The distance was hard, the journey wasn't always easy, but look how far we've come.","And Inshallah, we'll get through everything that comes next together too.","Because I don't just want the next chapter with you.")}
    <p class="quote rv">I want the whole book.</p></div>
    <p class="script big rv">Can't wait to officially be your Dudyy and call you my Khateeby forever.</p>
  </div>
</section>

<section id="letter">
  <p class="eyebrow rv">Sealed for you</p>
  <h2 class="rv">A letter to my future husband</h2>
  <button id="seal" class="mini rv" aria-expanded="false"><span class="mini-flap"></span><span class="seal">♡</span><span class="mini-text">tap to open</span></button>
  <article id="paper" hidden>
    {''.join(f'<p class="ink">{x}</p>' for x in letter)}
    <p class="ink sign">Forever your Dudyy. ❤️</p>
  </article>
</section>

<section id="forever">
  <div class="backdrop" style="background-image:url(./images/palms.webp)"></div>
  <div class="final">
    <div class="frame arch glow rv">{img('palms')}</div>
    <h2 class="rv">Two years down, forever to go.</h2>
    {P("We survived the distance, we made it through the hard days, and now we're getting ready for a lifetime together.","If I had to live these two years all over again, knowing everything we would go through, I would still choose you. Every single time.")}
    <p class="script huge rv">Aly &amp; Doaa</p>
    <p class="caps rv">02.01.2027</p>
    <p class="rv">To our story, our next chapter, and everything waiting for us. ♡</p>
    <p class="script big rv">Forever and always, your Dudyy.</p>
    <button id="again" class="btn ghost">Read our story again</button>
  </div>
</section>
</main>

<div id="lightbox" hidden role="dialog" aria-label="Photo"><img alt="{ALT}"><p></p><button aria-label="Close">×</button></div>
</body></html>
'''
open('index.html','w').write(html)
