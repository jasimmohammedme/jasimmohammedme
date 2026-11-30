"""Builds every page of jasimmohammed.co from the data and templates below.

To add or edit a film or book, change FILMS / BOOKS, then run:

    python3 build.py

and commit the regenerated HTML. Vercel serves the HTML as-is (no build step).
"""
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent
SITE = "https://jasimmohammed.co"

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' rx='6' fill='%23000'/%3E"
           "%3Ctext x='16' y='16' font-family='Helvetica,Arial,sans-serif' font-size='15' font-weight='600' "
           "fill='%23fff' text-anchor='middle' dominant-baseline='central' letter-spacing='-.5'%3EJM%3C/text%3E"
           "%3C/svg%3E")

DESC = ("Jasim Mohammed, founder of Red Pacific Enterprises, Red Dot Consultancy, and scalevirtual.")

# ── Data ──────────────────────────────────────────────────────────────────
# Placeholder entries: replace the notes/reviews with your own.

FILMS = [
    {"title": "The Godfather", "year": 1972, "director": "Francis Ford Coppola",
     "note": "On family, loyalty, and the quiet cost of power."},
    {"title": "Citizen Kane", "year": 1941, "director": "Orson Welles",
     "note": "A portrait of ambition, and of what it leaves unfinished."},
    {"title": "There Will Be Blood", "year": 2007, "director": "Paul Thomas Anderson",
     "note": "Relentless will, and the isolation it buys."},
    {"title": "The Social Network", "year": 2010, "director": "David Fincher",
     "note": "How a company gets built, and what it costs the people building it."},
    {"title": "Moneyball", "year": 2011, "director": "Bennett Miller",
     "note": "Winning by seeing what everyone else overlooks."},
    {"title": "The Big Short", "year": 2015, "director": "Adam McKay",
     "note": "Conviction, when the whole market disagrees."},
    {"title": "Margin Call", "year": 2011, "director": "J. C. Chandor",
     "note": "One night inside a firm, deciding who absorbs the loss."},
    {"title": "Whiplash", "year": 2014, "director": "Damien Chazelle",
     "note": "The price of excellence, asked without apology."},
    {"title": "Interstellar", "year": 2014, "director": "Christopher Nolan",
     "note": "Scale, time, and the reason we build anything at all."},
    {"title": "The Founder", "year": 2016, "director": "John Lee Hancock",
     "note": "Who really builds a business: the inventor, or the operator."},
]

BOOKS = [
    {"title": "Meditations", "author": "Marcus Aurelius", "spine": "Aurelius",
     "c": "#2b1a12", "f": "#d6bd85", "t": 40, "h": 262, "rating": 5,
     "note": "A private notebook never meant for publication, which is exactly why it works.",
     "review": "Written by a Roman emperor to himself, it reads less like philosophy and more like a daily reset: attend to what you control, act well, and let the rest go. Repetitive by design, and better for it. A book you return to rather than finish."},
    {"title": "The Intelligent Investor", "author": "Benjamin Graham", "spine": "Graham",
     "c": "#14213d", "f": "#d6bd85", "t": 58, "h": 288, "rating": 5,
     "note": "The margin-of-safety idea applies well beyond markets.",
     "review": "Graham's distinction between investment and speculation, and his Mr. Market parable, remain the clearest framework for thinking about price versus value. Some chapters are dated; the temperament it teaches is not."},
    {"title": "Poor Charlie's Almanack", "author": "Charles T. Munger, ed. Peter D. Kaufman", "spine": "Munger",
     "c": "#5a1a1a", "f": "#e0c98f", "t": 56, "h": 290, "rating": 5,
     "note": "Mental models over formulas.",
     "review": "A collection of Munger's talks, built around a latticework of models from psychology, economics, and the sciences. Dense and occasionally rambling, but the talk on the psychology of human misjudgment alone earns its place on the shelf."},
    {"title": "Shoe Dog", "author": "Phil Knight", "spine": "Knight",
     "c": "#e5dccb", "f": "#2a2016", "t": 46, "h": 252, "rating": 4,
     "note": "The early years of Nike, told without polish.",
     "review": "A founder memoir that admits how close the company came to failing, repeatedly. Knight writes about cash crunches, partners, and doubt with unusual candour. Proof that most building looks like chaos from the inside."},
    {"title": "The Outsiders", "author": "William N. Thorndike Jr.", "spine": "Thorndike",
     "c": "#1f3a2c", "f": "#d6bd85", "t": 38, "h": 238, "rating": 5,
     "note": "Capital allocation is the chief executive's real job.",
     "review": "Eight unconventional chief executives, each judged by long-run returns rather than reputation. The common thread is disciplined capital allocation: buybacks, decentralisation, and saying no. Practical, well researched, and quietly contrarian."},
    {"title": "High Output Management", "author": "Andrew S. Grove", "spine": "Grove",
     "c": "#1b1b1b", "f": "#c9b58c", "t": 36, "h": 244, "rating": 5,
     "note": "A manager's output is the output of their team.",
     "review": "Grove treats management as a production process, with leverage, meetings, and one-on-ones as tools to be engineered. Written in the 1980s, and still among the most practical operating manuals available."},
    {"title": "Zero to One", "author": "Peter Thiel with Blake Masters", "spine": "Thiel",
     "c": "#e9e4da", "f": "#141414", "t": 34, "h": 230, "rating": 4,
     "note": "Build something new, not a better copy.",
     "review": "Short, provocative notes on startups: monopoly over competition, secrets worth finding, and definite optimism. Some arguments are deliberately extreme, but the questions it asks are the right ones for any founder."},
    {"title": "The Hard Thing About Hard Things", "author": "Ben Horowitz", "spine": "Horowitz",
     "c": "#2f2140", "f": "#d6bd85", "t": 44, "h": 258, "rating": 4,
     "note": "There is no recipe for the hardest calls.",
     "review": "Horowitz writes about layoffs, demotions, and near-collapse with uncomfortable honesty. Less a playbook than a record of how difficult decisions actually feel. Valuable precisely because it does not pretend things are simple."},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "spine": "Harari",
     "c": "#7d5f28", "f": "#f1e6cf", "t": 50, "h": 270, "rating": 4,
     "note": "Shared stories are what let strangers cooperate at scale.",
     "review": "A sweeping history of humankind built around big, debatable ideas: the cognitive, agricultural, and scientific revolutions. Historians dispute parts of it, but as a lens on why institutions, money, and companies work at all, it is hard to put down."},
    {"title": "The Almanack of Naval Ravikant", "author": "Eric Jorgenson", "spine": "Jorgenson",
     "c": "#12393d", "f": "#d6bd85", "t": 34, "h": 236, "rating": 4,
     "note": "On wealth, leverage, and staying calm while building both.",
     "review": "Compiled from Naval's posts, podcasts, and essays into a short guide to building wealth through specific knowledge and leverage, and to staying content while doing it. Easy to read in an afternoon, worth rereading over years."},
]

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
e = html.escape

# ── Styles ────────────────────────────────────────────────────────────────

BASE_CSS = """@font-face{font-family:Inter;font-style:normal;font-weight:200 600;font-display:swap;src:url(/assets/fonts/inter-var.woff2) format('woff2')}
:root{--ink:#ededed;--soft:#bdbdbd;--mute:#8c8c8c;--dim:#5f5f5f;--line:rgba(255,255,255,.09);--gold:#c9b58c}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#000000;color:var(--ink);font:300 17px/1.8 Inter,sans-serif;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
::selection{background:var(--gold);color:#000}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit}
.w{max-width:1120px;margin:0 auto;padding:0 40px}
.cap{font-size:11px;line-height:1.4;font-weight:500;letter-spacing:.3em;text-transform:uppercase;margin:0}
.gold{color:var(--gold)}
.hd{border-bottom:1px solid var(--line)}
.hd .w{display:flex;align-items:center;justify-content:space-between;height:84px}
.mark{font-size:12px;font-weight:500;letter-spacing:.34em;text-transform:uppercase}
.nav{display:flex;gap:40px}
.nav a{font-size:11px;font-weight:500;letter-spacing:.3em;text-transform:uppercase;color:var(--mute);transition:color .3s}
.nav a:hover{color:var(--ink)}
.nav a[aria-current]{color:var(--gold)}
h1,h2,h3{font-weight:200;letter-spacing:-.025em;margin:0}
.ft{border-top:1px solid var(--line);margin-top:140px}
.ft .w{display:flex;align-items:center;justify-content:space-between;height:100px;font-size:11px;font-weight:500;letter-spacing:.3em;text-transform:uppercase;color:var(--dim)}
.ft a{transition:color .3s}
.ft a:hover{color:var(--gold)}
.ph{padding-top:110px}
.ph h1{font-size:clamp(44px,6.4vw,84px);line-height:1.02;margin:22px 0 20px}
.ph .sub{color:var(--mute);font-size:15px;margin:0}
.rows{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.rows li{border-bottom:1px solid var(--line)}
.rows .rw{display:grid;grid-template-columns:72px 1fr auto;align-items:center;gap:24px;width:100%;padding:34px 0;background:none;border:0;text-align:left;cursor:pointer}
.rows .n{font-size:15px;font-weight:300;letter-spacing:.08em;color:rgba(201,181,140,.75)}
.rows .t{font-size:clamp(24px,2.8vw,34px);font-weight:200;letter-spacing:-.015em;line-height:1.15;transition:color .4s}
.rows .t small{display:block;margin-top:12px;font-size:11px;font-weight:500;letter-spacing:.3em;text-transform:uppercase;color:var(--mute)}
.rows .m{font-size:11px;font-weight:500;letter-spacing:.3em;text-transform:uppercase;color:var(--mute);text-align:right;white-space:nowrap}
.rows .ar{display:inline-block;margin-left:14px;transition:transform .4s}
.rows .rw:hover .t{color:var(--gold)}
.rows .rw:hover .ar{transform:translateX(6px)}
.rows.sm .rw{padding:24px 0}
.rows.sm .t{font-size:clamp(20px,2.2vw,26px)}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.rise{animation:rise 1.2s cubic-bezier(.2,.7,.2,1) both}
.d1{animation-delay:.1s}.d2{animation-delay:.2s}.d3{animation-delay:.32s}.d4{animation-delay:.45s}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
@media (max-width:720px){
.w{padding:0 22px}
.hd .w{height:68px}
.mark{font-size:10.5px;letter-spacing:.22em}
.nav{gap:20px}
.nav a{font-size:10px;letter-spacing:.22em}
.ph{padding-top:64px}
.rows .rw{grid-template-columns:40px 1fr;gap:14px;padding:26px 0}
.rows .m{grid-column:2;text-align:left}
.ft{margin-top:96px}
.ft .w{flex-direction:column;justify-content:center;gap:12px;height:auto;padding-top:34px;padding-bottom:40px}
}"""

HOME_CSS = """.hero{display:flex;flex-direction:column;align-items:center;text-align:center;padding-top:110px}
.pf{width:136px;height:136px;border-radius:50%;object-fit:cover;padding:7px;border:1px solid rgba(201,181,140,.45);filter:grayscale(1) contrast(1.06)}
.hero .cap{margin-top:40px}
.hero h1{font-size:clamp(46px,8vw,96px);line-height:1;margin:22px 0 34px}
.rule{width:48px;height:1px;border:0;background:var(--gold);margin:0 0 34px}
.lede{max-width:600px;color:var(--soft);font-size:18px;line-height:1.85;margin:0}
.lede a{border-bottom:1px solid rgba(201,181,140,.4);transition:border-color .3s,color .3s}
.lede a:hover{color:var(--gold);border-color:var(--gold)}
.sec{padding-top:150px}
.sec-h{margin-bottom:28px}
@media (max-width:720px){.hero{padding-top:64px}.pf{width:112px;height:112px}.lede{font-size:16.5px}.sec{padding-top:100px}}"""

THEATRE_CSS = """.stage{position:relative;margin-top:70px;height:clamp(460px,74vh,780px);overflow:hidden;perspective:1000px;perspective-origin:50% 36%;background:radial-gradient(120% 90% at 50% 16%,#17120c 0%,#070605 45%,#000 76%);border-top:1px solid var(--line);border-bottom:1px solid var(--line);--k:1;--dz:340px}
.room{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));transition:transform .9s cubic-bezier(.2,.7,.2,1)}
.wall{position:absolute;top:-20%;height:140%;width:var(--dz);background:radial-gradient(circle at 18% 34%,rgba(255,196,120,.22),transparent 5%),radial-gradient(circle at 44% 34%,rgba(255,196,120,.16),transparent 5%),radial-gradient(circle at 70% 34%,rgba(255,196,120,.11),transparent 5%),repeating-linear-gradient(90deg,#0c0907 0 150px,#14100b 150px 152px),#0b0806}
.wall.l{left:0;transform-origin:0 50%;transform:rotateY(90deg)}
.wall.r{right:0;transform-origin:100% 50%;transform:rotateY(-90deg)}
.floor{position:absolute;left:0;right:0;bottom:0;height:var(--dz);transform-origin:50% 100%;transform:rotateX(90deg);background:repeating-linear-gradient(0deg,#050403 0 140px,#0a0806 140px 142px)}
.pro{position:absolute;left:50%;top:9%;width:min(68vw,900px);transform:translateX(-50%) translateZ(calc(var(--dz)*-1));transform-style:preserve-3d}
.screen{position:relative;aspect-ratio:2.39/1;display:flex;align-items:center;justify-content:center;text-align:center;color:#17130d;padding:0 8%;background:radial-gradient(ellipse at 50% 45%,#f3ead8 0%,#d9ccb2 55%,#a79b84 100%);box-shadow:0 0 0 1px rgba(255,240,215,.1),0 0 200px 40px rgba(255,232,190,.12);overflow:hidden}
.screen::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.035) 0 1px,transparent 1px 3px);animation:flick 4s steps(6) infinite;pointer-events:none}
@keyframes flick{0%,100%{opacity:.7}50%{opacity:1}}
.sc-k{font-size:clamp(8px,.85vw,11px);font-weight:600;letter-spacing:.32em;text-transform:uppercase;color:rgba(23,19,13,.55);margin:0}
.sc-t{font-size:clamp(24px,4.4vw,60px);font-weight:200;letter-spacing:-.02em;line-height:1.05;margin:.3em 0 .32em;color:#120f0a}
.sc-m{font-size:clamp(8px,.95vw,12px);font-weight:500;letter-spacing:.2em;text-transform:uppercase;color:rgba(23,19,13,.72);margin:0}
.sc-n{font-size:clamp(10px,1.15vw,15px);font-weight:400;line-height:1.5;max-width:34em;margin:.9em auto 0;color:rgba(23,19,13,.78)}
.cur{position:absolute;top:-9%;bottom:-7%;width:56%;z-index:2;background:linear-gradient(180deg,rgba(0,0,0,.35),transparent 18%,transparent 80%,rgba(0,0,0,.55)),repeating-linear-gradient(90deg,#3f0b11 0 16px,#5c141b 16px 25px,#2a060a 25px 38px);box-shadow:inset 0 0 40px rgba(0,0,0,.6);transition:transform 1.15s cubic-bezier(.7,0,.25,1)}
.cur.l{left:-7%;transform:translateX(-84%)}
.cur.r{right:-7%;transform:translateX(84%)}
.js .pro:not(.ready) .cur,.pro.shut .cur{transform:none}
.pel{position:absolute;left:-10%;right:-10%;top:-15%;height:13%;z-index:3;background:linear-gradient(180deg,#2a060a,#4a0f15 60%,#2a060a),#3f0b11;border-bottom:1px solid rgba(201,181,140,.55);box-shadow:0 10px 30px rgba(0,0,0,.6)}
.row{position:absolute;left:50%;display:flex;gap:calc(var(--g)*var(--k));transform:translate3d(-50%,0,var(--z));transform-style:preserve-3d}
.seat{width:calc(var(--sw)*var(--k));height:calc(var(--sw)*var(--k)*1.08);border-radius:42% 42% 12% 12%/32% 32% 10% 10%;background:linear-gradient(180deg,#5b141b 0%,#3a0b10 55%,#1c0507 100%);box-shadow:inset 0 2px 0 rgba(255,255,255,.07),inset 0 -10px 16px rgba(0,0,0,.55)}
.beam{position:absolute;inset:0;z-index:1;pointer-events:none;background:linear-gradient(180deg,rgba(255,236,200,.045),rgba(255,236,200,.01) 60%,transparent);clip-path:polygon(47% 0,53% 0,84% 44%,16% 44%)}
.ctl{position:absolute;left:0;right:0;bottom:24px;z-index:5;display:flex;justify-content:center;align-items:center;gap:28px}
.cb{width:46px;height:46px;border-radius:50%;border:1px solid rgba(201,181,140,.5);background:rgba(0,0,0,.55);color:var(--gold);font-size:16px;cursor:pointer;transition:background .3s,color .3s}
.cb:hover{background:var(--gold);color:#000}
.ctl .cap{color:var(--ink);min-width:86px;text-align:center}
.tix{list-style:none;margin:40px 0 0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
.tk{position:relative;width:100%;height:100%;text-align:left;background:transparent;border:1px solid var(--line);padding:18px 18px 16px;cursor:pointer;transition:border-color .3s;-webkit-mask:radial-gradient(circle 7px at 0 50%,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 7px at 100% 50%,#0000 98%,#000) right/51% 100% no-repeat;mask:radial-gradient(circle 7px at 0 50%,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 7px at 100% 50%,#0000 98%,#000) right/51% 100% no-repeat}
.tk:hover{border-color:#444}
.tk[aria-current="true"]{border-color:var(--gold)}
.tk .cap{color:var(--dim);font-size:10px}
.tk[aria-current="true"] .cap{color:var(--gold)}
.tk b{display:block;font-weight:400;font-size:15px;line-height:1.35;margin:12px 0 6px}
.tk span{display:block;font-size:12px;color:var(--mute)}
@media (max-width:900px){.tix{grid-template-columns:repeat(3,1fr)}}
.cnote{display:none;color:var(--soft);font-size:15px;margin:22px 0 0;text-align:center}
@media (max-width:720px){.stage{margin-top:44px;height:58vh;min-height:420px;perspective:760px;--k:.55;--dz:190px}.pro{width:84vw;top:15%}.cur.l{transform:translateX(-114%)}.cur.r{transform:translateX(114%)}.sc-n{display:none}.cnote{display:block}.beam{display:none}.tix{grid-template-columns:1fr 1fr}.ctl{bottom:16px}}"""

LIBRARY_CSS = """.lib{position:relative;margin-top:70px;height:clamp(480px,70vh,720px);overflow:hidden;perspective:1500px;perspective-origin:50% 26%;background:radial-gradient(46% 64% at 50% 12%,rgba(255,214,150,.13),transparent 62%),radial-gradient(120% 100% at 50% 0%,#100c08 0%,#000 72%);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.case{position:absolute;left:50%;bottom:20%;transform-style:preserve-3d;transform-origin:50% 100%;transform:translateX(-50%) scale(var(--s,1)) rotateX(-7deg) rotateY(var(--ry,-12deg));transition:transform .9s cubic-bezier(.2,.7,.2,1)}
.books{display:flex;align-items:flex-end;gap:5px;padding:0 28px;transform-style:preserve-3d}
.book{--d:150px;position:relative;display:block;flex:none;width:var(--t);height:var(--h);padding:0;border:0;background:none;cursor:pointer;transform-style:preserve-3d;transition:transform .6s cubic-bezier(.2,.7,.2,1);outline:none}
.book:hover,.book:focus-visible{transform:translateZ(28px) translateY(-8px)}
.book.on{transform:translateZ(96px) translateY(-30px) rotateY(-26deg)}
.book i{position:absolute;display:block}
.book .f{left:0;top:0;width:100%;height:100%;transform:translateZ(calc(var(--d)/2));display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:24px 0 18px;background:linear-gradient(90deg,rgba(0,0,0,.42),rgba(255,255,255,.07) 28%,rgba(255,255,255,0) 50%,rgba(0,0,0,.38)),var(--c);box-shadow:inset 0 0 0 1px rgba(0,0,0,.25)}
.book .f::before,.book .f::after{content:"";position:absolute;left:5px;right:5px;height:3px;border-top:1px solid var(--fo);border-bottom:1px solid var(--fo);opacity:.6}
.book .f::before{top:11px}
.book .f::after{bottom:8px}
.book:focus-visible .f{box-shadow:inset 0 0 0 1px var(--gold)}
.bt{writing-mode:vertical-rl;font-size:10px;font-weight:500;letter-spacing:.16em;line-height:1.25;text-transform:uppercase;color:var(--fo);max-height:70%;overflow:hidden}
.ba{writing-mode:vertical-rl;font-size:8px;font-weight:500;letter-spacing:.2em;text-transform:uppercase;color:var(--fo);opacity:.75}
.book .s,.book .s2{top:0;left:calc((var(--t) - var(--d))/2);width:var(--d);height:100%;background:linear-gradient(90deg,rgba(0,0,0,.6),rgba(0,0,0,.3)),var(--c)}
.book .s{transform:rotateY(90deg) translateZ(calc(var(--t)/2))}
.book .s2{transform:rotateY(-90deg) translateZ(calc(var(--t)/2))}
.book .tp{left:0;top:calc((var(--h) - var(--d))/2);width:100%;height:var(--d);transform:rotateX(90deg) translateZ(calc(var(--h)/2));background:repeating-linear-gradient(90deg,#d8cdb3 0 1px,#c4b89c 1px 3px);box-shadow:inset 0 0 0 2px var(--c)}
.plank{position:relative;height:20px;margin:0 -16px;transform-style:preserve-3d}
.plank .pf{position:absolute;inset:0;transform:translateZ(95px);background:linear-gradient(180deg,#4a321d 0%,#2a1b0f 60%,#170e07 100%);box-shadow:inset 0 1px 0 rgba(255,214,160,.28)}
.plank .pt{position:absolute;left:0;top:-85px;width:100%;height:190px;transform:rotateX(90deg) translateZ(10px);background:linear-gradient(180deg,#22170d,#3b2817)}
.plate{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) translateZ(96px);font-size:7.5px;font-weight:600;letter-spacing:.3em;text-transform:uppercase;white-space:nowrap;color:#dcc792;padding:2px 9px;border:1px solid rgba(220,199,146,.45)}
.hint{position:absolute;left:0;right:0;bottom:22px;text-align:center;color:var(--dim)}
.cat{margin-top:56px}
.scrim{position:fixed;inset:0;z-index:40;background:rgba(0,0,0,.55);opacity:0;pointer-events:none;transition:opacity .5s}
.scrim.on{opacity:1;pointer-events:auto}
.rd{position:fixed;top:0;right:0;bottom:0;z-index:50;width:min(470px,100%);overflow-y:auto;padding:40px 44px 64px;background:#060606;border-left:1px solid var(--line);transform:translateX(102%);transition:transform .65s cubic-bezier(.2,.7,.2,1)}
.rd.open{transform:none}
.rdx{background:none;border:0;padding:0;cursor:pointer;color:var(--mute);transition:color .3s}
.rdx:hover{color:var(--ink)}
.rdx:focus{outline:none}
.rdx:focus-visible{outline:1px solid rgba(201,181,140,.6);outline-offset:8px}
.cv{width:118px;height:168px;margin:40px 0 34px;padding:16px 14px;display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(90deg,rgba(0,0,0,.35),rgba(255,255,255,.06) 12%,rgba(0,0,0,0) 30%),var(--c);color:var(--fo);box-shadow:0 24px 50px rgba(0,0,0,.7),inset 0 0 0 1px rgba(0,0,0,.3);font-size:9.5px;font-weight:500;letter-spacing:.16em;line-height:1.4;text-transform:uppercase}
.cv span:last-child{opacity:.75;font-size:8px}
.rd h2{font-size:32px;line-height:1.15;margin:16px 0 8px}
.rd .au{color:var(--mute);font-size:15px;margin:0}
.rt{display:flex;align-items:center;gap:10px;margin:22px 0 6px;color:var(--mute);font-size:12px;font-weight:500;letter-spacing:.2em}
.dm{display:inline-block;width:7px;height:7px;transform:rotate(45deg);border:1px solid var(--gold)}
.dm.on{background:var(--gold)}
.rd h3{font-size:11px;font-weight:500;letter-spacing:.3em;text-transform:uppercase;color:var(--gold);margin:34px 0 10px}
.rd p.tx{color:#cfcfcf;margin:0}
@media (max-width:720px){.lib{margin-top:44px;height:58vh;min-height:430px;perspective:1100px}.case{bottom:22%}.rd{top:auto;height:84vh;width:100%;border-left:0;border-top:1px solid var(--line);padding:30px 24px 50px;transform:translateY(102%)}.cv{margin-top:26px}}"""

# ── Template ──────────────────────────────────────────────────────────────

def nav(cur):
    items = [("/writings", "Writings", "writings"), ("/lists", "Lists", "lists")]
    here = ' aria-current="page"'
    return "".join(
        f'<a href="{h}"{here if cur == k else ""}>{l}</a>' for h, l, k in items
    )


def page(*, path, title, desc, body, cur="", robots="noindex, follow", og="website",
         css="", js="", ld=None):
    url = SITE + path
    ld_html = (f'<script type="application/ld+json">\n{json.dumps(ld, indent=2)}\n</script>\n' if ld else "")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Jasim Mohammed">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#000000">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Jasim Mohammed">
<meta property="og:image" content="{SITE}/assets/img/jasim-mohammed.jpg">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{e(desc)}">
<link rel="icon" href="{FAVICON}">
<link rel="preload" href="/assets/fonts/inter-var.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.classList.add('js')</script>
<style>
{BASE_CSS}
{css}
</style>
{ld_html}</head>
<body>
<header class="hd"><div class="w">
<a class="mark" href="/">Jasim Mohammed</a>
<nav class="nav" aria-label="Primary">{nav(cur)}</nav>
</div></header>
<main>
{body}
</main>
<footer class="ft"><div class="w">
<span>&copy; 2026 Jasim Mohammed</span>
<a href="https://www.youtube.com/@jasimmohammedco" rel="me">YouTube &#8599;</a>
</div></footer>
{js}</body>
</html>
"""


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    print(f"  {rel:28s} {len(text):>7,} bytes")


def pad(n):
    return f"{n:02d}"


# ── Home ──────────────────────────────────────────────────────────────────

VENTURES = [
    ("Red Pacific Enterprises", "https://redpacificenterprises.com", "redpacificenterprises.com"),
    ("Red Dot Consultancy", "https://reddot-consultancy.com", "reddot-consultancy.com"),
    ("scalevirtual", "https://scalevirtual.co", "scalevirtual.co"),
]
vent_rows = "\n".join(
    f'<li><a class="rw" href="{u}"><span class="n">{ROMAN[i]}</span>'
    f'<span class="t">{n}<small>{d}</small></span>'
    f'<span class="m">Founder<span class="ar">&#8599;</span></span></a></li>'
    for i, (n, u, d) in enumerate(VENTURES)
)
home_body = f"""<section class="w hero">
<img class="pf rise" src="/assets/img/jasim-mohammed.jpg" alt="Jasim Mohammed" width="136" height="136">
<p class="cap gold rise d1">Founder &middot; Red Pacific Enterprises</p>
<h1 class="rise d2">Jasim Mohammed</h1>
<hr class="rule rise d3">
<p class="lede rise d4">I founded <a href="https://reddot-consultancy.com">Red Dot Consultancy</a>, where we work with established businesses on strategy and digital solutions, and <a href="https://scalevirtual.co">scalevirtual</a>, which helps agencies manage their operations and grow without complexity.</p>
</section>
<section class="w sec">
<p class="cap gold sec-h">Ventures</p>
<ol class="rows">
{vent_rows}
</ol>
</section>"""

PERSON = {
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "Jasim Mohammed",
    "url": f"{SITE}/",
    "image": f"{SITE}/assets/img/jasim-mohammed.jpg",
    "email": "mailto:hello@reddot-consultancy.com",
    "jobTitle": "Founder",
    "description": DESC,
    "founder": None,
    "worksFor": [
        {"@type": "Organization", "name": "Red Pacific Enterprises", "url": "https://redpacificenterprises.com"},
        {"@type": "Organization", "name": "Red Dot Consultancy", "url": "https://reddot-consultancy.com"},
        {"@type": "Organization", "name": "scalevirtual", "url": "https://scalevirtual.co"},
    ],
    "owns": {"@type": "Organization", "name": "Red Pacific Enterprises", "url": "https://redpacificenterprises.com"},
    "sameAs": [
        "https://www.youtube.com/@jasimmohammedco",
        "https://redpacificenterprises.com",
        "https://reddot-consultancy.com",
        "https://scalevirtual.co",
    ],
}
del PERSON["founder"]

print("Building:")
write("index.html", page(path="/", title="Jasim Mohammed", desc=DESC, body=home_body,
                         robots="index, follow, max-image-preview:large, max-snippet:-1",
                         og="profile", css=HOME_CSS, ld=PERSON))

# ── Writings ──────────────────────────────────────────────────────────────

write("writings/index.html", page(
    path="/writings", title="Writings | Jasim Mohammed", desc=DESC, cur="writings",
    body="""<section class="w ph">
<p class="cap gold rise">Writings</p>
<h1 class="rise d1">Writings</h1>
<p class="sub rise d2">See you soon.</p>
</section>"""))

# ── Lists index ───────────────────────────────────────────────────────────

lists_rows = f"""<li><a class="rw" href="/lists/movies"><span class="n">I</span><span class="t">Movies<small>The Screening Room</small></span><span class="m">{len(FILMS)} films<span class="ar">&#8594;</span></span></a></li>
<li><a class="rw" href="/lists/books"><span class="n">II</span><span class="t">Books<small>The Library</small></span><span class="m">{len(BOOKS)} volumes<span class="ar">&#8594;</span></span></a></li>
<li><a class="rw" href="/lists/places"><span class="n">III</span><span class="t">Places<small>The Atlas</small></span><span class="m">Coming soon<span class="ar">&#8594;</span></span></a></li>"""

write("lists/index.html", page(
    path="/lists", title="Lists | Jasim Mohammed", desc=DESC, cur="lists",
    body=f"""<section class="w ph">
<p class="cap gold rise">Lists</p>
<h1 class="rise d1">Lists</h1>
<p class="sub rise d2">A running catalogue of films, books, and places.</p>
</section>
<section class="w" style="padding-top:70px">
<ol class="rows rise d3">
{lists_rows}
</ol>
</section>"""))

# ── Places ────────────────────────────────────────────────────────────────

write("lists/places.html", page(
    path="/lists/places", title="Places | Jasim Mohammed", desc=DESC, cur="lists",
    body="""<section class="w ph">
<p class="cap gold rise">Lists &middot; III</p>
<h1 class="rise d1">The Atlas</h1>
<p class="sub rise d2">Empty for now. Logging soon.</p>
</section>"""))

# ── Movies: the screening room ────────────────────────────────────────────

ROWS = [  # bottom px, z px, seats, seat width, gap
    (-86, 300, 12, 70, 12),
    (8, 140, 14, 64, 10),
    (82, -20, 16, 58, 9),
    (138, -180, 18, 52, 8),
]
rows_html = "\n".join(
    f'<div class="row" style="bottom:{b}px;--z:{z}px;--sw:{sw}px;--g:{g}px">' + '<i class="seat"></i>' * n + "</div>"
    for b, z, n, sw, g in reversed(ROWS)
)
f0 = FILMS[0]
tix = "\n".join(
    f'<li><button class="tk" type="button" aria-current="{"true" if i == 0 else "false"}">'
    f'<span class="cap">No. {pad(i + 1)}</span><b>{e(f["title"])}</b><span>{f["year"]}</span></button></li>'
    for i, f in enumerate(FILMS)
)
theatre_body = f"""<section class="w ph">
<p class="cap gold rise">Lists &middot; I</p>
<h1 class="rise d1">The Screening Room</h1>
<p class="sub rise d2">Ten films. Use the arrows, or choose a ticket.</p>
</section>
<section class="stage rise d3" id="stage" aria-label="Screening room">
<div class="beam"></div>
<div class="room" id="room">
<div class="wall l"></div><div class="wall r"></div><div class="floor"></div>
<div class="pro" id="pro">
<div class="pel"></div>
<div class="screen" aria-live="polite"><div>
<p class="sc-k" id="sk">Now showing &middot; 01 / {pad(len(FILMS))}</p>
<h2 class="sc-t" id="st">{e(f0["title"])}</h2>
<p class="sc-m" id="sm">{e(f0["director"])} &middot; {f0["year"]}</p>
<p class="sc-n" id="sn">{e(f0["note"])}</p>
</div></div>
<div class="cur l"></div><div class="cur r"></div>
</div>
{rows_html}
</div>
<div class="ctl"><button class="cb" type="button" id="prev" aria-label="Previous film">&#8592;</button><span class="cap" id="cnt">01 / {pad(len(FILMS))}</span><button class="cb" type="button" id="next" aria-label="Next film">&#8594;</button></div>
</section>
<section class="w">
<p class="cnote" id="cn">{e(f0["note"])}</p>
<ol class="tix" id="tix">
{tix}
</ol>
</section>
<script type="application/json" id="films">{json.dumps(FILMS)}</script>"""

THEATRE_JS = """<script>
(function(){
var F=JSON.parse(document.getElementById('films').textContent),n=F.length,i=0,busy=false;
var $=function(id){return document.getElementById(id)};
var pro=$('pro'),stage=$('stage'),room=$('room'),tix=[].slice.call(document.querySelectorAll('.tk'));
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function p(x){return (x<10?'0':'')+x}
function paint(){var f=F[i];
 $('sk').textContent='Now showing \\u00b7 '+p(i+1)+' / '+p(n);
 $('st').textContent=f.title;$('sm').textContent=f.director+' \\u00b7 '+f.year;$('sn').textContent=f.note;$('cn').textContent=f.note;
 $('cnt').textContent=p(i+1)+' / '+p(n);
 tix.forEach(function(t,k){t.setAttribute('aria-current',k===i?'true':'false')});
 if(history.replaceState)history.replaceState(null,'','#film-'+(i+1));}
function go(j){j=(j+n)%n;if(j===i||busy)return;
 if(reduce){i=j;paint();return}
 busy=true;pro.classList.add('shut');
 setTimeout(function(){i=j;paint();pro.classList.remove('shut');setTimeout(function(){busy=false},1000)},1150);}
$('prev').onclick=function(){go(i-1)};$('next').onclick=function(){go(i+1)};
tix.forEach(function(t,k){t.onclick=function(){go(k);stage.scrollIntoView({behavior:reduce?'auto':'smooth',block:'center'})}});
addEventListener('keydown',function(ev){if(ev.key==='ArrowLeft')go(i-1);else if(ev.key==='ArrowRight')go(i+1)});
var m=/#film-(\\d+)/.exec(location.hash);if(m){var k=+m[1]-1;if(k>=0&&k<n)i=k}
paint();setTimeout(function(){pro.classList.add('ready')},reduce?0:450);
if(!reduce&&matchMedia('(pointer:fine)').matches){
 stage.addEventListener('mousemove',function(ev){var r=stage.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width-.5,y=(ev.clientY-r.top)/r.height-.5;
  room.style.setProperty('--ry',(x*6).toFixed(2)+'deg');room.style.setProperty('--rx',(-y*3).toFixed(2)+'deg')});
 stage.addEventListener('mouseleave',function(){room.style.setProperty('--ry','0deg');room.style.setProperty('--rx','0deg')});}
})();
</script>
"""

write("lists/movies.html", page(
    path="/lists/movies", title="Movies | Jasim Mohammed", desc=DESC, cur="lists",
    css=THEATRE_CSS, js=THEATRE_JS, body=theatre_body))

# ── Books: the library ────────────────────────────────────────────────────

spines = "\n".join(
    f'<button class="book" type="button" data-b="{i}" style="--t:{b["t"]}px;--h:{b["h"]}px;--c:{b["c"]};--fo:{b["f"]}" '
    f'aria-label="{e(b["title"])} by {e(b["author"])}. Read the note and review.">'
    f'<i class="f"><span class="bt">{e(b["title"])}</span><span class="ba">{e(b["spine"])}</span></i>'
    f'<i class="s"></i><i class="s2"></i><i class="tp"></i></button>'
    for i, b in enumerate(BOOKS)
)
catalogue = "\n".join(
    f'<li><button class="rw" type="button" data-b="{i}"><span class="n">{pad(i + 1)}</span>'
    f'<span class="t">{e(b["title"])}<small>{e(b["author"])}</small></span>'
    f'<span class="m">Read<span class="ar">&#8599;</span></span></button></li>'
    for i, b in enumerate(BOOKS)
)
library_body = f"""<section class="w ph">
<p class="cap gold rise">Lists &middot; II</p>
<h1 class="rise d1">The Library</h1>
<p class="sub rise d2">Ten volumes. Choose a spine to read the note and review.</p>
</section>
<section class="lib rise d3" id="lib" aria-label="Library shelf">
<div class="case" id="case">
<div class="books" id="books">
{spines}
</div>
<div class="plank"><i class="pt"></i><i class="pf"></i><span class="plate">Volumes I &ndash; {ROMAN[len(BOOKS) - 1]}</span></div>
</div>
<p class="cap hint">Select a spine</p>
</section>
<section class="w cat">
<p class="cap gold" style="margin-bottom:28px">Catalogue</p>
<ol class="rows sm">
{catalogue}
</ol>
</section>
<div class="scrim" id="scrim"></div>
<aside class="rd" id="rd" aria-hidden="true" aria-labelledby="rdt">
<button class="rdx cap" type="button" id="rdx">Close &#8594;</button>
<div class="cv" id="cv"><span id="cvt"></span><span id="cva"></span></div>
<p class="cap gold" id="rdk"></p>
<h2 id="rdt"></h2>
<p class="au" id="rda"></p>
<div class="rt" id="rdr"></div>
<h3>Note</h3>
<p class="tx" id="rdn"></p>
<h3>Review</h3>
<p class="tx" id="rdv"></p>
</aside>
<script type="application/json" id="books-data">{json.dumps(BOOKS)}</script>"""

LIBRARY_JS = """<script>
(function(){
var B=JSON.parse(document.getElementById('books-data').textContent),n=B.length;
var $=function(id){return document.getElementById(id)};
var lib=$('lib'),cs=$('case'),bk=$('books'),rd=$('rd'),sc=$('scrim');
var books=[].slice.call(document.querySelectorAll('.book')),last=null;
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function p(x){return (x<10?'0':'')+x}
function fit(){cs.style.setProperty('--s',Math.min(1,(lib.clientWidth-28)/bk.scrollWidth).toFixed(3))}
fit();addEventListener('resize',fit);
function open(k){var b=B[k];
 books.forEach(function(el,j){el.classList.toggle('on',j===k)});
 var cv=$('cv');cv.style.setProperty('--c',b.c);cv.style.setProperty('--fo',b.f);
 $('cvt').textContent=b.title;$('cva').textContent=b.spine;
 $('rdk').textContent='Volume '+p(k+1)+' of '+p(n);
 $('rdt').textContent=b.title;$('rda').textContent=b.author;
 var r='';for(var s=0;s<5;s++)r+='<span class="dm'+(s<b.rating?' on':'')+'"></span>';
 $('rdr').innerHTML=r+'<span>'+b.rating+' / 5</span>';
 $('rdn').textContent=b.note;$('rdv').textContent=b.review;
 rd.classList.add('open');rd.setAttribute('aria-hidden','false');sc.classList.add('on');rd.scrollTop=0;
 if(history.replaceState)history.replaceState(null,'','#book-'+(k+1));
 $('rdx').focus({preventScroll:true});}
function close(){rd.classList.remove('open');rd.setAttribute('aria-hidden','true');sc.classList.remove('on');
 books.forEach(function(el){el.classList.remove('on')});
 if(history.replaceState)history.replaceState(null,'',location.pathname);
 if(last)last.focus({preventScroll:true});}
[].slice.call(document.querySelectorAll('[data-b]')).forEach(function(el){
 el.addEventListener('click',function(){last=el;open(+el.getAttribute('data-b'))})});
$('rdx').onclick=close;sc.onclick=close;
addEventListener('keydown',function(ev){if(ev.key==='Escape'&&rd.classList.contains('open'))close()});
var m=/#book-(\\d+)/.exec(location.hash);if(m){var k=+m[1]-1;if(k>=0&&k<n)setTimeout(function(){open(k)},reduce?0:600)}
if(!reduce&&matchMedia('(pointer:fine)').matches){
 lib.addEventListener('mousemove',function(ev){var r=lib.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width-.5;
  cs.style.setProperty('--ry',(-12+x*18).toFixed(2)+'deg')});
 lib.addEventListener('mouseleave',function(){cs.style.setProperty('--ry','-12deg')});}
})();
</script>
"""

write("lists/books.html", page(
    path="/lists/books", title="Books | Jasim Mohammed", desc=DESC, cur="lists",
    css=LIBRARY_CSS, js=LIBRARY_JS, body=library_body))
print("done")
