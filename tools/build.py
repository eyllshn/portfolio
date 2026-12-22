"""Builds the case-study pages for Eylül's portfolio into ../work/.
Run from the repo root: python3 tools/build.py"""
import html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))

OUT = os.path.join(HERE, '..', 'work')
DIMS = {}
for line in open(os.path.join(HERE, 'dims.txt')):
    p = line.split()
    if len(p) == 3:
        DIMS[p[0]] = (int(p[1]), int(p[2]))

e = html.escape


def media(src, cap='', alt='', bg=None, fit=None):
    """src relative to work/img. mp4 -> looping video with poster."""
    style = f' style="background:{bg}"' if bg else ''
    if src.endswith('.mp4'):
        base = src[:-4]
        w, h = DIMS.get(base + '-poster.webp', (16, 9))
        el = (f'<video src="img/{src}" poster="img/{base}-poster.webp" autoplay muted loop playsinline '
              f'width="{w}" height="{h}" aria-label="{e(alt or cap)}"></video>')
    else:
        w, h = DIMS.get(src, (0, 0))
        wh = f' width="{w}" height="{h}"' if w else ''
        cls = ' class="svg"' if src.endswith('.svg') else ''
        el = f'<img src="img/{src}" alt="{e(alt or cap)}"{wh}{cls} loading="lazy" decoding="async">'
    fc = f'<figcaption>{e(cap)}</figcaption>' if cap else ''
    return f'<figure{style}{" data-fit=" + fit if fit else ""}>{el}{fc}</figure>'


def ratio(src):
    if src.endswith('.mp4'):
        src = src[:-4] + '-poster.webp'
    w, h = DIMS.get(src, (0, 0))
    return w / h if h else 0


def figs(items, layout='full'):
    rs = [ratio(i['src']) for i in items]
    if layout in ('two', 'pair') and all(rs):
        # equal heights: each figure's width share follows its aspect ratio
        return '<div class="figs row">' + ''.join(
            media(**i).replace('<figure', f'<figure data-r="{r:.4f}" style="flex:{r:.4f} 1 0"', 1) for i, r in zip(items, rs)) + '</div>'
    return f'<div class="figs {layout}">' + ''.join(media(**i) for i in items) + '</div>'


def section(num, label, heading='', body=(), extra=''):
    ps = ''.join(f'<p>{b}</p>' for b in body)
    h = f'<h2>{heading}</h2>' if heading else ''
    return (f'<section class="cs" id="s{num}"><div class="lab"><span>{num}</span>{e(label)}</div>'
            f'<div class="txt">{h}{ps}</div></section>{extra}')


PROJECTS = ['tangram', 'router402', 'namoshi', 'notdevcon', 'hyperdoz', 'cetuk', 'commencis']
NAMES = {'commencis': 'Commencis .NET Boot Camp', 'cetuk': 'Çetük', 'hyperdoz': 'Hyperliquid TR & HyperDoz', 'router402': 'Router402', 'notdevcon': 'NOTDEVCON', 'namoshi': 'Namoshi', 'tangram': 'Tangram'}
KIND = {'commencis': 'Identity · Digital · Print', 'cetuk': 'Product · Toy · Packaging', 'hyperdoz': 'Logo · Sub-brand identity · Merch', 'router402': 'Brand · UI/UX · Motion', 'notdevcon': 'Event identity', 'namoshi': 'Branding · Product',
        'tangram': 'Product · Industrial design'}
COVER = {'commencis': '../img/cover_commencis.jpg', 'cetuk': '../img/cover_cetuk.jpg', 'hyperdoz': '../img/cover_hyperdoz.jpg', 'router402': '../img/cover_router402.jpg', 'notdevcon': '../img/cover_notdevcon.jpg',
         'namoshi': '../img/cover_namoshi.jpg', 'tangram': '../img/cover_tangram.jpg'}


THEMES = {
    # each case page has one fixed background picked from its own artwork (no light/dark toggle)
    'router402': ':root{color-scheme:dark;--bg:#000000;--card:#0f0f0f;--line:#262626;--ink:#EDE8DF;--mute:#8a847a}',
    'notdevcon': ':root{color-scheme:dark;--bg:#033236;--card:#0a3f43;--line:#1e5458;--ink:#EDE8DF;--mute:#9fb3b0}',
    'namoshi': ':root{color-scheme:dark;--bg:#03003f;--card:#0b0850;--line:#221e6a;--ink:#EDE8DF;--mute:#8a847a}',
    'hyperdoz': ':root{color-scheme:dark;--bg:#062822;--card:#0b342c;--line:#1d4a40;--ink:#EDE8DF;--mute:#9fb5ad}',
}

def page(pid, accent, kicker, lede, meta, hero, body, links=(), head_extra='', tail_extra='', cover_first=False):
    nxt = PROJECTS[(PROJECTS.index(pid) + 1) % len(PROJECTS)]
    dl = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in meta)
    ls = ''.join(f'<a href="{u}">{e(t)} ↗</a>' for t, u in links)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{NAMES[pid]} · Eylül Şahin</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="case.css">
<style>:root{{--acc:{accent}}}{THEMES.get(pid,'')}</style>
{head_extra}
</head>
<body>
<header class="bar"><a href="../index.html#works" class="back">← Eylül Şahin</a><span class="pn">{NAMES[pid]}</span><span></span></header>
{f'<div class="cover">{hero}</div>' if cover_first else ''}
<main>
<section class="title{' after' if cover_first else ''}">
 <p class="kick">{e(kicker)}</p>
 <h1{' class="vh"' if cover_first else ''}>{NAMES[pid]}</h1>
 <p class="lede">{lede}</p>
 <dl class="meta">{dl}</dl>
 {f'<div class="links">{ls}</div>' if ls else ''}
</section>
{'' if cover_first else f'<div class="hero">{hero}</div>'}
{body}
</main>
<a class="next" href="{nxt}.html"><span class="nl">Next project</span><span class="nn">{NAMES[nxt]} →</span><span class="nk">{KIND[nxt]}</span><img src="{COVER[nxt]}" alt="" loading="lazy"></a>
<footer><a href="../index.html#works">← Back to all work</a><span>© 2026 Eylül Şahin</span></footer>
<script src="case.js"></script>
{tail_extra}
</body>
</html>
'''


pages = {}

# ---------------- Router402
pages['router402'] = page(
    'router402', '#6b6bff', 'Case study · ETHGlobal HackMoney 2026 finalist',
    'An AI gateway where you pay per message: no subscriptions, no accounts, and your money stays yours.',
    [('Role', 'Product designer (solo design)'), ('Team', 'Engineering & blockchain by the team'),
     ('Year', '2026'), ('Type', 'Web app · Brand · Motion')],
    media('router402/hero.mp4', 'The live site, router402.xyz', bg='#000'),
    section('01', 'Overview', 'Pay only for what you use.', [
        'Router402 lets people use AI models like Claude and Gemini and pay only for what they use: tiny amounts, per message, with no subscription and no prepaid balance.',
        'I designed the entire experience: the brand, the interface, and the motion. My job was to take something built on complex payment technology and make it feel as simple as any everyday app.'])
    + section('02', 'The challenge', 'Make the blockchain invisible.', [
        'Paying with crypto usually feels intimidating: wallet pop-ups, gas fees, seed phrases, confirmation screens. For Router402 to feel like a real product, all of that had to disappear. The core design challenge was making it feel like sending a message, not making a transaction.'])
    + section('03', 'A system from a single dot', 'One motif, from a single mark to a full-screen field.', [
        'The whole identity grows from one element: a dot. The “O” in the logo, the pixels in the 402 wordmark, the nodes in the interface, and the thousands of particles drifting across the background.',
        'One motif, scaled from a single mark all the way up to a full-screen field, keeping everything feeling like one system.'])
    + '<div class="figs full"><figure class="dark"><div class="p5" id="fld" style="height:clamp(260px,40vh,440px)"></div><figcaption>Particle field, the dot at full scale</figcaption></figure></div>'
    + '''<div class="brand"><div class="bx dark"><span class="bl">Logo</span><img src="img/router402/logo.svg" alt="Router402 logo" class="svg"></div>
<div class="bx"><span class="bl">Colour</span><div class="sw"><i style="background:#000"></i><b>#000000</b></div><div class="sw"><i style="background:#1D1DFF"></i><b>#1D1DFF</b></div><div class="sw"><i style="background:#EDEDED"></i><b>#EDEDED</b></div></div>
<div class="bx"><span class="bl">Type</span><p class="ty" style="font-family:'Space Grotesk'">Aa Gg</p><small>Space Grotesk, display</small><p class="ty" style="font-family:'Space Mono',monospace">Aa 402</p><small>Space Mono, labels</small></div></div>'''
    + section('04', 'The interface', 'A calm, focused chat.', [
        'You switch between AI models from a single dropdown, and everything about payment happens quietly in the background: no wallet pop-ups between messages. The interface stays simple so the technology underneath can be complex.'])
    + figs([dict(src='router402/chat.webp', cap='router402.xyz/app')])
    + '<ul class="pts"><li><b>Model switcher</b>Swap between AI models from one dropdown.</li><li><b>No pop-ups</b>Payment stays quiet between messages.</li><li><b>Usage in analytics</b>Every bit of spend, tracked in one place.</li></ul>'
    + section('05', 'Motion', 'The identity in motion.', [
        'Motion carries the brand. I built the animations in p5.js: a dot-matrix wordmark that flickers at its edges, a terminal that types itself, and a field of particles that flows like a current. They aren’t decoration; they’re the identity in motion.'])
    + '''<div class="figs two"><figure class="dark"><div class="p5 mid" id="wm"></div><figcaption>Wordmark, edge strobe</figcaption></figure><figure class="dark"><div class="p5 mid" id="term" style="max-width:210px;margin:auto"></div><figcaption>Terminal, typewriter</figcaption></figure></div>
<p class="try"><a href="https://editor.p5js.org/eyllshn07/sketches/ioh8_S0ZT">Coded in p5.js. Open the sketch and tweak it live ↗</a></p>''',
    links=[('Live site', 'https://www.router402.xyz'), ('GitHub', 'https://github.com/itublockchain/hackmoney-router402'),
           ('VS Code extension', 'https://marketplace.visualstudio.com/items?itemName=router402xyz.router402-vscode'),
           ('ETHGlobal showcase', 'https://ethglobal.com/showcase/router402-b717q')],
    head_extra='<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500&family=Space+Mono&display=swap" rel="stylesheet">',
    tail_extra='''<script src="https://cdnjs.cloudflare.com/ajax/libs/p5.js/1.11.1/p5.min.js"></script>
<script src="router-sketches.js"></script>
<script>{const S=window.RouterSketches,on=!matchMedia('(prefers-reduced-motion: reduce)').matches;
if(S&&window.p5&&on){const m=(id,f)=>{const el=document.getElementById(id);if(!el)return;const io=new IntersectionObserver(es=>{if(es[0].isIntersecting){io.disconnect();new p5(f,el)}});io.observe(el)};
m('wm',S.wordmark);m('term',S.terminal);const fe=document.getElementById('fld');m('fld',p=>S.field(p,fe));}}</script>''')

# ---------------- NOTDEVCON
pages['notdevcon'] = page(
    'notdevcon', '#8fd18a', 'Event branding · ITU Blockchain',
    'A blockchain conference built around two opposing pictures of the future.',
    [('Role', 'Identity, illustration & type'), ('Context', 'ITU Blockchain, as Head of Design'),
     ('Year', '2023'), ('Type', 'Event identity · Print · Merch')],
    media('notdevcon/poster-landscape.webp', 'Event banner, lu.ma listing · 14 November, ITU Blockchain'),
    section('01', 'The idea', 'One shape. Two futures. Joined at the seam.', [
        'The event was split in two: Solarpunk and Cypherpunk. One imagines a bright, green, open future, the other a dark, encrypted, underground one. Instead of choosing between them, the identity holds both at once.',
        'The poster puts the whole concept into a single object: a luminous world inside the top of the octahedron, and hanging beneath it the other half, with matrix-green corridors, masks and surveillance.'])
    + figs([dict(src='notdevcon/poster.webp', cap='The octahedron poster'),
            dict(src='notdevcon/sticker-descent.webp', cap='Sticker, the descent')], 'two')
    + section('02', 'In the wild', 'Built for social.', [
        'Each post was laid out in two formats, the square feed version beside the wide banner, so the identity held together across every channel.'])
    + figs([dict(src='notdevcon/countdown.webp', cap='Countdown, feed'),
            dict(src='notdevcon/countdown-banner.webp', cap='Countdown, banner')], 'pair')
    + figs([dict(src='notdevcon/speaker-vitalik.webp', cap='Speaker, feed'),
            dict(src='notdevcon/speaker-vitalik-banner.webp', cap='Speaker, banner')], 'pair')
    + figs([dict(src='notdevcon/ens-partnership.webp', cap='Partnership, feed'),
            dict(src='notdevcon/ens-partnership-banner.webp', cap='Partnership, banner')], 'pair')
    + section('03', 'The event', 'And then it was real.', [
        'Signage, merch and a stage at ITU Maçka on 14 November 2023, with Vitalik Buterin closing the day.'])
    + figs([dict(src='notdevcon/event-backdrop.webp', cap='Backdrop, printed signage'),
            dict(src='notdevcon/event-tee.webp', cap='Merch, tee back print')], 'two')
    + figs([dict(src='notdevcon/event-venue.webp', cap='Stage, NOT · DEVCON, ITU Maçka hall'),
            dict(src='notdevcon/event-stage-vitalik.webp', cap='Keynote, Vitalik Buterin, “Values Behind Crypto”')], 'two'))

# ---------------- Namoshi
pal = [('050132', 1), ('07004B', 1), ('003C95', 1), ('275FB3', 1), ('C9DEFF', 0),
       ('EC9600', 0), ('F7B129', 0), ('FFC581', 0), ('FFDB8C', 0), ('FFF6E6', 0)]
palette = '<div class="pal">' + ''.join(
    f'<div style="background:#{h};color:{"#fff" if d else "#07004B"}">#{h}</div>' for h, d in pal) + '</div>'
pages['namoshi'] = page(
    'namoshi', '#9db9ff', 'Visual design · Branding · Product',
    'Identity and product for a decentralized name service.',
    [('Year', '2025'), ('Project', 'Personal project, with Utku'),
     ('Role', 'Brand identity, logo system, UI/UX'), ('Discipline', 'Identity & product')],
    media('namoshi/hero.webp', 'Primary lockup'),
    section('01', 'Intro', 'Claim your name.', [
        'Namoshi is a decentralized name service on Citrea, Bitcoin’s first ZK-rollup L2: register your .citrea and .btc name, build a Web3 profile, and track your portfolio.',
        'The work spans the full identity and the product interface, built around elegance, balance and fluid motion: an organic, soft-curved mark reading as harmony and continuous movement.'])
    + section('02', 'Identity · the mark', 'A single continuous form, motion held still.', [
        'Two soft interlocking forms: harmony and continuous movement. The mark comes in two finishes.'])
    + figs([dict(src='namoshi/mark-blue-grad.svg', cap='Indigo gradient', bg='#fff'),
            dict(src='namoshi/mark-orange-grad.svg', cap='Warm gold gradient', bg='#fff')], 'two logos')
    + figs([dict(src='namoshi/mark-black.svg', cap='Symbol', bg='#fff'),
            dict(src='namoshi/lockup-black.svg', cap='Symbol + wordmark', bg='#fff')], 'two logos')
    + section('03', 'Logo system', 'Colour and reversal.', [])
    + figs([dict(src='namoshi/lockup-blue-grad.svg', cap='On deep indigo', bg='#07004B'),
            dict(src='namoshi/lockup-orange-grad.svg', cap='On orange', bg='#EC9600'),
            dict(src='namoshi/lockup-white.svg', cap='Reversed, white', bg='#050132'),
            dict(src='namoshi/lockup-black.svg', cap='Positive, black', bg='#FFF6E6')], 'two logos')
    + section('04', 'Colour and type', 'Indigo to orange.', [
        'The logotype is set in Aclonica, with Helvetica Neue as the supporting face.'])
    + palette
    + section('05', 'Product · UI/UX', 'The same identity, made usable.', [
        'A search-first product where every screen carries the mark’s calm, fluid language. Namoshi wasn’t just branded; it was designed and built as a working product.',
        'A single search bar is the front door, with an animated wave field echoing the mark’s motion and soft pill controls throughout.'])
    + figs([dict(src='namoshi/ui-search.mp4', cap='Search & register, the wave-field home')])
    + section('06', 'Profiles and portfolio', 'A name is a public identity.', [
        'A name isn’t just a domain; it’s a public Web3 identity card, so the profile is legible, shareable and consistent. The name also becomes a hub: your identity and your assets in one calm dashboard.'])
    + figs([dict(src='namoshi/ui-profile.webp', cap='Name profile: nickname, avatar, address, links'),
            dict(src='namoshi/ui-portfolio.webp', cap='Portfolio: net worth, assets over time, holdings')], 'two')
    + section('07', 'Motion and applications', 'Identity in motion, out in the wild.', [])
    + figs([dict(src='namoshi/motion.mp4', cap='A single continuous form, looping')])
    + figs([dict(src='namoshi/banner-citrea.webp', cap='Announcement banner, now live on Citrea')])
    + figs([dict(src='namoshi/card.webp', cap='Name card, eyllsh.citrea'),
            dict(src='namoshi/banner-discount.webp', cap='Campaign, holder offer')], 'two')
    + figs([dict(src='namoshi/banner-juiceswap.webp', cap='Partnership, namoshi × Juice Swap')]),
    links=[('Visit the live product', 'https://www.namoshi.xyz/')])

# ---------------- Tangram
tags = ['Portable', 'Foldable', 'Tactile control', 'OLED display', 'Compact form', 'Premium aluminum', 'Travel-friendly']
ins = [('01', 'Temporal friction.', 'Working across 3+ zones triggers mental context-switching ~12× a day, draining focus into decision fatigue. Tools show raw data, not meaning.'),
       ('02', 'App fatigue.', 'Nomads already live on a crowded screen. A physical object you can spin, tap, or open signals “working mode” far faster than one more widget, without pulling you back into the display.'),
       ('03', 'Power autonomy.', 'Nomads prize untethered devices; most want one that lasts a full working week. A low-power display and BLE target a ~10-day battery, so it travels light.')]
apps = [('tg-app-1', 'Dashboard', 'A quick read on active time zones and daily productivity: compare local times across countries while tracking total focus.'),
        ('tg-app-2', 'Time zones', 'Add and manage multiple countries by workflow: coordinate international schedules and switch between working environments.'),
        ('tg-app-3', 'Analytics', 'Completed focus sessions and productivity across locations: monitor habits, compare focus scores, review daily patterns.'),
        ('tg-app-4', 'Session details', 'Deeper insight into a session: productivity rate, completed tasks, distractions and active hours, turned into feedback.')]
pages['tangram'] = page(
    'tangram', '#a8561a', 'Product · Industrial design · University course project',
    'A foldable focus timer for digital nomads.',
    [('Year', '2026'), ('Role', 'Industrial design · Concept · CMF · UX'),
     ('Tools', 'Blender · KeyShot · Figma'), ('Context', 'University course project')],
    media('tangram/hero-collection.webp', 'The Tangram collection'),
    section('01', 'Overview', 'From a portable disc to a desktop timer.', [
        'Tangram is a compact physical productivity tool that folds from a portable disc into a focused desktop timer. A rotating control ring, a folding body and tactile interaction create a distraction-free way to manage focus time, and to stay aware of the world you’re working across.'])
    + '<ul class="tags">' + ''.join(f'<li>{e(t)}</li>' for t in tags) + '</ul>'
    # product film: landscape cut on desktop, vertical cut on phones; only the visible one loads
    + '<div class="figs full film"><figure class="fd"><video data-src="img/tangram/film-desktop.mp4" poster="img/tangram/film-desktop-poster.webp" muted loop playsinline controls preload="none" width="1600" height="900" aria-label="Tangram product film"></video></figure>'
      '<figure class="fm"><video data-src="img/tangram/film-mobile.mp4" poster="img/tangram/film-mobile-poster.webp" muted loop playsinline controls preload="none" width="720" height="1280" aria-label="Tangram product film"></video></figure></div>'
    + """<style>.film .fm{display:none}@media(max-width:760px){.film .fd{display:none}.film .fm{display:block}.film video{max-height:none}}</style>
<script>{const v=document.querySelector(matchMedia('(max-width:760px)').matches?'.film .fm video':'.film .fd video');v.src=v.dataset.src;
if(!matchMedia('(prefers-reduced-motion: reduce)').matches)new IntersectionObserver(es=>es.forEach(x=>x.isIntersecting?v.play().catch(()=>{}):v.pause()),{threshold:.4}).observe(v);}</script>"""
    + section('02', 'Concept', 'The problem with time, for people who work everywhere.', [
        'For digital nomads, time isn’t a fixed schedule; it’s a moving overlap of zones. Existing tools separate time tracking from time-zone awareness, forcing constant mental math.'])
    + '<ol class="ins">' + ''.join(f'<li><span>{n}</span><b>{e(t)}</b><p>{e(b)}</p></li>' for n, t, b in ins) + '</ol>'
    + '<p class="pull">Tangram doesn’t just count down. It turns focus into a tangible ritual, and makes the active-work state legible across distant places.</p>'
    + section('03', 'Process', 'From loose forms to a folding disc.', [
        'Early exploration ran through cubes, hexagons, domes and bottle forms before converging on a compact disc that opens. Sketching centred on how the object sits in the hand, how it transforms, and how a single gesture, rotating a ring, could carry the whole interaction.'])
    + figs([dict(src='tangram/sketches.webp', cap='Sketchbook, form & interaction studies')])
    + section('04', 'Development', 'One object, two modes.', [
        'The final architecture folds flat to carry and hinges open into a standing desktop timer: a four-step transformation that lifts the OLED face upright while the weighted base keeps it stable.'])
    + figs([dict(src='tangram/unfolding.webp', cap='Unfolding sequence'), dict(src='tangram/unfolding.mp4', cap='In motion')], 'two')
    + section('', '', '', ['The folding structure and hinge were refined across the CMF range, in warm and cool anodized-aluminum tones.'])
    + figs([dict(src='tangram/color-options.webp', cap='CMF exploration')])
    + section('05', 'Details', 'Mechanism and materials.', [
        'A CNC-machined aluminum body houses a contactless system: an integrated magnet ring tracks the rotating dial through a sensor beneath it, so there’s no mechanical wear. A base-mounted Li-Po pack lowers the centre of gravity; the MCU runs the timer logic and Bluetooth; ultra-thin FPC ribbon cables route through the hollow hinge axle to the moving display.'])
    + '<div class="xp"><figure class="xs"><img src="img/tangram/exploded-stack.webp" alt="Exploded view of Tangram: screen, frame, rings, body parts, MCU, magnet ring and battery" width="747" height="1188" loading="lazy"><figcaption>Exploded view</figcaption></figure><div class="xd"><p class="bl">Technical details</p><ul>' + ''.join(
        f'<li><img src="img/tangram/part-{k}.webp" alt="" width="160" height="160" loading="lazy"><div><b>{e(t)}</b><p>{e(d)}</p></div></li>' for k, t, d in [
        ('magnet', 'Integrated magnet ring', 'A rotating magnetic ring that tracks dial movement through a contactless sensor underneath, so there is no mechanical wear.'),
        ('battery', 'Li-Po battery', 'A rechargeable pack in the base gives cordless power and lowers the centre of gravity for stability.'),
        ('mcu', 'Main MCU', 'The microcontroller runs the timer logic, reads sensor data and manages the Bluetooth (BLE) link to the app.'),
        ('hinge', 'Hinge cable routing', 'Wires run through the hollow hinge axle, keeping electronics hidden and protected as the screen moves.'),
        ('fpc', 'FPC cables', 'Ultra-thin flexible ribbon circuits carry data and power between the static board and the moving display.')]) + '</ul></div></div>'
    + section('', '', '', ['Rotate the base ring to set the focus duration; tap and rotate to browse countries and read local time. When a session ends, the focus data syncs to the companion app over Bluetooth.'])
    + section('06', 'Companion app', 'The timer, as a digital interface.', [
        'The mobile app extends the physical timer into a digital interface: add and manage multiple time zones, customise workflows, and sync your daily schedule with the device over Bluetooth.',
        'Unlike timer apps built only around countdowns, it supports dynamic, multi-region work, helping nomads understand when to work, not just how long.'])
    + '<div class="pw"><div class="phone"><div class="screen" id="scr" tabindex="0" aria-label="Companion app screens, swipe to browse">' + ''.join(
        f'<div class="sl"><img src="img/tangram/screen-{k+1}.webp" alt="{e(t)} screen" width="393" height="852" loading="lazy"></div>'
        for k, (s_, t, b) in enumerate(apps)) + '</div></div>'
    + '<div class="ai"><ol class="steps">' + ''.join(
        f'<li><button type="button" data-i="{k}"><span>0{k+1}</span><b>{e(t)}</b><em>{e(b)}</em></button></li>'
        for k, (s_, t, b) in enumerate(apps)) + '</ol>'
    + '<div class="snav"><button type="button" id="pv" aria-label="Previous screen">←</button><span class="dots">' + ''.join('<i></i>' for _ in apps) + '</span><button type="button" id="nx" aria-label="Next screen">→</button></div></div></div>'
    + """<script>{const sc=document.getElementById('scr'),bs=[...document.querySelectorAll('.steps button')],ds=[...document.querySelectorAll('.dots i')],n=bs.length;let cur=0;
const go=i=>{i=(i+n)%n;sc.scrollTo({left:i*sc.clientWidth,behavior:'smooth'})};
const mark=()=>{cur=Math.round(sc.scrollLeft/sc.clientWidth);bs.forEach((b,k)=>b.classList.toggle('on',k===cur));ds.forEach((d,k)=>d.classList.toggle('on',k===cur))};
sc.addEventListener('scroll',()=>requestAnimationFrame(mark),{passive:true});bs.forEach((b,k)=>b.addEventListener('click',()=>go(k)));
document.getElementById('pv').addEventListener('click',()=>go(cur-1));document.getElementById('nx').addEventListener('click',()=>go(cur+1));
sc.addEventListener('keydown',ev=>{if(ev.key==='ArrowRight'){ev.preventDefault();go(cur+1)}if(ev.key==='ArrowLeft'){ev.preventDefault();go(cur-1)}});mark();}</script>"""
    + section('07', 'Final', 'The object, and the system around it.', [])
    + '<div class="xp"><figure class="xs"><img src="img/tangram/timer-render.webp" alt="Tangram opened into desktop timer mode" width="480" height="1020" loading="lazy"><figcaption>Desktop mode</figcaption></figure><div class="xd"><p class="bl">Details of the timer</p><ul>' + ''.join(
        f'<li><img src="img/tangram/feat-{k}.webp" alt="" width="160" height="160" loading="lazy"><div><b>{e(t)}</b><p>{e(d)}</p></div></li>' for k, t, d in [
        ('oled', 'OLED display', 'A high-contrast display surface for clear visibility and distraction-free interaction.'),
        ('hinge', 'Integrated hinge system', 'A compact hinge that opens smoothly while keeping the structure stable.'),
        ('body', 'Aluminum body', 'CNC-machined aluminum housing for durability, a premium feel and long-term reliability.'),
        ('ring', 'Rotating control ring', 'A precision-machined ring that sets the timer duration through touch.'),
        ('fold', 'Folding structure', 'A transformable structure that switches between compact storage and active timer mode.')]) + '</ul></div></div>'
    + figs([dict(src='tangram/carry-case.webp', cap='Carry case: protects the timer, stores the cable, clips on.'),
            dict(src='tangram/lifestyle.webp', cap='In use: bag, desk, café')], 'two'),
    links=[('Open the live prototype', 'https://stitch-swell-33613072.figma.site/')],
    # Tangram only: page ground matches the white sketch sheets instead of the paper tone
    head_extra='<style>:root{--bg:#FFFFFF;--card:#F4F4F4;--line:#E4E4E4}.cover figure{background:#d5cfca}</style>',
    cover_first=True)

# ---------------- Hyperliquid TR & HyperDoz
pages['hyperdoz'] = page(
    'hyperdoz', '#97f0cf', 'Brand & visual design · Freelance',
    'A logo for the Turkish Hyperliquid community, and an identity for HyperDoz, its news sub-brand.',
    [('Year', '2025'), ('Role', 'Brand & visual designer'), ('Type', 'Freelance project'),
     ('Scope', 'Logo · Sub-brand identity · Merch')],
    media('hyperdoz/hyperdoz-banner.webp', 'HyperDoz banner'),
    section('01', 'Hyperliquid TR', 'A community mark.', [
        'I designed the logo for Hyperliquid’s Turkish community: the Hyperliquid mark carrying the crescent and star of the Turkish flag.'])
    + figs([dict(src='hyperdoz/hypertr-mark.webp', cap='Hyperliquid TR mark'),
            dict(src='hyperdoz/hypertr-x-banner.webp', cap='X banner')], 'pair')
    + section('02', 'HyperDoz', 'A sub-brand for the news.', [
        'HyperDoz is the community’s sub-brand for Hyperliquid ecosystem news and developments. I developed its visual identity, from the mark to the banner.'])
    + figs([dict(src='hyperdoz/hyperdoz-mark.webp', cap='HyperDoz mark'),
            dict(src='hyperdoz/hyperdoz-banner.webp', cap='Publication banner')], 'pair')
    + section('03', 'Merch', 'Printed and handed out.', [
        'A T-shirt for the community: a small mark on the front and an illustrated print on the back. It was printed and given out to the community.'])
    + figs([dict(src='hyperdoz/merch-front.webp', cap='Front, chest mark'),
            dict(src='hyperdoz/merch-back.webp', cap='Back print')], 'pair'))

# ---------------- Çetük
pages['cetuk'] = page(
    'cetuk', '#233466', 'Industrial Design Studio II · with UNIFREE Duty Free',
    'A modular collectible toy inspired by Istanbul’s street cats, made to be picked up at the airport duty free.',
    [('Year', '2025'), ('Course', 'Industrial Design Studio II, 4th semester'), ('Team', 'With Emir Oğuz'),
     ('Partner', 'UNIFREE Duty Free')],
    media('cetuk/hero.webp', 'Çetük: the cats, their city modules and the palette'),
    section('01', 'Overview', 'A familiar city symbol, made collectible.', [
        'Çetük is a modular collectible toy inspired by Istanbul’s iconic street cats. Users attach different city-inspired modules to the cat figure, so playing with it is also a way of telling the city’s stories.',
        'The project turns a familiar urban symbol into a product that celebrates Istanbul’s identity, designed for travellers passing through duty free.'])
    + figs([dict(src='cetuk/cats.webp', cap='The cats, in four street-cat coats')])
    + section('02', 'Modules', 'Cats that climb the city.', [
        'Each cat clips onto a module drawn from Istanbul: the Galata Tower, a metro turnstile and more. Collect them, swap them, trade them.'])
    + figs([dict(src='cetuk/scene.webp', cap='Galata Tower and metro modules')])
    + '<div class="brand"><div class="bx"><span class="bl">Logo</span><img src="img/cetuk/logo.webp" alt="Çetük logo"></div><div class="bx"><span class="bl">Colour</span>'
    + ''.join(f'<div class="sw"><i style="background:{c}"></i><b>{c.upper()}</b></div>' for c in ['#233466', '#606F94', '#7873B4', '#B3CBE9', '#FBDD46'])
    + '</div></div>'
    + section('03', 'Story', 'The last-minute gift.', [
        'A storyboard of the moment we designed for: a traveller who forgot to buy gifts, a few minutes before boarding, finds a shelf of Çetük boxes. One for everyone, and one for himself.'])
    + figs([dict(src='cetuk/comic-1.webp', cap='Storyboard, part one'),
            dict(src='cetuk/comic-2.webp', cap='Storyboard, part two')], 'pair')
    + section('04', 'Packaging', 'A box with a window.', [
        'The box lets the cat and its module show through a cut-out window, carrying the wavy patterns and palette of the identity.'])
    + figs([dict(src='cetuk/box.webp', cap='Box render'),
            dict(src='cetuk/packaging.webp', cap='Front and back')], 'pair'),
    head_extra='<style>:root{--bg:#FFFFFF;--card:#FFFFFF;--line:#E2E5EE;--ink:#233466;--mute:#606F94;color-scheme:light}</style>')

# ---------------- Commencis
pages['commencis'] = page(
    'commencis', '#2f56d6', 'Internship · Marketing & Communication Design',
    'The visual identity and communication system for Commencis Tech Academy’s .NET Boot Camp, across digital and physical touchpoints.',
    [('Year', '2026'), ('Role', 'Marketing & Communication Design Intern'), ('Duration', '20 Jul – 28 Aug 2026'),
     ('Scope', 'Identity · Social · Web · Print')],
    media('commencis/mock-phones.webp', 'Launch stories'),
    section('01', 'Brief', 'A boot camp for new backend developers.', [
        '.NET Boot Camp is a 9-week online Tech Academy programme on C#, .NET and backend development for university students and recent graduates, running from 20 October to 17 December 2026.',
        'During my internship at Commencis I developed its visual identity and communication system: from research and concept to the brand, the digital touchpoints and the event materials.'])
    + figs([dict(src='commencis/scope.webp', cap='Role and project scope')])
    + section('02', 'Research', 'From a wide search to a clear board.', [
        'I began with a broad exploration of .NET, developer culture and tech-focused visual references. After mentor feedback, I reorganised the research into clearer categories: typography, developer visuals, gradients, textures and iconography.'])
    + figs([dict(src='commencis/research-board.webp', cap='Structured research board')])
    + section('03', 'Identity', 'A path that turns into code.', [
        'The mark is built from a rounded line that runs like a track and closes into a code bracket. Soft gradients in Commencis’ blues, lilacs and mint carry it across every surface, in a dark and a light version.'])
    + figs([dict(src='commencis/logo.webp', cap='.NET Boot Camp logo')])
    + figs([dict(src='commencis/mail-dark.webp', cap='Mail header, dark'),
            dict(src='commencis/mail-light.webp', cap='Mail header, light')], 'pair')
    + section('04', 'Social', 'One message, every format.', [
        'The launch campaign in every size the channels needed: Instagram, LinkedIn, X and stories, plus a photo-led version for the Tech Academy account and announcement visuals for participants to share.'])
    + figs([dict(src='commencis/sm-ig.webp', cap='Instagram post'),
            dict(src='commencis/sm-square.webp', cap='LinkedIn, square'),
            dict(src='commencis/sm-academy.webp', cap='Tech Academy post')], 'pair')
    + figs([dict(src='commencis/sm-x.webp', cap='X'),
            dict(src='commencis/sm-ln.webp', cap='LinkedIn')], 'pair')
    + figs([dict(src='commencis/linkedin-dark.webp', cap='“Excited to join”, dark'),
            dict(src='commencis/linkedin-gif.mp4', cap='LinkedIn GIF')], 'pair')
    + section('05', 'Web & Teams', 'On every screen.', [
        'Banners for the Youthall programme page and Teams backgrounds for the online sessions, so the boot camp looked the same wherever participants met it.'])
    + figs([dict(src='commencis/youthall-wide.webp', cap='Youthall banner')])
    + figs([dict(src='commencis/mock-laptop-teams.webp', cap='Teams background, dark'),
            dict(src='commencis/mock-laptop-teams-light.webp', cap='Teams background, light')], 'pair')
    + section('06', 'Print & merch', 'Something to keep.', [
        'A participation certificate for everyone who completed the programme, and a boot camp T-shirt with the mark on the chest and the Commencis wordmark on the back.'])
    + figs([dict(src='commencis/certificate.webp', cap='Participation certificate')])
    + figs([dict(src='commencis/tshirt.webp', cap='T-shirt, front and back')]),
    head_extra='<style>:root{--bg:#FFFFFF;--card:#F5F5FA;--line:#E4E4EE;color-scheme:light}</style>')

for pid, s in pages.items():
    s = s.replace('<section class="cs" id="s"><div class="lab"><span></span></div>', '<section class="cs cont"><div class="lab"></div>')
    open(os.path.join(OUT, pid + '.html'), 'w').write(s)
    print(pid, len(s))
