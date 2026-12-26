"""Builds index.html and more.html for fayth7.github.io (portfolio + services).
Run: ~/Tradingbots/bin/python3 build.py  -> writes ../index.html and ../more.html (folder _src is not published by GitHub Pages)"""
import html, os
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(H, "..")
R = 4350
WA = "https://wa.me/256789442144?text="
MAIL = "flexflakes@gmail.com"
e = html.escape

ICON = {
 "auto": '<path d="M4 7h10M4 12h7M4 17h10"/><circle cx="18" cy="7" r="2"/><circle cx="15" cy="12" r="2"/><circle cx="18" cy="17" r="2"/>',
 "web": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8M8 13h5"/>',
 "money": '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M10 18h4M9.5 9.5l2 2 3.5-4"/>',
 "post": '<path d="M3 10v4h3l6 4V6L6 10z"/><path d="M16 9a4 4 0 0 1 0 6M18.5 6.5a7.5 7.5 0 0 1 0 11"/>',
 "dash": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/><path d="M12.5 17l2.5-3 2 1.5 2-3"/>',
 "chart": '<path d="M3 20h18"/><path d="M5 16l4-5 4 3 6-8"/>',
 "server": '<rect x="3" y="4" width="18" height="7" rx="1.5"/><rect x="3" y="13" width="18" height="7" rx="1.5"/><path d="M7 7.5h.01M7 16.5h.01"/>',
 "pin": '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "form": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',
 "pages": '<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/>',
 "bundle": '<path d="M12 3l8 4v10l-8 4-8-4V7z"/><path d="M4 7l8 4 8-4M12 11v10"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "talk": '<path d="M4 5h16v11H9l-5 4z"/>',
 "code": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
 "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "rocket": '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2"/><path d="M9 15l-3-3c1.5-5 6-9 13-9 0 7-4 11.5-9 13z"/><circle cx="14.5" cy="9.5" r="1.5"/>',
 "wa": '<path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z"/><path d="M8.8 8.6c.3 2.8 3.1 5.6 6 6l1-1.3-1.8-1-.9.8c-1-.4-2.4-1.8-2.8-2.8l.8-.9-1-1.8z"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
def ic(k, cls="ic"):
    return (f'<span class="{cls}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg></span>')

CSS = r"""
.hstat{margin-top:34px;border-radius:24px;padding:22px 26px;background:linear-gradient(135deg,var(--d),var(--p));color:#fff}
.hsh{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px 16px}
.hsh small{color:var(--onm);font-size:13px}
.hsg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:16px}
.hsg div{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:16px;padding:16px 18px}
.hsg b{display:block;font:700 clamp(30px,3.4vw,42px)/1 "Bricolage Grotesque",sans-serif;color:#d7f5ea}
.hsg span{display:block;margin-top:8px;color:var(--onm);font-size:14px}
.hflow{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:22px;position:relative}
.hflow:before{content:"";position:absolute;top:27px;left:8%;right:8%;border-top:2px dashed var(--line)}
.hst{position:relative;display:flex;flex-direction:column;gap:6px}
.hst .ic{width:54px;height:54px;border-radius:50%;background:var(--card);border:2px solid var(--line);color:var(--c);box-shadow:0 0 0 7px var(--soft)}
.hst b{margin-top:10px;font-size:16.5px}
.hst span{color:var(--mut);font-size:14px;line-height:1.45}
@media (max-width:900px){.hsg{grid-template-columns:repeat(2,minmax(0,1fr))}.hflow{grid-template-columns:minmax(0,1fr)}.hflow:before{display:none}.hst{display:grid;grid-template-columns:54px 1fr;column-gap:14px}.hst .ic{grid-row:span 2}.hst b{margin-top:4px}}
.plink+.plink{margin-top:6px}
.steps.go:before{transform-origin:left;transform:scaleX(0);transition:transform 1.6s ease}
.steps.go.on:before{transform:scaleX(1)}
.steps.go>div{opacity:.35;transform:translateY(14px);transition:opacity .5s,transform .5s}
.steps.go.on>div{opacity:1;transform:none}
.steps.go.on>div:nth-child(2){transition-delay:.4s}.steps.go.on>div:nth-child(3){transition-delay:.8s}.steps.go.on>div:nth-child(4){transition-delay:1.2s}
.steps.go>div .ic{transition:background .4s,color .4s,border-color .4s}
.steps.go.on>div .ic{background:var(--c);color:#fff;border-color:var(--c)}
.steps.go.on>div:nth-child(2) .ic{transition-delay:.4s}.steps.go.on>div:nth-child(3) .ic{transition-delay:.8s}.steps.go.on>div:nth-child(4) .ic{transition-delay:1.2s}
@media (prefers-reduced-motion:reduce){.steps.go:before,.steps.go>div,.steps.go>div .ic{transition:none}}

:root{color-scheme:light dark;
 --d:#00463c;--d2:#03382f;--p:#0f5a4e;--p2:#11695b;--p3:#0a4a40;--l:#e6f5c8;--c:#ff6f59;--ci:#2a0d07;--k1:#f4fbe6;--k2:#c9e89a;--onm:#cfe5dd;
 --bg:light-dark(#ffffff,#0b1512);--soft:light-dark(#f3f7f4,#111d19);--card:light-dark(#ffffff,#15231f);--ink:light-dark(#10201c,#e8f0ec);--mut:light-dark(#4a5c57,#9fb3ad);--line:light-dark(#dfe7e3,#22332e)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:76px}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.6 "Plus Jakarta Sans",system-ui,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:"Bricolage Grotesque","Plus Jakarta Sans",sans-serif;font-weight:700;line-height:1.08;margin:0;letter-spacing:-.015em}
h2{font-size:clamp(30px,4.2vw,48px)}h3{font-size:20px}
a{color:inherit}img{max-width:100%;display:block}
.w{max-width:1240px;margin:0 auto;padding:0 max(5vw,16px)}
.band{padding:clamp(56px,8vw,112px) 0}
.dark{background:var(--d);color:#fff}.dark .lead{color:var(--onm)}
.deep{background:var(--d2);color:#fff}.deep .lead{color:var(--onm)}
.soft{background:var(--soft)}
.lead{color:var(--mut);font-size:18px;max-width:40em;margin:14px 0 0}
.over{display:inline-flex;align-items:center;gap:8px;font-weight:600;font-size:14px;color:var(--c);margin-bottom:12px}
.dark .over,.deep .over{color:var(--l)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 24px;border-radius:999px;font-weight:600;text-decoration:none;border:2px solid transparent;cursor:pointer;font-size:16px;white-space:nowrap;transition:transform .15s,background .15s}
button.btn{font:600 16px "Plus Jakarta Sans",sans-serif}.btn:hover{transform:translateY(-2px)}.btn:focus-visible,a:focus-visible,summary:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--c);outline-offset:3px}
.b1{background:var(--c);color:var(--ci)}.b2{background:#fff;color:var(--d)}.b3{border-color:var(--l);color:#fff;background:transparent}.bwa{background:#25d366;color:#06301a}
.btn .ic2{display:inline-flex}.btn svg{width:19px;height:19px}
/* nav */
nav.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--d) 88%,transparent);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid rgba(255,255,255,.08)}
nav.top .w{display:flex;align-items:center;gap:22px;height:68px}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font:700 19px "Bricolage Grotesque",sans-serif;margin-right:auto}
.brand i{width:30px;height:30px;border-radius:9px;background:var(--l);display:grid;place-items:center}
.brand i b{width:10px;height:10px;border-radius:50%;background:var(--d);box-shadow:0 0 0 4px color-mix(in srgb,var(--d) 25%,transparent)}
.brand small{font:500 13px "Plus Jakarta Sans",sans-serif;color:var(--onm)}
nav.top .lk{display:flex;gap:22px}nav.top .lk a{color:var(--onm);text-decoration:none;font-size:15px;font-weight:500}nav.top .lk a:hover{color:#fff}
nav.top .btn{min-height:40px;padding:0 18px;font-size:15px}
@media(max-width:860px){nav.top .lk{display:none}.brand small{display:none}}
/* hero */
.hero{background:var(--d);color:#fff;position:relative;overflow:hidden}
.hero:before{content:"";position:absolute;inset:0;background:radial-gradient(60% 70% at 85% 30%,color-mix(in srgb,var(--l) 14%,transparent),transparent 70%),radial-gradient(40% 50% at 0% 100%,color-mix(in srgb,var(--c) 12%,transparent),transparent 70%);pointer-events:none}
.hero .w{position:relative}
.hg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.12fr);gap:40px;align-items:center;padding:clamp(40px,6vw,84px) 0 clamp(32px,4vw,56px)}
.hero h1{font-size:clamp(34px,4.6vw,56px);letter-spacing:-.025em}
.hero p.sub{color:var(--onm);font-size:18.5px;max-width:33em;margin:22px 0 0}
.avail{display:inline-flex;align-items:center;gap:10px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.06);border-radius:999px;padding:7px 14px 7px 10px;font-size:14px;color:var(--onm);margin-bottom:22px}
.avail i{width:9px;height:9px;border-radius:50%;background:#3ddc84;box-shadow:0 0 0 0 #3ddc8488;animation:ping 2s infinite}
@keyframes ping{70%{box-shadow:0 0 0 9px #3ddc8400}100%{box-shadow:0 0 0 0 #3ddc8400}}
.hb{display:flex;gap:12px;margin-top:30px;flex-wrap:wrap}
.figs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid rgba(255,255,255,.12);padding:26px 0 34px}
.figs div{padding:0 18px;border-left:1px solid rgba(255,255,255,.12)}.figs div:first-child{border-left:0;padding-left:0}
.figs b{display:block;font:700 clamp(26px,3vw,36px)/1.1 "Bricolage Grotesque",sans-serif;color:var(--l)}
.figs span{font-size:14px;color:var(--onm)}
@media(max-width:900px){.hg{grid-template-columns:minmax(0,1fr)}.figs{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:20px}.figs div:nth-child(3){border-left:0;padding-left:0}}
@media(max-width:420px){.hb .btn{flex:1;padding:0 12px}}
/* marquee */
.mq{background:var(--d2);color:var(--onm);overflow:hidden;border-top:1px solid rgba(255,255,255,.06);padding:18px 0}
.mq .tr{display:flex;width:max-content;gap:44px;animation:mq 45s linear infinite}
.mq span{font:600 16px "Bricolage Grotesque",sans-serif;white-space:nowrap;display:flex;align-items:center;gap:44px}
.mq span:after{content:"";width:6px;height:6px;border-radius:50%;background:var(--c)}
@keyframes mq{to{transform:translateX(-50%)}}
/* work */
.case{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(28px,5vw,64px);align-items:center;margin-top:44px}
.browser{border-radius:14px;background:var(--card);box-shadow:0 30px 60px -20px rgba(0,0,0,.35),0 0 0 1px var(--line);overflow:hidden;transform:perspective(1400px) rotateY(4deg);transition:transform .4s}
.browser:hover{transform:none}
.bar{display:flex;align-items:center;gap:7px;padding:11px 14px;background:var(--soft);border-bottom:1px solid var(--line)}
.bar i{width:11px;height:11px;border-radius:50%;background:#ff5f57}.bar i:nth-child(2){background:#febc2e}.bar i:nth-child(3){background:#28c840}
.browser img{width:100%;height:auto;aspect-ratio:16/11;object-fit:cover;object-position:top}
.bar span{margin-left:12px;flex:1;max-width:280px;background:var(--bg);border-radius:6px;padding:3px 12px;font-size:13px;color:var(--mut)}
.feats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 24px;margin-top:24px}
.feats>div{display:flex;gap:12px}
.feats .ck{flex:none;width:26px;height:26px;border-radius:50%;background:color-mix(in srgb,var(--c) 16%,transparent);color:var(--c);display:grid;place-items:center;margin-top:2px}
.feats .ck svg{width:15px;height:15px}
.feats b{display:block;font-size:15.5px}.feats p{margin:2px 0 0;color:var(--mut);font-size:14.5px;line-height:1.5}
.feats.f3{grid-template-columns:repeat(3,minmax(0,1fr));margin-top:44px}
@media(max-width:960px){.feats.f3{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:680px){.feats.f3{grid-template-columns:minmax(0,1fr)}}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.tags span{font-size:13px;font-weight:600;padding:5px 11px;border-radius:999px;background:var(--soft);border:1px solid var(--line);color:var(--mut)}
.deep .tags span{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14);color:var(--onm)}
.orc{border-radius:28px;padding:clamp(24px,4vw,52px);margin-top:44px}
.orc .case{margin-top:0}
.hyt{margin-top:clamp(56px,7vw,96px)}
.case h3{font-size:clamp(26px,3vw,34px)}
.case .lead{font-size:17px}
.lnk{display:inline-flex;align-items:center;gap:6px;font-weight:600;color:var(--c);text-decoration:none;margin-top:18px}.lnk svg{width:18px;height:18px}
.deep .feats p{color:var(--onm)}.deep .feats .ck{background:color-mix(in srgb,var(--l) 16%,transparent);color:var(--l)}
/* red orchid flow visual */
.flowv{background:linear-gradient(160deg,var(--p),var(--p3));border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:26px;box-shadow:0 30px 60px -24px rgba(0,0,0,.5)}
.st{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;position:relative;padding-bottom:20px}
.st:not(:last-of-type):before{content:"";position:absolute;left:21px;top:46px;bottom:0;border-left:2px dashed color-mix(in srgb,var(--l) 45%,transparent)}
.st .ic{width:44px;height:44px;border-radius:12px;background:var(--l);color:var(--d);display:grid;place-items:center}.st .ic svg{width:22px;height:22px}
.st b{display:block;color:#fff;margin-top:2px}.st span{color:var(--onm);font-size:14.5px}
.sms{margin:4px 0 0 58px;background:#fff;color:#1d2b27;border-radius:16px 16px 16px 4px;padding:12px 14px;font-size:14px;box-shadow:0 10px 24px -10px rgba(0,0,0,.4)}
.sms small{display:block;color:#6b7a76;font-size:12.5px;margin-top:4px}
/* live demos */
.demos{margin-top:clamp(36px,5vw,56px);padding-top:clamp(32px,4vw,48px);border-top:1px solid rgba(255,255,255,.12)}
.hd2{display:flex;flex-wrap:wrap;align-items:end;justify-content:space-between;gap:10px 24px}
.hd2 h4{margin:10px 0 0;font:700 clamp(26px,3vw,36px)/1.1 "Bricolage Grotesque",sans-serif;color:#fff}
.demos.dk{background:radial-gradient(120% 120% at 0% 0%,var(--p),var(--d));border:0;border-radius:28px;padding:clamp(24px,4vw,44px)}
.demos.dk .dg{grid-template-columns:minmax(0,1fr)}
.demos.dk .dm .shot{height:clamp(220px,30vw,380px)}
.demos.dk .dm .lap{left:10%;right:10%}
.ph3w{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;text-decoration:none;color:#fff;perspective:1400px;min-height:520px}
.ph3{position:relative;width:232px;height:480px;transform-style:preserve-3d;animation:ph3spin 11s cubic-bezier(.45,.05,.35,1) infinite}
.ph3w:hover .ph3{animation-play-state:paused}
.ph3 .f{position:absolute;inset:0;border-radius:38px;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden}
.ph3 .fr{background:#0d1110;padding:9px;box-shadow:inset 0 0 0 2px #2b3a36,0 30px 60px -20px rgba(0,0,0,.7)}
.ph3 .fr img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:30px;display:block}
.ph3 .fr:before{content:"";position:absolute;top:17px;left:50%;width:62px;height:16px;margin-left:-31px;border-radius:10px;background:#0d1110;z-index:2}
.ph3 .fr:after{content:"";position:absolute;inset:0;border-radius:38px;background:linear-gradient(115deg,rgba(255,255,255,.18),transparent 38%,transparent 62%,rgba(255,255,255,.07));pointer-events:none}
.ph3 .bk{transform:rotateY(180deg);background:linear-gradient(150deg,#1d6b5c,#062e27);box-shadow:inset 0 0 0 2px #2b3a36;display:flex;align-items:center;justify-content:center}
.ph3 .bk i{position:absolute;top:22px;left:22px;width:64px;height:64px;border-radius:18px;background:rgba(0,0,0,.35);box-shadow:inset 0 0 0 2px rgba(255,255,255,.12)}
.ph3 .bk b{font:700 22px "Bricolage Grotesque",sans-serif;color:#d7f5ea;letter-spacing:.01em}
.ph3 .ed{position:absolute;top:10px;bottom:10px;left:50%;width:12px;margin-left:-6px;background:linear-gradient(#24332f,#101816);transform:rotateY(90deg) translateZ(116px);border-radius:6px}
.ph3 .ed.r{transform:rotateY(-90deg) translateZ(116px)}
.ph3sh{width:180px;height:18px;border-radius:50%;background:radial-gradient(rgba(0,0,0,.55),transparent 70%);animation:ph3sh 11s cubic-bezier(.45,.05,.35,1) infinite}
.ph3w small{color:var(--onm);font-size:14px;opacity:.9}
@keyframes ph3spin{0%{transform:rotateY(-18deg) rotateX(6deg) translateY(0)}30%{transform:rotateY(18deg) rotateX(4deg) translateY(-10px)}55%{transform:rotateY(-18deg) rotateX(6deg) translateY(0)}75%{transform:rotateY(-18deg) rotateX(6deg) translateY(-6px)}100%{transform:rotateY(342deg) rotateX(6deg) translateY(0)}}
@keyframes ph3sh{0%,55%,100%{transform:scaleX(1);opacity:.9}30%,75%{transform:scaleX(.85);opacity:.6}}
@media (prefers-reduced-motion:reduce){.ph3,.ph3sh{animation:none}.ph3{transform:rotateY(-12deg)}}
@media (max-width:760px){.ph3w{min-height:0;padding:10px 0 6px}}
.hd2 p{margin:0;color:var(--onm);font-size:15.5px;max-width:26em}
.livep{display:inline-flex;align-items:center;gap:8px;background:color-mix(in srgb,#3ddc84 16%,transparent);color:#8ff0bb;border:1px solid color-mix(in srgb,#3ddc84 40%,transparent);border-radius:999px;padding:4px 12px;font-size:13px;font-weight:600}
.livep i,.dm .lv i,.tryd i{width:8px;height:8px;border-radius:50%;background:#3ddc84;animation:ping 2s infinite}
.dg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:28px}
.dm{position:relative;display:flex;flex-direction:column;border-radius:22px;overflow:hidden;text-decoration:none;color:#fff;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.13);transition:transform .25s,border-color .25s,box-shadow .25s}
.dm:hover{transform:translateY(-6px);border-color:var(--l);box-shadow:0 30px 60px -28px rgba(0,0,0,.7)}
.dm .shot{position:relative;height:clamp(200px,22vw,270px);overflow:hidden;background:radial-gradient(120% 90% at 50% 0%,color-mix(in srgb,var(--l) 26%,var(--p)),var(--p3))}
.dm .lap{position:absolute;left:7%;right:7%;top:26px;border-radius:10px 10px 0 0;overflow:hidden;background:#fff;box-shadow:0 20px 40px -12px rgba(0,0,0,.55);transition:transform .35s}
.dm .lap .bar{padding:7px 10px;gap:5px}.dm .lap .bar i{width:8px;height:8px}.dm .lap .bar span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:11px;padding:1px 9px;max-width:220px;color:#5b6d68;background:#fff}
.dm .lap .bar{background:#eef2f0;border-color:#dfe7e3}
.dm img{width:100%;height:auto}
.dm:hover .lap{transform:translateY(-8px) scale(1.02)}
.dm .ph{position:absolute;top:24px;width:46%;max-width:190px;border-radius:26px;padding:7px;background:#0d1110;box-shadow:0 24px 40px -14px rgba(0,0,0,.65);transition:transform .35s}
.dm .ph img{border-radius:20px}
.dm .ph:before{content:"";position:absolute;top:13px;left:50%;width:44px;height:6px;margin-left:-22px;border-radius:6px;background:#000;z-index:1}
.dm .ph.a{left:50%;transform:translateX(-50%)}
.dm:hover .ph.a{transform:translateX(-50%) translateY(-8px)}
.dm .lv{position:absolute;top:14px;right:14px;z-index:2;display:inline-flex;align-items:center;gap:7px;background:rgba(0,0,0,.55);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);color:#fff;font-size:12.5px;font-weight:600;padding:5px 11px;border-radius:999px}
.dm .dt{padding:20px 22px 22px;display:flex;flex-direction:column;gap:6px;flex:1}
.dm .dt b{font:700 21px "Bricolage Grotesque",sans-serif}
.dm .dt span{color:var(--onm);font-size:15px;line-height:1.5}
.dm .ft2{margin-top:auto;padding-top:12px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px}
.dm .ft2 small{color:var(--onm);opacity:.8;font-size:13px}
.dm .go{display:inline-flex;align-items:center;gap:6px;background:var(--l);color:var(--d);font-weight:700;font-size:14.5px;padding:9px 16px;border-radius:999px;white-space:nowrap;transition:gap .2s}
.dm:hover .go{gap:10px}.dm .go svg{width:16px;height:16px}
.dm .dt .go{color:var(--d)}.dm.hot .dt .go{background:var(--c);color:var(--ci)}
.dm .ft2 small{white-space:nowrap}
.dm.side .ph{top:52px}
.dg .row2{grid-column:1/-1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.dm.side{flex-direction:row}
.dm.side .shot{width:44%;flex:none;height:auto;min-height:300px}
.dm.side .ph{width:72%;max-width:180px}
.tryd{display:inline-flex;align-items:center;gap:10px;margin-top:22px;color:var(--l);font-weight:600;font-size:15px;text-decoration:none;border-bottom:1px solid color-mix(in srgb,var(--l) 40%,transparent);padding:6px 0}
.tryd:hover{border-color:var(--l)}
.plink{display:inline-flex;align-items:center;gap:6px;margin-top:12px;font-weight:600;color:var(--l);text-decoration:none}.plink:hover{text-decoration:underline}
.sv .plink{color:var(--c);margin:-6px 0 16px}
@media(max-width:900px){.dg,.dg .row2{grid-template-columns:minmax(0,1fr)}}
@media(max-width:480px){.dm.side{flex-direction:column}.dm.side .shot{width:auto;min-height:0;height:280px}.dm.side .ph{width:52%}}
/* services */
.svc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:44px}
.sv{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px;display:flex;flex-direction:column;transition:transform .2s,box-shadow .2s}
.sv:hover{transform:translateY(-4px);box-shadow:0 22px 44px -22px rgba(0,0,0,.3)}
.ic{display:inline-grid;place-items:center;width:48px;height:48px;border-radius:14px;background:color-mix(in srgb,var(--d) 10%,var(--card));color:var(--d)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .sv .ic{color:var(--l)}}:root[data-theme=dark] .sv .ic{color:var(--l)}
.ic svg{width:25px;height:25px}
.sv h3{margin:16px 0 6px}.sv p{margin:0 0 14px;color:var(--mut);font-size:15px}
.sv ul{list-style:none;margin:0 0 18px;padding:0;font-size:15px}
.sv li{padding-left:24px;position:relative;margin:6px 0}.sv li:before{content:"";position:absolute;left:2px;top:9px;width:10px;height:6px;border-left:2px solid var(--c);border-bottom:2px solid var(--c);transform:rotate(-45deg)}
.pr{margin-top:auto;padding-top:16px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:2px 12px}
.pr b{font:700 22px "Bricolage Grotesque",sans-serif;white-space:nowrap}.pr small{font-size:13px;color:var(--mut);font-weight:500;margin-right:4px}.pr span{color:var(--mut);font-size:14px}
.sv.ft{grid-column:1/-1;background:var(--d);color:#fff;border:0;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:10px 48px;padding:clamp(26px,4vw,40px);position:relative;overflow:hidden}
.sv.ft:after{content:"";position:absolute;right:-80px;top:-80px;width:280px;height:280px;border-radius:50%;background:radial-gradient(color-mix(in srgb,var(--l) 22%,transparent),transparent 70%)}
.sv.ft .ic{background:var(--l);color:var(--d)}.sv.ft h3{font-size:clamp(24px,3vw,32px)}.sv.ft p{color:var(--onm)}
.sv.ft ul{font-size:16px;align-self:center;position:relative;z-index:1}.sv.ft li:before{border-color:var(--l)}
.sv.ft .pr{grid-column:1/-1;border-color:rgba(255,255,255,.15)}.sv.ft .pr span,.sv.ft .pr small{color:var(--onm)}.sv.ft .pr b{font-size:28px;color:var(--l)}
.pill{display:inline-block;background:var(--c);color:var(--ci);font:600 12.5px "Plus Jakarta Sans",sans-serif;padding:4px 11px;border-radius:999px;vertical-align:middle;margin-left:8px}
.proof{font-size:14.5px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);border-radius:12px;padding:12px 14px;margin-top:14px}
.note{color:var(--mut);font-size:14.5px;margin-top:22px}
.svcact{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:26px}
.svcact .more{font-weight:600;color:var(--ink);text-decoration:underline;text-underline-offset:4px;padding:12px 6px}
@media(max-width:960px){.svc{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:680px){.svc{grid-template-columns:minmax(0,1fr)}.sv.ft{grid-template-columns:minmax(0,1fr)}.case{grid-template-columns:minmax(0,1fr)}.feats{grid-template-columns:minmax(0,1fr)}.browser{transform:none}}
/* process */
.steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;margin-top:48px;position:relative}
.steps:before{content:"";position:absolute;top:31px;left:6%;right:6%;border-top:2px dashed var(--line)}
.steps div{position:relative}
.steps .ic{width:64px;height:64px;border-radius:50%;background:var(--card);border:2px solid var(--line);color:var(--c);box-shadow:0 0 0 8px var(--soft)}
.steps h3{margin:18px 0 6px;font-size:19px}.steps p{margin:0;color:var(--mut);font-size:15px}
.why{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:56px}
.why div{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px}
.why b{display:block;font:700 19px "Bricolage Grotesque",sans-serif;margin-bottom:6px}.why span{color:var(--mut);font-size:15px}
@media(max-width:860px){.steps{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:34px}.steps:before{display:none}.why{grid-template-columns:minmax(0,1fr)}}
@media(max-width:480px){.steps{grid-template-columns:minmax(0,1fr)}}
/* faq */
.fq{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:48px;align-items:start}
details{border-bottom:1px solid var(--line);padding:4px 0}
summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:18px 0;font:600 18px "Bricolage Grotesque",sans-serif;min-height:44px}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--soft);font:500 22px "Plus Jakarta Sans",sans-serif;transition:transform .2s}
details[open] summary:after{transform:rotate(45deg);background:var(--c);color:var(--ci)}
details p{margin:0 0 18px;color:var(--mut);max-width:40em}
@media(max-width:860px){.fq{grid-template-columns:minmax(0,1fr);gap:20px}}
/* booking */
.bk{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(28px,5vw,64px);align-items:center}
.bk .direct{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.bk .reach{margin-top:16px;font-size:14px;color:var(--onm);opacity:.8}
.form{background:var(--card);color:var(--ink);border-radius:22px;padding:clamp(22px,3vw,32px);box-shadow:0 40px 80px -30px rgba(0,0,0,.5);display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.form h3{grid-column:1/-1;font-size:22px}
.form label{display:flex;flex-direction:column;gap:6px;font-weight:600;font-size:14px}
.form select,.form input{font:16px "Plus Jakarta Sans",sans-serif;padding:0 14px;min-height:48px;border:1px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink)}
.form .full{grid-column:1/-1}
.form .row{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:10px}.form .row .btn{flex:1}
.form .msg{grid-column:1/-1;margin:0;color:var(--mut);font-size:14px;min-height:1.2em}
.form .hrs{grid-column:1/-1;margin:-6px 0 0;color:var(--mut);font-size:14px}
@media(max-width:860px){.bk{grid-template-columns:minmax(0,1fr)}}
@media(max-width:480px){.form{grid-template-columns:minmax(0,1fr)}}
/* footer */
footer{background:var(--d2);color:var(--onm);padding:56px 0 28px;font-size:15px}
footer .g{display:grid;grid-template-columns:minmax(0,1.4fr) repeat(3,minmax(0,1fr));gap:32px}
footer h4{color:#fff;font:600 15px "Plus Jakarta Sans",sans-serif;margin:0 0 12px}
footer a{display:block;color:var(--onm);text-decoration:none;margin:6px 0}footer a:hover{color:#fff}
footer .brand{margin-bottom:12px}
footer .cp{border-top:1px solid rgba(255,255,255,.1);margin-top:40px;padding-top:20px;font-size:13.5px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px}
@media(max-width:760px){footer .g{grid-template-columns:repeat(2,minmax(0,1fr))}footer .g>div:first-child{grid-column:1/-1}}
/* hero diagram pop-ups */
.hwrap{position:relative}
.hhint{margin:6px 0 0;text-align:center;font-size:13px;color:var(--onm);opacity:.85}
.hpop{position:absolute;z-index:20;width:300px;background:#fff;color:#1d2420;border-radius:18px;padding:18px 18px 16px;box-shadow:0 18px 50px rgba(0,0,0,.35);
 opacity:0;transform:translateY(8px) scale(.94);transform-origin:var(--ox,50%) var(--oy,0);transition:opacity .22s ease,transform .25s cubic-bezier(.2,.9,.3,1.25);pointer-events:none}
.hpop.show{opacity:1;transform:none;pointer-events:auto}
.hpop b{display:block;font:700 17px "Bricolage Grotesque",sans-serif;color:var(--d);margin:0 26px 6px 0}
.hpop p{margin:0 0 12px;font-size:14px;line-height:1.5;color:#3c4741}
.hpop .uc{background:color-mix(in srgb,var(--l) 30%,#fff);border-radius:12px;padding:10px 12px;font-size:13.5px;line-height:1.45;color:#26302b}
.hpop .uc span{display:block;font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--d);margin-bottom:3px}
.hpop a{display:inline-flex;align-items:center;gap:6px;margin-top:12px;font-weight:700;font-size:14px;color:#fff;background:var(--d);padding:9px 14px;border-radius:999px;text-decoration:none}
.hpop a:hover{background:var(--p)}
.hpop .x{position:absolute;top:10px;right:10px;width:28px;height:28px;border:0;border-radius:50%;background:#eef1ee;color:#33403a;font-size:17px;line-height:1;cursor:pointer}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}.mq .tr{flex-wrap:wrap;width:auto}}
"""

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://fayth7.github.io/shots/portfolio-1600x1200.png">
<meta name="theme-color" content="#00463c">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
"""

def nav(base=""):
    links = [("Work", "#work"), ("Services", "#services"), ("Process", "#process"), ("FAQ", "#faq")]
    lk = "".join(f'<a href="{base}{h}">{t}</a>' for t, h in links)
    return f'''<nav class="top"><div class="w">
 <a class="brand" href="{base or '#'}"><i><b></b></i>Faith Ampwera<small>· automation engineer</small></a>
 <div class="lk">{lk}</div>
 <a class="btn b1" href="{base}#book">Book a call</a>
</div></nav>
'''

def footer(base=""):
    return f'''<footer><div class="w">
 <div class="g">
  <div><a class="brand" href="{base or '#'}"><i><b></b></i>Faith Ampwera</a><p style="margin:0;max-width:26em">Freelance developer in Kampala building business automation, payment systems, ERP, dashboards and the servers they run on.</p></div>
  <div><h4>Services</h4><a href="{base}#services">Business automation</a><a href="{base}#services">Websites and chatbots</a><a href="{base}#services">Dashboards</a><a href="more.html">Get your business online</a></div>
  <div><h4>Work</h4><a href="{base}#orchid">Red Orchid ERP</a><a href="{base}#demos">Live ERP demos</a><a href="{base}#work">Hytyde</a><a href="{base}#bots-demo">Bot dashboard demo</a><a href="{base}#process">How I work</a></div>
  <div><h4>Contact</h4><a href="mailto:{MAIL}">{MAIL}</a><a href="{WA}Hello" target="_blank" rel="noopener">WhatsApp <span style="white-space:nowrap">+256 789 442144</span></a><a href="{base}#book">Book a call</a></div>
 </div>
 <div class="cp"><span>© 2026 Faith Ampwera</span><span>Live work: hytyde.io · Red Orchid demos · bot dashboard demo</span></div>
</div></footer>
'''

def price(usd=None, ugx=None, tail=""):
    if usd is not None:
        return f'<div class="pr"><b><small>from</small>UGX {usd*R:,}</b><span>${usd} · {e(tail)}</span></div>'
    return f'<div class="pr"><b>UGX {ugx:,}</b><span>about ${round(ugx/R)} · {e(tail)}</span></div>'

def card(k, t, d, pts, pr):
    li = "".join(f"<li>{e(x)}</li>" for x in pts)
    demo = {"Dashboards": '<a class="plink" href="#demos">Red Orchid dashboard demos →</a><a class="plink" href="#bots-demo">Bot control dashboard demo →</a>',
            "Custom crypto trading bot": '<a class="plink" href="#bots-demo">Try the bot control dashboard demo →</a>'}.get(t, "")
    return f'<div class="sv">{ic(k)}<h3>{e(t)}</h3><p>{e(d)}</p>{"<ul>"+li+"</ul>" if pts else ""}{demo}{pr}</div>'

SERV = [
 ("web", "Business website", "A fast, mobile-friendly website for your business, ready for Google search.", ["Your own domain (.co.ug or .com)", "WhatsApp and call buttons", "Google Maps location and contact form"], 200, "5–10 days"),
 ("chat", "Custom chatbot", "A chatbot on WhatsApp or your website that answers customers day and night.", ["Trained on your prices, products and FAQs", "Takes orders and bookings", "Hands over to a person when needed"], 250, "7–14 days"),
 ("dash", "Dashboards", "Your business in a snapshot: all your business information in one place.", ["Sales, payments, stock and staff in one view", "Download statements and sheets in one click", "Live figures on your phone and computer"], 500, "priced per project"),
 ("money", "Mobile money payments", "Payments matched to customers by phone number, with no one typing them in.", ["SMS receipts and late reminders", "A screen for unmatched payments", "Balances updated in your system"], 300, "10–14 days"),
 ("post", "Automatic social media posts", "Posts built from your website, shop or data, on a schedule or when something happens.", ["X, Telegram and more", "Rotating wording and hashtags", "Runs on its own, easy to pause"], 60, "3–7 days"),
 ("chart", "Custom crypto trading bot", "Your strategy coded for Binance or Bybit, tested on past prices, then run for you.", ["Paper trading first", "Stop-loss and risk limits", "Trade-only keys, withdrawals off"], 150, "5–14 days"),
]
STACK = ["Python", "FastAPI", "React", "JavaScript", "ERPNext", "Frappe", "MariaDB", "PostgreSQL", "Docker", "nginx", "Linux", "systemd",
         "Mobile money APIs", "SMS gateways", "Binance API", "Bybit API", "OKX API", "Telegram bots", "X API", "asyncio", "pytest", "Google Cloud"]
STEPS = [("talk", "Understand your goal", "We agree exactly what it should do. You share the accounts or data it needs, and I show you how to create safe, limited keys."),
         ("code", "Build and test safely", "I build it and test it in a safe mode first, with test posts, paper trading or sample payments, so nothing real is touched."),
         ("eye", "Review together", "You check the results and ask for changes. Revisions are included in your package."),
         ("rocket", "Launch and support", "I switch it on, set it to run 24/7 with automatic restarts, and give you a short guide. I stay on hand for changes.")]
WHY = [("One engineer, start to finish", "The person you talk to is the person who builds it, sets it up and supports it."),
       ("Built on proven systems", "Payments, customer apps and trading systems already in daily use with real businesses and real money."),
       ("Keeps working after launch", "Automatic restarts, alerts and a simple guide, plus help when you need changes.")]
FAQ = [("How much will my project cost?", "The prices on this page are starting points. After a short call I send a clear quote for exactly what you need, before any work starts."),
       ("How long does it take?", "Small setups take days; websites and chatbots one to two weeks; full business systems and dashboards are planned in stages, so you see working parts early."),
       ("Do I need to be technical?", "No. I handle the technical side and explain things in plain words. You get a short guide for day-to-day use."),
       ("Can you work with the system I already use?", "Usually, yes: spreadsheets, databases, ERPNext, mobile money gateways and SMS providers can all be connected. Tell me what you use on the call."),
       ("What happens after launch?", "Your system runs on its own with automatic restarts and alerts. I stay available for fixes and changes, and bigger additions are quoted separately. If you'd like me to look after it day to day, we can agree a monthly retainer."),
       ("Do you work with clients outside Uganda?", "Yes. Calls are online, and I work with clients anywhere. Prices are shown in shillings with the dollar amount beside them.")]

def services_section():
    ft = f'''<div class="sv ft"><div>{ic("auto")}<h3 style="margin-top:16px">Business automation <span class="pill">Full system</span></h3>
  <p style="margin-top:8px">Your daily operations running on their own: who paid, how much, for what, and what happens next.</p>
  <p class="proof">Built for Red Orchid, a motorcycle lease business: payments matched to riders automatically, nightly charges, SMS reminders and repossessions. In daily use.</p><a class="plink" href="#demos">Try the Red Orchid demos →</a></div>
  <ul><li>Payment cycles: every payment matched to the right payer</li><li>Custom apps for your staff, agents and customers</li><li>Stock taking and inventory</li><li>Product catalogue and online shop with checkout</li><li>Reports, statements and reminders by SMS</li></ul>
  {price(500, tail="priced per project")}</div>'''
    cards = "".join(card(k, t, d, p, price(u, tail=dd)) for k, t, d, p, u, dd in SERV)
    return f'''<section class="band soft" id="services"><div class="w">
 <div class="over">Services</div>
 <h2>What I can do for your business</h2>
 <p class="lead">Business automation made easier. From putting your business in front of the world online to running payments, stock and sales on autopilot: I build it, set it up and keep it running.</p>
 <div class="svc">{ft}{cards}</div>
 <p class="note">Every project is quoted after a short chat; prices shown are starting points. For trading bots I code your strategy; I don't promise profits.</p>
 <div class="svcact"><a class="btn b1" href="#book">Book a free call</a><a class="btn bwa" href="{WA}Hello%2C%20I%27m%20interested%20in%20your%20services" target="_blank" rel="noopener">{ic("wa","ic2")}Chat on WhatsApp</a><a class="more" href="more.html">See more services →</a></div>
</div></section>
'''

HERO_POP = """<script>
(()=>{const D={
core:{t:"Custom virtual services, 24/7",w:"Software built for your business that runs on a server around the clock, so work keeps moving while you sleep.",i:"Finance",u:"A trading platform runs automated bots day and night and publishes every result as it happens.",h:"#work"},
pay:{t:"Payment integration",w:"Mobile money and card payments go straight into your system: matched to the right customer, with receipts and records updated automatically.",i:"Lease and transport",u:"A motorbike lease company collects daily mobile money from riders; each payment lands on the right account and an SMS receipt goes out.",h:"#orchid"},
cloud:{t:"Cloud services",w:"Your systems hosted on secure cloud servers, backed up, monitored and kept running 24/7, with no machine in your office to look after.",i:"Retail",u:"An online shop's website and stock system stay up through busy sales days, with daily backups if anything goes wrong.",h:"#work"},
api:{t:"APIs",w:"Connections that let your apps talk to each other, so information moves on its own instead of being typed in twice.",i:"Education",u:"A school links fee payments to student records, and parents get an SMS the moment a payment is received.",h:"#orchid"},
dash:{t:"Dashboards",w:"Your key numbers on one live screen: sales, cash, stock and performance, updated as they happen.",i:"Distribution",u:"A distributor sees each region's sales today and which agents are behind target, without waiting for end-of-month reports.",h:"#demos"},
erp:{t:"ERP systems",w:"One system for customers, stock, payments, staff and reports, in place of scattered spreadsheets and notebooks.",i:"Lease and transport",u:"A lease business tracks its bikes, riders, agents and daily payments in one place, with an app for each role.",h:"#demos"},
ai:{t:"AI and automation",w:"Software that takes over the repeated work: replies, reminders, follow-ups, reports and data entry.",i:"Healthcare",u:"A clinic's WhatsApp assistant answers common questions and books appointments after hours, and staff see the bookings in the morning.",h:"#services"}};
const w=document.querySelector('.hwrap');if(!w)return;const pop=w.querySelector('.hpop'),hover=matchMedia('(hover:hover) and (pointer:fine)').matches;
let cur=null,pinned=false,tm=0;
function hide(){pop.classList.remove('show');if(cur)cur.classList.remove('on');cur=null;pinned=false}
function show(el,pin){clearTimeout(tm);const d=D[el.dataset.k];if(!d)return;if(cur&&cur!==el)cur.classList.remove('on');cur=el;pinned=pin||pinned;el.classList.add('on');
 pop.innerHTML='<button class="x" aria-label="Close">×</button><b>'+d.t+'</b><p>'+d.w+'</p><div class="uc"><span>Example · '+d.i+'</span>'+d.u+'</div>'+(d.h?'<a href="'+d.h+'">See example →</a>':'');
 const W=w.getBoundingClientRect(),r=el.getBoundingClientRect(),pw=Math.min(300,W.width-8);pop.style.width=pw+'px';
 let x=r.left+r.width/2-W.left-pw/2;x=Math.max(4,Math.min(W.width-pw-4,x));const ph=pop.offsetHeight,below=(r.top+r.height/2-W.top)<W.height*.45;
 let y=below?r.bottom-W.top+10:r.top-W.top-ph-10;if(y<-W.top+8&&!below)y=r.bottom-W.top+10;
 pop.style.left=x+'px';pop.style.top=y+'px';pop.style.setProperty('--ox',(r.left+r.width/2-W.left-x)+'px');pop.style.setProperty('--oy',below?'0':'100%');
 pop.classList.remove('show');void pop.offsetWidth;pop.classList.add('show');
 const q=pop.getBoundingClientRect();if(q.bottom>innerHeight-8||q.top<64)setTimeout(()=>pop.scrollIntoView({block:'center',behavior:'smooth'}),60)}
w.querySelectorAll('.hk').forEach(el=>{
 el.addEventListener('click',e=>{e.stopPropagation();(cur===el&&pinned)?hide():show(el,true)});
 el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();show(el,true)}});
 if(hover){el.addEventListener('mouseenter',()=>{if(!pinned)show(el,false)});el.addEventListener('mouseleave',()=>{if(!pinned)tm=setTimeout(hide,350)})}});
pop.addEventListener('mouseenter',()=>clearTimeout(tm));pop.addEventListener('mouseleave',()=>{if(!pinned)tm=setTimeout(hide,350)});
pop.addEventListener('click',e=>{e.stopPropagation();if(e.target.closest('.x'))hide();else if(e.target.closest('a'))setTimeout(hide,50)});
document.addEventListener('click',hide);document.addEventListener('keydown',e=>{if(e.key==='Escape')hide()});addEventListener('resize',hide);
})();
</script>"""

BOOK_JS = """<script>
{
 const d=document.getElementById('bday'),t=document.getElementById('btime'),now=new Date();
 const fmt=new Intl.DateTimeFormat('en-GB',{weekday:'short',day:'numeric',month:'short'});
 for(let i=1,n=0;n<12;i++){const x=new Date(now);x.setDate(now.getDate()+i);if(x.getDay()===0)continue;n++;const o=document.createElement('option');o.textContent=fmt.format(x);d.append(o);}
 for(const v of['10:30','11:00','11:30','12:00','12:30','13:00','13:30']){const o=document.createElement('option');o.textContent=v;t.append(o);}
 document.getElementById('brow').addEventListener('click',ev=>{
  const b=ev.target.closest('button');if(!b)return;
  const name=document.getElementById('bname').value.trim(),about=document.getElementById('babout').value.trim(),msg=document.getElementById('bmsg');
  if(!name){msg.textContent='Please add your name.';document.getElementById('bname').focus();return;}
  const text=`Hello, I'd like to book a call on ${d.value} at ${t.value} (Kampala time). Name: ${name}.`+(about?` About: ${about}.`:'');
  msg.textContent='Opening '+(b.dataset.via==='wa'?'WhatsApp':'your email app')+'… just press send.';
  location.href=b.dataset.via==='wa'?'https://wa.me/256789442144?text='+encodeURIComponent(text):'mailto:flexflakes@gmail.com?subject='+encodeURIComponent('Call booking: '+d.value+' '+t.value)+'&body='+encodeURIComponent(text);
 });
}
</script>"""

def book_section():
    return f'''<section class="band dark" id="book"><div class="w bk">
 <div>
  <div class="over">Let's talk</div>
  <h2>Book a free 30-minute call</h2>
  <p class="lead">Tell me what you want to automate or build. Pick a time and your request comes straight to me on WhatsApp or email; I'll confirm it.</p>
  <div class="direct"><a class="btn b2" href="mailto:{MAIL}">{ic("mail","ic2")}Email me</a><a class="btn bwa" href="{WA}Hello%2C%20I%27m%20interested%20in%20your%20services" target="_blank" rel="noopener">{ic("wa","ic2")}Chat on WhatsApp</a></div>
  <p class="reach">{MAIL} · +256 789 442144</p>
 </div>
 <form class="form" onsubmit="return false">
  <h3>Choose a time</h3>
  <p class="hrs">Calls are between 10:30 am and 2 pm, Kampala time (EAT).</p>
  <label>Day<select id="bday"></select></label>
  <label>Time<select id="btime"></select></label>
  <label class="full">Your name<input id="bname" autocomplete="name"></label>
  <label class="full">Business or project<input id="babout" placeholder="e.g. payments for my shop"></label>
  <div class="row" id="brow"><button type="button" class="btn bwa" data-via="wa">Send on WhatsApp</button><button type="button" class="btn b1" data-via="mail">Send by email</button></div>
  <p class="msg" id="bmsg" role="status"></p>
 </form>
</div></section>
'''


DEMOS_HTML = """ <div class="demos" id="demos">
  <div class="hd2"><div><span class="livep"><i></i>Live demos</span><h4>Try Red Orchid yourself</h4></div><p>The real screens, running on sample data. Open any of them; no sign-up needed.</p></div>
  <div class="dg">
   <a class="dm hot" href="https://demo.redorchid.co.ug/admin" target="_blank" rel="noopener"><div class="shot"><span class="lv"><i></i>Live demo</span><div class="lap"><div class="bar"><i></i><i></i><i></i><span>demo.redorchid.co.ug/admin</span></div><img src="shots/demo-admin.webp" alt="Red Orchid admin dashboard with motorcycles, leases, riders, lease balance and monthly revenue" loading="lazy" width="1200" height="750"></div></div>
    <div class="dt"><b>Admin dashboard</b><span>Fleet, leases, revenue against target, unmatched payments, repossessions and rider statements in one view.</span><div class="ft2"><small>Best on a computer</small><span class="go">Open demo ARROW</span></div></div></a>
   <a class="dm" href="https://demo.redorchid.co.ug/financial-dashboard" target="_blank" rel="noopener"><div class="shot"><span class="lv"><i></i>Live demo</span><div class="lap"><div class="bar"><i></i><i></i><i></i><span>demo.redorchid.co.ug/financial-dashboard</span></div><img src="shots/demo-finance.webp" alt="Red Orchid financial dashboard with contract value, total collected, outstanding balance and expected income" loading="lazy" width="1200" height="750"></div></div>
    <div class="dt"><b>Financial dashboard</b><span>For the owners: expected against collected income by day, week and month, arrears and overpayments.</span><div class="ft2"><small>Best on a computer</small><span class="go">Open demo ARROW</span></div></div></a>
   <div class="row2">
    <a class="dm side" href="https://demo.redorchid.co.ug/agent" target="_blank" rel="noopener"><div class="shot"><span class="lv"><i></i>Live</span><div class="ph a"><img src="shots/demo-agent.webp" alt="Field agent app showing riders by risk, overdue riders and today's collections" loading="lazy" width="520" height="1125"></div></div>
     <div class="dt"><b>Field agent app</b><span>An agent's riders sorted by risk, today's collections, approved repossessions and the weekly target.</span><div class="ft2"><small>Phone or computer</small><span class="go">Open demo ARROW</span></div></div></a>
    <a class="dm side" href="https://demo.redorchid.co.ug/rider" target="_blank" rel="noopener"><div class="shot"><span class="lv"><i></i>Live</span><div class="ph a"><img src="shots/demo-rider.webp" alt="Rider app showing the amount due, days overdue, a pay now button and payment history" loading="lazy" width="520" height="1125"></div></div>
     <div class="dt"><b>Rider app</b><span>What a rider sees: amount due, a pay-now button, payment history, contract and statements. Just press Sign In.</span><div class="ft2"><small>Best on a phone</small><span class="go">Open demo ARROW</span></div></div></a>
   </div>
  </div>
 </div>
"""

LIVE_JS = r"""<script>
(()=>{const io=window.IntersectionObserver;const rm=matchMedia("(prefers-reduced-motion: reduce)").matches;
const count=(el)=>{const n=+el.dataset.n;if(rm||!n){el.textContent=n.toLocaleString("en");return}const t0=performance.now(),d=1200;
 const f=(t)=>{const k=Math.min(1,(t-t0)/d),v=Math.round(n*(1-Math.pow(1-k,3)));el.textContent=v.toLocaleString("en");if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
const watch=(el,fn)=>{if(!io){fn(el);return}const o=new io(es=>es.forEach(e=>{if(e.isIntersecting){fn(e.target);o.unobserve(e.target)}}),{threshold:.35});o.observe(el)};
document.querySelectorAll("b[data-n]").forEach(el=>watch(el,count));
document.querySelectorAll(".steps.go").forEach(el=>watch(el,x=>x.classList.add("on")));
fetch("https://hytyde.io/api/sections/futures").then(r=>r.ok?r.json():Promise.reject()).then(d=>{const b=d.bots||[];if(!b.length)return;
 const set=(id,v)=>{const el=document.getElementById(id);if(el&&v>0){el.dataset.n=v;el.textContent=v.toLocaleString("en")}};
 set("hy-run",b.filter(x=>x.running).length);set("hy-live",b.filter(x=>x.results==="live").length);
 set("hy-closes",(d.summary&&d.summary.closes)||0);set("hy-days",Math.floor(Math.max(...b.map(x=>x.days_running||0))));
 const a=document.getElementById("hyasof");if(a)a.textContent="Updated just now"}).catch(()=>{});
})();
</script>"""

def fig(a, b):
    n = f' data-n="{a}"' if a.isdigit() else ""
    return f"<div><b{n}>{a}</b><span>{b}</span></div>"

def index():
    hero_svg = open(os.path.join(H, "hero.svg.html")).read()
    figs = [("24/7", "systems running in production"), ("5", "live demos you can try"), ("3", "crypto exchanges connected"), ("Live", "platform with paying customers")]
    stack = "".join(f"<span>{e(x)}</span>" for x in STACK)
    hy = [("Customer bots", "Each customer runs their own bot copy with trade-only, encrypted keys and settings within safe limits."),
          ("Honest results", "Every bot's daily results are public, losses included, read straight from the exchange every minute."),
          ("Replay testing", "Every rule change is replayed over months of real prices before it goes live."),
          ("Risk controls", "Margin caps, automatic size cuts and a market-wide alarm protect capital first."),
          ("The whole business", "Sign-up, checkout, referrals, a free trial week, a blog and an owner page with sales and support."),
          ("Automatic posting", "Results go out to X, Telegram and Binance Square by themselves, each with its own rules.")]
    ro = [("Leases that keep themselves current", "Daily charges added every night; contracts frozen and unfrozen; portfolios in sync."),
          ("Reminders and repossessions", "Hourly SMS reminders by days overdue; long arrears tracked through repossession to recovery."),
          ("Statements on demand", "Monthly, custom-range and all-time statements with the balance at any date, as PDF."),
          ("A portal for everyone", "Installable rider portal, field-agent portal, admin dashboard and an owners' financial dashboard."),
          ("Payments from every route", "Live mobile money callbacks, gateway statement imports and cash, under one rule set."),
          ("A full audit trail", "Every SMS, reminder and payment match is logged and traceable.")]
    bd = [("Every exchange in one view", "Equity, wallet and open profit across Binance, Bybit and OKX accounts, refreshed every minute."),
          ("Today's profit at a glance", "Closed trades and profit for each exchange today, served from a cache so it opens instantly."),
          ("Control every bot", "Start, stop, read the latest logs and change settings for each bot from its own card."),
          ("Analytics and a profit calendar", "Daily results, best and worst pairs, a month-by-month calendar and AI-written insights."),
          ("Capital tracking", "Deposits, withdrawals and partner money set against live equity: the real gain if you closed today."),
          ("Alerts that ask first", "Drawdown alerts propose what to do and wait for a yes before anything changes.")]
    bflow = [("chart", "Bots trade", "On Binance, Bybit and OKX, around the clock"), ("arrow", "Data pulled in", "Balances, positions and trades read through each exchange's API"),
             ("check", "Combined", "Every account totalled, fees and funding included"), ("dash", "One screen", "Equity, today's profit and each bot's chart"),
             ("rocket", "You act", "Start, stop or adjust a bot in one click")]
    hflow = [("talk", "Pick a bot", "Every bot's full record is public before you choose"), ("code", "Connect an exchange", "A trade-only key, withdrawals off, encrypted"),
             ("chart", "It trades 24/7", "Your own bot copy on your own account"), ("eye", "Results published", "Read from the exchange every minute, losses included"),
             ("post", "Posts go out", "X, Telegram and Binance Square, automatically")]
    hflowh = "".join(f'<div class="hst">{ic(k)}<b>{e(t)}</b><span>{e(d)}</span></div>' for k, t, d in hflow)
    bflowh = "".join(f'<div class="st">{ic(k)}<div><b>{e(t)}</b><span>{e(d)}</span></div></div>' for k, t, d in bflow)
    F = lambda L: "".join(f'<div><span class="ck">{ic("check","x")[16:-7]}</span><div><b>{e(t)}</b><p>{e(d)}</p></div></div>' for t, d in L)
    flow = [("money", "Rider pays", "Mobile money from any phone"), ("arrow", "Payment arrives", "The gateway calls the ERP instantly"),
            ("check", "Matched", "Rider found by phone number, active lease picked"), ("dash", "Balance updated", "Duplicates blocked, lease and portfolio recalculated"),
            ("chat", "Receipt sent", "SMS and email to the rider")]
    flowh = "".join(f'<div class="st">{ic(k)}<div><b>{e(t)}</b><span>{e(d)}</span></div></div>' for k, t, d in flow)
    steps = "".join(f'<div>{ic(k)}<h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, t, d in STEPS)
    why = "".join(f'<div><b>{e(t)}</b><span>{e(d)}</span></div>' for t, d in WHY)
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
    body = f'''{nav()}<header class="hero"><div class="w">
 <div class="hg">
  <div>
   <div class="avail"><i></i>Available for new projects</div>
   <h1>I build automation that runs real businesses.</h1>
   <p class="sub">I am an East Africa-based female software developer specializing in end-to-end development of practical technology solutions. I design, build, deploy, and maintain business automation systems, payment platforms, dashboards, websites, chatbots, and trading bots, as well as the servers and infrastructure that support them.</p>
   <div class="hb"><a class="btn b2" href="#services">See services</a><a class="btn b3" href="#book">Book a call</a></div>
   <a class="tryd" href="#demos"><i></i>Try the live demos: ERP dashboards, agent and rider apps, and the bot control dashboard</a>
  </div>
<div class="hwrap">{hero_svg}<div class="hpop" role="dialog" aria-live="polite"></div><p class="hhint">Tap a service to see what it does</p></div>
 </div>
 <div class="figs">{"".join(fig(a, b) for a, b in figs)}</div>
</div></header>
<div class="mq" aria-label="Tools I work with"><div class="tr">{stack}{stack}</div></div>

<section class="band" id="work"><div class="w">
 <div class="over">Selected work</div>
 <h2>Projects I've built</h2>
 <div class="orc deep" id="orchid">
 <div class="case" style="margin-top:0">
  <div>
   <div class="over">Case study · ERP</div>
   <h3 style="font-size:clamp(28px,3.4vw,40px)">Red Orchid: the ERP that runs a motorcycle lease business</h3>
   <p class="lead">Riders lease a motorcycle and pay it off daily by mobile money. Every payment is matched to the right rider and lease, the balance updated and a receipt sent, with no one typing it in. A custom Frappe / ERPNext app in daily use.</p>
   <div class="feats">{F(ro)}</div>
  </div>
  <div class="flowv">{flowh}
   <div class="sms">Payment received: UGX 15,000 for your lease. New balance: UGX 1,245,000. Thank you.<small>Example receipt message</small></div>
  </div>
 </div>
 <div class="tags"><span>Frappe</span><span>ERPNext</span><span>Python</span><span>MariaDB</span><span>Mobile money API</span><span>SMS gateway</span><span>Scheduled jobs</span><span>PWA</span></div>
{DEMOS_HTML.replace("ARROW", ic("arrow","x")[16:-7])}</div>
 <div class="hyt">
 <div class="case">
  <div class="browser"><div class="bar"><i></i><i></i><i></i><span>hytyde.io</span></div><img src="shots/hytyde-home.webp" alt="Hytyde home page: a robot-themed banner, the bot of the week with its results chart, and a strip of each bot's all-time return" loading="lazy" width="1600" height="900"></div>
  <div>
   <div class="over">Case study · Trading platform</div><h3>Hytyde: a trading-bot platform</h3>
   <p class="lead">A full trading-bot platform built end to end: a public site showing every bot's results from day one, losses included, and accounts where customers run their own bot copy on their own exchange account.</p>
   <a class="lnk" href="https://hytyde.io" target="_blank" rel="noopener">Visit hytyde.io {ic("arrow","x")[16:-7]}</a>
  </div>
 </div>
 <div class="hstat" id="hystats"><div class="hsh"><span class="livep"><i></i>Live from hytyde.io</span><small id="hyasof">Figures as of 26 Dec 2026</small></div>
  <div class="hsg"><div><b data-n="9" id="hy-run">9</b><span>bots running now</span></div><div><b data-n="4" id="hy-live">4</b><span>trading on live accounts</span></div><div><b data-n="949" id="hy-closes">949</b><span>trades closed</span></div><div><b data-n="125" id="hy-days">125</b><span>days the longest bot has run</span></div></div></div>
 <div class="hflow">{hflowh}</div>
 <div class="feats f3">{F(hy)}</div>
 <div class="tags"><span>Python</span><span>FastAPI</span><span>asyncio</span><span>React</span><span>Exchange APIs</span><span>Docker</span><span>nginx</span><span>pytest</span></div>
 </div>
 <div class="orc deep" id="botsdash" style="margin-top:clamp(56px,7vw,96px)">
 <div class="case" style="margin-top:0">
  <div>
   <div class="over">Case study · Dashboard</div>
   <h3 style="font-size:clamp(28px,3.4vw,40px)">Bot control dashboard: every exchange, one screen</h3>
   <p class="lead">Trading bots run on several exchanges at once, and each exchange has its own app. This private dashboard pulls every account and every bot into one place, so the owner sees what the money is doing and can act on any bot without signing in to each exchange. A FastAPI and React app in daily use.</p>
   <div class="feats">{F(bd)}</div>
  </div>
  <div class="flowv">{bflowh}
   <div class="sms">Today: +$8.65 from 15 closed trades. 6 of 9 bots running. Equity $3,808 across 3 exchanges.<small>Example daily summary</small></div>
  </div>
 </div>
 <div class="tags"><span>Python</span><span>FastAPI</span><span>React</span><span>Recharts</span><span>ccxt</span><span>Exchange APIs</span><span>Docker</span><span>nginx</span><span>JWT sign-in</span></div>
 <div class="demos" id="bots-demo">
  <div class="hd2"><div><span class="livep"><i></i>Live demo</span><h4>Try the bot control dashboard</h4></div><p>The private dashboard behind the bots, running on made-up data: accounts, today's results, every bot with start, stop and logs, analytics, capital and event bots.</p></div>
  <div class="dg">
   <a class="dm hot" href="https://fayth7.github.io/bots-demo/" target="_blank" rel="noopener"><div class="shot"><span class="lv"><i></i>Live demo</span><div class="lap"><div class="bar"><i></i><i></i><i></i><span>fayth7.github.io/bots-demo</span></div><img src="shots/demo-bots.webp" alt="Trading bots dashboard with account equity, today's profit by exchange and each bot's results" loading="lazy" width="1200" height="750"></div></div>
    <div class="dt"><b>Bot control dashboard</b><span>Manage all your exchange bots in one place. The dashboard pulls data from every exchange your bots trade on (Binance, Bybit and OKX) into one screen, so you can see equity, today's profit and each bot's results at a glance, and start, stop or adjust any bot without signing in to each exchange.</span><div class="ft2"><small>Phone or computer</small><span class="go">Open demo {ic("arrow","x")[16:-7]}</span></div></div></a>
   <a class="ph3w" href="https://fayth7.github.io/bots-demo/" target="_blank" rel="noopener" aria-label="Open the bot control dashboard demo"><div class="ph3"><div class="f fr"><img src="shots/demo-bots-phone.webp" alt="The bot control dashboard on a phone: bots running, top and worst pair, account equity and today's profit" loading="lazy" width="520" height="1125"></div><div class="f bk"><i></i><b>Faith Ampwera</b></div><span class="ed"></span><span class="ed r"></span></div><span class="ph3sh"></span><small>The same dashboard on your phone</small></a>
  </div>
 </div>
</div>
</div></section>


{services_section()}
<section class="band" id="process"><div class="w">
 <div class="over">How I work</div>
 <h2>From first call to running on its own</h2>
 <div class="steps go">{steps}</div>
 <div class="why">{why}</div>
</div></section>

<section class="band soft" id="faq"><div class="w fq">
 <div><div class="over">FAQ</div><h2>Questions clients ask</h2><p class="lead">Anything else? Ask me on WhatsApp or in your free call.</p></div>
 <div>{faq}</div>
</div></section>

{book_section()}{footer()}{BOOK_JS}{HERO_POP}{LIVE_JS}
</body>
</html>
'''
    return HEAD.format(title="Business Automation, ERP and Payment Systems Developer | Kampala, Uganda",
        search="A freelance developer's portfolio and services site: an animated diagram of custom systems running 24/7, case studies of a trading-bot platform and an ERP for a lease business, service packages with starting prices in Uganda shillings, a process timeline, questions and answers, and a form to book a call by WhatsApp or email. Dark green with white and coral accents, like a design studio's landing page.",
        desc="Freelance developer in Kampala building business automation, payment integration, ERP systems, dashboards, websites, chatbots and trading bots that run 24/7. Book a free call.",
        css=CSS) + body

MORE = [("pin", "Google Maps listing", "Your business on Google Maps and Google search: verified, with photos, opening hours and a call button.", 150000, "2–5 days"),
        ("chat", "WhatsApp Business setup", "Business profile, product catalogue, greeting and away messages, and quick replies.", 150000, "1–2 days"),
        ("pages", "Facebook, Instagram and TikTok pages", "Business pages set up with your logo, details and contact buttons, linked together.", 200000, "2–3 days"),
        ("mail", "Business email", "Professional email on your own domain, like info@yourbusiness.co.ug. Domain cost extra.", 200000, "1–3 days"),
        ("money", "Mobile money payment link", "A pay button on your website or WhatsApp so customers can pay you by mobile money.", 300000, "3–5 days"),
        ("form", "Online order or booking form", "A simple form on your website that sends each order or booking straight to your WhatsApp.", 250000, "2–4 days"),
        ("server", "Cloud server, running 24/7", "A cloud server set up for your app, script or bot, so it runs day and night and restarts by itself.", 200000, "1–3 days")]

def more():
    cards = "".join(card(k, t, d, [], price(ugx=u, tail=dd)) for k, t, d, u, dd in MORE)
    ft = f'''<div class="sv ft"><div>{ic("bundle")}<h3 style="margin-top:16px">Starter bundle <span class="pill">Best value</span></h3><p style="margin-top:8px">Google Maps listing, WhatsApp Business and Facebook + Instagram pages, set up together.</p></div>
  <ul><li>Customers find you on Google Maps</li><li>They message you on WhatsApp Business</li><li>Your pages look professional and match</li></ul>{price(ugx=400000, tail="5–7 days")}</div>'''
    body = f'''{nav("index.html")}<header class="hero"><div class="w" style="padding:clamp(40px,6vw,80px) max(5vw,16px)">
 <div class="over" style="color:var(--l)"><a href="index.html#services" style="text-decoration:none">← Main services</a></div>
 <h1 style="max-width:14em">Get your business online</h1>
 <p class="sub">Simple setups that help customers find you, contact you and pay you.</p>
</div></header>
<section class="band soft" style="padding-top:48px"><div class="w">
 <div class="svc" style="margin-top:0">{ft}{cards}</div>
 <div class="svcact"><a class="btn b1" href="index.html#book">Book a free call</a><a class="btn bwa" href="{WA}Hello%2C%20I%27d%20like%20to%20get%20my%20business%20online" target="_blank" rel="noopener">{ic("wa","ic2")}Chat on WhatsApp</a></div>
</div></section>
{footer("index.html")}</body>
</html>
'''
    return HEAD.format(title="Get your business online | Kampala, Uganda",
        search="A price list of small setups that help a Ugandan business get online: Google Maps listing, WhatsApp Business, social pages, business email, a mobile money pay link, an order form and a cloud server, plus a starter bundle. Same dark green and coral design as the main portfolio site.",
        desc="Google Maps listing, WhatsApp Business, social pages, business email and mobile money pay links for Ugandan businesses, with clear prices.",
        css=CSS) + body

open(os.path.join(OUT, "index.html"), "w").write(index())
open(os.path.join(OUT, "more.html"), "w").write(more())
print("built")
