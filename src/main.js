import '@fontsource/cormorant-garamond/latin-400.css';
import '@fontsource/cormorant-garamond/latin-400-italic.css';
import '@fontsource/cormorant-garamond/latin-600.css';
import '@fontsource/great-vibes/latin-400.css';
import '@fontsource/caveat/latin-500.css';
import './style.css';
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import Lenis from 'lenis';
const songUrl = './audio/our-song.mp3';

gsap.registerPlugin(ScrollTrigger);
const $ = (s, c = document) => c.querySelector(s);
const $$ = (s, c = document) => [...c.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
history.scrollRestoration = 'manual';
scrollTo(0, 0);

const lenis = calm ? null : new Lenis({ lerp: 0.09 });
if (lenis) {
  lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.add((t) => lenis.raf(t * 1000));
  lenis.stop();
}

/* ---------- music ---------- */
const song = new Audio(songUrl);
song.loop = true;
song.preload = 'auto';
const music = $('#music'), play = $('#play');
let chosePause = false;
const start = () => song.play().then(() => { play.hidden = true; }).catch(() => { play.hidden = false; });
const sync = () => {
  const on = !song.paused;
  music.classList.toggle('on', on);
  music.setAttribute('aria-pressed', on);
  music.setAttribute('aria-label', on ? 'Pause music' : 'Play music');
};
song.addEventListener('play', sync);
song.addEventListener('pause', sync);
start();
const firstTouch = (e) => {
  if (e.target.closest?.('#music, #play') || chosePause) return;
  if (song.paused) start();
};
['click', 'touchend', 'keydown'].forEach((n) => document.addEventListener(n, firstTouch, { passive: true }));
play.addEventListener('click', () => { chosePause = false; start(); });
music.addEventListener('click', () => {
  chosePause = !song.paused;
  chosePause ? song.pause() : start();
});

/* ---------- welcome ---------- */
gsap.from('#welcome > :not(.orb)', { y: 24, opacity: 0, stagger: 0.18, duration: 1.2, ease: 'power3.out' });
$('#open').addEventListener('click', () => {
  $('#open').disabled = true;
  burst(innerWidth / 2, innerHeight / 2, 45);
  gsap.timeline()
    .to('.envelope .seal', { scale: 0, rotate: 60, duration: 0.4, ease: 'back.in' })
    .to('.env-flap', { rotateX: 180, duration: 0.8, ease: 'power2.inOut' })
    .set('.env-flap', { zIndex: 0 })
    .to('.env-card', { yPercent: -62, duration: 1.1, ease: 'power3.out' })
    .to('#welcome > :not(.envelope,.orb)', { opacity: 0, duration: 0.5 }, '-=0.6')
    .to('.envelope', { scale: 1.7, opacity: 0, duration: 1.1, ease: 'power2.in' }, '+=0.5')
    .to('#welcome', { opacity: 0, duration: 0.8, onComplete: enter }, '-=0.4');
}, { once: true });

function enter() {
  $('#welcome').remove();
  document.body.classList.remove('locked');
  document.body.classList.add('opened');
  lenis?.start();
  ScrollTrigger.refresh();
}

/* ---------- scroll story ---------- */
$$('.rv').forEach((el) => gsap.from(el, {
  y: 36, opacity: 0, filter: 'blur(6px)', duration: 1.2, ease: 'power3.out', clearProps: 'filter',
  scrollTrigger: { trigger: el, start: 'top 90%', once: true },
}));

const counter = { v: 0 };
gsap.to(counter, {
  v: 730, duration: 2.6, ease: 'power2.out',
  onUpdate: () => { $('#days').textContent = Math.round(counter.v); },
  scrollTrigger: { trigger: '#days', start: 'top 85%', once: true },
});

$$('.polaroid').forEach((el, i) => gsap.from(el, {
  y: 90, x: i % 2 ? 40 : -40, rotate: i % 2 ? 14 : -14, opacity: 0, scale: 0.9, duration: 1.3, ease: 'power3.out',
  scrollTrigger: { trigger: el, start: 'top 92%', once: true },
}));

if (!calm) $$('.par').forEach((el) => gsap.fromTo(el, { yPercent: +el.dataset.speed }, {
  yPercent: -el.dataset.speed, ease: 'none',
  scrollTrigger: { trigger: el.parentElement, start: 'top bottom', end: 'bottom top', scrub: true },
}));

/* distance: the line draws itself, then a light travels along it */
const arc = $('#arc'), len = arc.getTotalLength(), spark = $('.spark');
gsap.set(arc, { strokeDasharray: len, strokeDashoffset: len });
const travel = { p: 0 };
gsap.to(travel, {
  p: 1, ease: 'none',
  onUpdate: () => {
    arc.style.strokeDashoffset = len * (1 - travel.p);
    const pt = arc.getPointAtLength(len * travel.p);
    spark.setAttribute('cx', pt.x); spark.setAttribute('cy', pt.y);
  },
  scrollTrigger: { trigger: '.map', start: 'top 80%', end: 'center 40%', scrub: 1 },
});
/* two separate photos drift together */
gsap.fromTo('.apart .left', { xPercent: -28 }, { xPercent: 4, ease: 'none', scrollTrigger: { trigger: '.apart', start: 'top 90%', end: 'center 45%', scrub: 1 } });
gsap.fromTo('.apart .right', { xPercent: 28 }, { xPercent: -4, ease: 'none', scrollTrigger: { trigger: '.apart', start: 'top 90%', end: 'center 45%', scrub: 1 } });

$$('.paths path').forEach((p) => {
  p.setAttribute('pathLength', 1);
  gsap.fromTo(p, { strokeDasharray: 1, strokeDashoffset: 1 }, {
    strokeDashoffset: 0, ease: 'none',
    scrollTrigger: { trigger: '#made-it', start: 'top 70%', end: 'bottom 85%', scrub: 1 },
  });
});

/* climax: four lines, one at a time */
const lines = $$('.sticky p');
const reel = gsap.timeline({ scrollTrigger: { trigger: '.reel', start: 'top top', end: 'bottom bottom', scrub: 0.6 } });
lines.forEach((l, i) => {
  reel.fromTo(l, { opacity: 0, scale: 0.85, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 1 });
  if (i < lines.length - 1) reel.to(l, { opacity: 0, scale: 1.12, y: -40, duration: 1 }, '+=0.5');
});
reel.to({}, { duration: 1 });
gsap.to('.rays', { opacity: 1, rotate: 40, ease: 'none', scrollTrigger: { trigger: '.reel', start: 'top top', end: 'bottom bottom', scrub: true } });

const date = $('.date');
date.innerHTML = [...date.textContent].map((c) => `<span aria-hidden="true">${c}</span>`).join('');
gsap.from('.date span', {
  yPercent: 110, rotateX: -90, opacity: 0, stagger: 0.09, duration: 1, ease: 'back.out(1.6)',
  scrollTrigger: { trigger: date, start: 'top 85%', once: true, onEnter: () => {
    const r = date.getBoundingClientRect(); burst(innerWidth / 2, r.top, 40);
  } },
});

const now = new Date();
const left = Math.round((Date.UTC(2027, 1, 5) - Date.UTC(now.getFullYear(), now.getMonth(), now.getDate())) / 864e5);
$('#countdown').textContent = left > 1 ? `${left} days to go, Inshallah` : left === 1 ? 'Tomorrow, Inshallah ♡' : left === 0 ? 'Today is the day ♡' : 'Our next chapter has begun ♡';

/* ---------- letter ---------- */
$('#seal').addEventListener('click', () => {
  const seal = $('#seal'), paper = $('#paper');
  seal.setAttribute('aria-expanded', 'true');
  gsap.timeline()
    .to('.mini-flap', { rotateX: 180, duration: 0.7 })
    .to(seal, { opacity: 0, y: 40, scale: 0.9, duration: 0.5, delay: 0.2 })
    .add(() => {
      seal.hidden = true; paper.hidden = false;
      gsap.from(paper, { scaleY: 0.08, opacity: 0, transformOrigin: 'top', duration: 1.1, ease: 'power3.out', onComplete: () => {
        ScrollTrigger.refresh();
        $$('.ink').forEach((p) => ScrollTrigger.create({
          trigger: p, start: 'top 88%', once: true, onEnter: () => queue(p),
        }));
      } });
    });
}, { once: true });
let writing = Promise.resolve();
function queue(p) { // each paragraph is "written" after the one before it
  writing = writing.then(() => new Promise((done) => {
    const d = Math.min(1.8, 0.35 + p.textContent.length / 110);
    gsap.to(p, { '--w': '130%', duration: calm ? 0 : d, ease: 'none' });
    setTimeout(done, calm ? 0 : d * 650);
  }));
}

/* ---------- lightbox ---------- */
const box = $('#lightbox');
const close = () => { box.hidden = true; lenis?.start(); document.body.classList.remove('locked'); };
$$('#little .polaroid').forEach((f) => {
  f.tabIndex = 0; f.setAttribute('role', 'button');
  const open = () => {
    $('img', box).src = $('img', f).src;
    $('p', box).textContent = $('figcaption', f).textContent;
    box.hidden = false; lenis?.stop(); document.body.classList.add('locked');
    gsap.fromTo($('img', box), { scale: 0.85, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.5 });
  };
  f.addEventListener('click', open);
  f.addEventListener('keydown', (e) => { if (e.key === 'Enter') open(); });
});
box.addEventListener('click', close);
addEventListener('keydown', (e) => { if (e.key === 'Escape' && !box.hidden) close(); });
$('#again').addEventListener('click', () => (lenis ? lenis.scrollTo(0, { duration: 3 }) : scrollTo({ top: 0 })));

/* ---------- floating hearts and sparkles ---------- */
const cv = $('#dust'), ctx = cv.getContext('2d');
let W, H;
const resize = () => {
  const d = Math.min(devicePixelRatio, 2);
  W = innerWidth; H = innerHeight; cv.width = W * d; cv.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0);
};
addEventListener('resize', resize); resize();
const make = (x = Math.random() * W, y = Math.random() * H) => ({
  x, y, s: 3 + Math.random() * 6, vx: (Math.random() - 0.5) * 0.2, vy: -0.12 - Math.random() * 0.3,
  t: Math.random() * 6, heart: Math.random() < 0.35, life: Infinity,
});
const bits = calm ? [] : Array.from({ length: innerWidth < 700 ? 22 : 40 }, () => make());
function burst(x, y, n) {
  if (calm) return;
  for (let i = 0; i < n; i++) {
    const a = Math.random() * 6.28, v = 1 + Math.random() * 4;
    bits.push({ ...make(x, y), vx: Math.cos(a) * v, vy: Math.sin(a) * v, life: 90 + Math.random() * 40 });
  }
}
(function draw() {
  ctx.clearRect(0, 0, W, H);
  for (let i = bits.length - 1; i >= 0; i--) {
    const b = bits[i];
    b.x += b.vx; b.y += b.vy; b.t += 0.02;
    if (b.life !== Infinity) { b.vx *= 0.97; b.vy *= 0.97; if (--b.life <= 0) { bits.splice(i, 1); continue; } }
    else if (b.y < -20) { b.y = H + 20; b.x = Math.random() * W; }
    ctx.globalAlpha = Math.min(1, b.life / 60) * (0.25 + 0.3 * Math.abs(Math.sin(b.t)));
    ctx.fillStyle = '#c29a5b';
    ctx.beginPath();
    const { x, y, s } = b;
    if (b.heart) {
      ctx.moveTo(x, y + s * 0.8);
      ctx.bezierCurveTo(x - s * 1.5, y - s * 0.2, x - s * 0.6, y - s * 1.2, x, y - s * 0.3);
      ctx.bezierCurveTo(x + s * 0.6, y - s * 1.2, x + s * 1.5, y - s * 0.2, x, y + s * 0.8);
    } else {
      ctx.moveTo(x, y - s);
      ctx.quadraticCurveTo(x, y, x + s, y); ctx.quadraticCurveTo(x, y, x, y + s);
      ctx.quadraticCurveTo(x, y, x - s, y); ctx.quadraticCurveTo(x, y, x, y - s);
    }
    ctx.fill();
  }
  requestAnimationFrame(draw);
})();
document.fonts.ready.then(() => ScrollTrigger.refresh());
addEventListener('load', () => ScrollTrigger.refresh());
