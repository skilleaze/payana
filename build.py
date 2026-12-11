#!/usr/bin/env python3
"""Builds the Payana multi-page site. Run from the site folder."""
import os

def bi(en, kn, tag='span', cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c}><span class="en">{en}</span><span class="kn">{kn}</span></{tag}>'

def bis(en, kn):
    return f'<span class="en">{en}</span><span class="kn">{kn}</span>'

NAV = [
    ('index.html', 'Home', 'ಮುಖಪುಟ'),
    ('about.html', 'About', 'ನಮ್ಮ ಬಗ್ಗೆ'),
    ('packages.html', 'Packages', 'ಪ್ಯಾಕೇಜ್‌ಗಳು'),
    ('destinations.html', 'Destinations', 'ತಾಣಗಳು'),
    ('group-journeys.html', 'Group journeys', 'ಗುಂಪು ಪಯಣ'),
    ('partners.html', 'Partners', 'ಪಾಲುದಾರರು'),
]

def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en" data-lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title} · Payana</title>
<meta name="description" content="{desc}" />
<meta property="og:title" content="{title} · Payana" />
<meta property="og:description" content="{desc}" />
<meta name="theme-color" content="#0E4D52" />
<link rel="icon" href="logo.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,500;0,700;1,500;1,700&family=Quicksand:wght@400;500;600;700&family=Noto+Sans+Kannada:wght@400;600;700&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="assets/styles.css" />
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
'''

def header(active):
    links = ''.join(
        f'<a href="{href}" data-page="{href}">{bi(en, kn)}</a>' for href, en, kn in NAV)
    intro = '<div class="intro" aria-hidden="true"><div class="sunc"></div><img src="logo.png" alt="" /></div>' if active == 'index.html' else ''
    return f'''
{intro}
<header class="topbar">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Payana home"><img src="logo.png" alt="Payana" /></a>
    <nav class="nav" aria-label="Main">{links}</nav>
    <div class="head-actions">
      <button class="toggle" data-toggle-lang aria-label="Switch language"><span class="en">ಕನ್ನಡ</span><span class="kn">English</span></button>
      <a class="cta-small" href="contact.html"><span class="en">Plan a trip</span><span class="kn">ಪ್ರವಾಸ ಯೋಜಿಸಿ</span></a>
      <button class="burger" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="menu">
  {''.join(f'<a href="{href}">{en}</a>' for href, en, kn in NAV)}
  <a href="contact.html">Plan a trip</a>
</div>
'''

def footer():
    return f'''
<footer>
  <div class="wrap">
    <div class="cols">
      <div>
        <div class="big">Payana</div>
        <p style="margin-top:14px;color:var(--mist)">{bis('Journeys from Karnataka, across India and around the world.', 'ಕರ್ನಾಟಕದಿಂದ ಹೊರಟು, ಭಾರತ ಮತ್ತು ಜಗತ್ತಿನಾದ್ಯಂತ ಪಯಣ.')}</p>
      </div>
      <div>
        <h4>Explore</h4>
        <a href="packages.html">Packages</a>
        <a href="destinations.html">Destinations</a>
        <a href="group-journeys.html">Group journeys</a>
      </div>
      <div>
        <h4>Payana</h4>
        <a href="about.html">About us</a>
        <a href="partners.html">Partners</a>
        <a href="contact.html">Contact</a>
      </div>
      <div>
        <h4>Visit</h4>
        <a href="mailto:hello@payana.travel">hello@payana.travel</a>
        <span style="display:block;color:var(--mist);padding:5px 0;font-size:15px">Mangalore, Karnataka</span>
      </div>
    </div>
    <div class="bottom">
      <span>© Payana · <span class="en">Beyond the bend.</span><span class="kn">ತಿರುವಿನ ಆಚೆ.</span></span>
      <span>Photos: Unsplash</span>
    </div>
  </div>
</footer>
<script src="assets/site.js"></script>
</body>
</html>
'''

def page(name, title, desc, active, body):
    html = head(title, desc) + header(active) + body + footer()
    with open(name, 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', name, len(html))

def hero_page(kicker_en, kicker_kn, h1_en, h1_kn, lead_en, lead_kn, video, poster, crumb):
    return f'''
<section class="phero" style="min-height:min(64vh,600px);padding:0">
  <video class="bgv" src="{video}" muted loop playsinline autoplay poster="{poster}"></video>
  <div class="panel rv">
    <div class="crumbs"><a href="index.html">Home</a> / {crumb}</div>
    <span class="eyebrow">{bi(kicker_en, kicker_kn)}</span>
    <h1>{bi(h1_en, h1_kn)}</h1>
    <p class="lead">{bi(lead_en, lead_kn)}</p>
  </div>
</section>
'''

def sec(inner, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<section{c} {extra}><div class="wrap">{inner}</div></section>'

# ---------------------------------------------------------------- HOME
HOME = f'''
<section class="hero" style="padding:0">
  <div class="media"><video src="vid/hero.mp4" muted loop playsinline autoplay poster="img/cover.jpg"></video></div>
  <div class="copy">
    <span class="eyebrow">{bi('Travel from Karnataka · India &amp; the world', 'ಕರ್ನಾಟಕದಿಂದ ಪಯಣ · ಭಾರತ ಮತ್ತು ಜಗತ್ತು')}</span>
    <h1>{bi('Beyond the bend.', 'ತಿರುವಿನ ಆಚೆ.')}</h1>
    <div class="kn-big">ಪಯಣ</div>
    <p class="lead" style="margin-top:26px">{bi('Every road bends, and every bend shows you something you did not plan for. We design journeys for couples, solo travellers, families and groups, across India and around the world.', 'ಪ್ರತಿ ದಾರಿಯೂ ಬಾಗುತ್ತದೆ. ಪ್ರತಿ ತಿರುವೂ ನೀವು ಯೋಜಿಸದ ನೋಟವನ್ನು ತೋರಿಸುತ್ತದೆ. ಜೋಡಿ, ಏಕಾಂಗಿ ಪ್ರಯಾಣಿಕರು, ಕುಟುಂಬ ಮತ್ತು ಗುಂಪುಗಳಿಗಾಗಿ, ಭಾರತ ಮತ್ತು ಜಗತ್ತಿನಾದ್ಯಂತ ಪಯಣಗಳನ್ನು ರೂಪಿಸುತ್ತೇವೆ.')}</p>
    <div class="actions">
      <a class="btn" href="contact.html">{bi('Plan my journey', 'ನನ್ನ ಪಯಣ ಯೋಜಿಸಿ')}</a>
      <a class="btn ghost" href="packages.html">{bi('See packages', 'ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ನೋಡಿ')}</a>
    </div>
    <div class="meta"><span>Mangalore</span><span>India &amp; beyond</span><span>Group journeys</span></div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div>
  <span>Beyond the bend.</span><span class="kn">ತಿರುವಿನ ಆಚೆ.</span><span>Couples · Solo · Families · Groups</span><span class="kn">ಜೋಡಿ · ಏಕಾಂಗಿ · ಕುಟುಂಬ · ಗುಂಪು</span><span>Karnataka → the world</span><span class="kn">ಕರ್ನಾಟಕ → ಜಗತ್ತು</span>
  <span>Beyond the bend.</span><span class="kn">ತಿರುವಿನ ಆಚೆ.</span><span>Couples · Solo · Families · Groups</span><span class="kn">ಜೋಡಿ · ಏಕಾಂಗಿ · ಕುಟುಂಬ · ಗುಂಪು</span><span>Karnataka → the world</span><span class="kn">ಕರ್ನಾಟಕ → ಜಗತ್ತು</span>
</div></div>

<section class="poem bg-forest">
  <div class="wrap">
    <p class="words" data-words>
      <span class="en">We do not sell tickets. We offer the first step, and the stranger who walks the next one beside you.</span>
      <span class="kn kn-words">ನಾವು ಟಿಕೆಟ್ ಮಾರುವುದಿಲ್ಲ. ನಾವು ಮೊದಲ ಹೆಜ್ಜೆ ನೀಡುತ್ತೇವೆ, ಮತ್ತು ನಿಮ್ಮ ಜೊತೆ ಮುಂದಿನ ಹೆಜ್ಜೆ ನಡೆಯುವ ಅಪರಿಚಿತರನ್ನು ನೀಡುತ್ತೇವೆ.</span>
    </p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="center rv" style="margin-bottom:64px">
      <span class="eyebrow">{bi('Who travels with us', 'ನಮ್ಮೊಂದಿಗೆ ಯಾರು ಪ್ರಯಾಣಿಸುತ್ತಾರೆ')}</span>
      <h2>{bi('Four ways to travel', 'ಪ್ರಯಾಣದ ನಾಲ್ಕು ರೀತಿಗಳು')}</h2>
    </div>
    <div class="grid g4">
      <a class="pcard rv d1" href="packages.html?cat=couples" style="min-height:460px;text-decoration:none">
        <div class="ph" style="background-image:url('img/gokarna.jpg')"></div>
        <div class="info"><h3>{bi('Couples', 'ಜೋಡಿ')}</h3><p>{bi('Slow mornings, quiet hills, sunsets worth the drive.', 'ನಿಧಾನ ಬೆಳಗುಗಳು, ಶಾಂತ ಬೆಟ್ಟಗಳು, ದೂರ ಹೋಗುವಷ್ಟು ಯೋಗ್ಯ ಸೂರ್ಯಾಸ್ತ.')}</p></div>
      </a>
      <a class="pcard rv d2" href="packages.html?cat=solo" style="min-height:460px;text-decoration:none">
        <div class="ph" style="background-image:url('img/ghats.jpg')"></div>
        <div class="info"><h3>{bi('Solo', 'ಏಕಾಂಗಿ')}</h3><p>{bi('Your pace, your route, with support when you want it.', 'ನಿಮ್ಮ ವೇಗ, ನಿಮ್ಮ ದಾರಿ, ಬೇಕೆನಿಸಿದಾಗ ಬೆಂಬಲ.')}</p></div>
      </a>
      <a class="pcard rv d3" href="packages.html?cat=families" style="min-height:460px;text-decoration:none">
        <div class="ph" style="background-image:url('img/mysore.jpg')"></div>
        <div class="info"><h3>{bi('Families', 'ಕುಟುಂಬ')}</h3><p>{bi('Palaces, safaris and sea breeze for every age.', 'ಅರಮನೆ, ಸಫಾರಿ ಮತ್ತು ಕಡಲ ತಂಗಾಳಿ, ಎಲ್ಲ ವಯಸ್ಸಿಗೂ.')}</p></div>
      </a>
      <a class="pcard rv d4" href="group-journeys.html" style="min-height:460px;text-decoration:none">
        <div class="ph" style="background-image:url('img/tala.jpg')"></div>
        <div class="info"><h3>{bi('Groups', 'ಗುಂಪು')}</h3><p>{bi('We plan the route and bring strangers together into company.', 'ದಾರಿ ಯೋಜಿಸಿ, ಅಪರಿಚಿತರನ್ನು ಸಂಗಾತಿಗಳನ್ನಾಗಿಸುತ್ತೇವೆ.')}</p></div>
      </a>
    </div>
  </div>
</section>

<section class="pin" id="pin">
  <div class="stick">
    <div class="track" id="track">
      <div class="panel-v"><video src="vid/falls.mp4" muted loop playsinline autoplay poster="img/jog.jpg"></video>
        <div class="cap"><h3>{bi('Waterfalls at dawn', 'ಮುಂಜಾನೆಯ ಜಲಪಾತ')}</h3><p>{bi('Jog Falls, where the Sharavathi drops in four great steps.', 'ಜೋಗ ಜಲಪಾತ, ಶರಾವತಿ ನಾಲ್ಕು ಹಂತಗಳಲ್ಲಿ ಇಳಿಯುವ ತಾಣ.')}</p></div></div>
      <div class="panel-v"><video src="vid/tiger.mp4" muted loop playsinline autoplay poster="img/bandipur.jpg"></video>
        <div class="cap"><h3>{bi('A tiger at rest', 'ವಿಶ್ರಮಿಸುವ ಹುಲಿ')}</h3><p>{bi('Bandipur forest, where patience is the best guide.', 'ಬಂಡೀಪುರ ಕಾಡು, ತಾಳ್ಮೆಯೇ ಅತ್ಯುತ್ತಮ ಮಾರ್ಗದರ್ಶಿ.')}</p></div></div>
      <div class="panel-v"><video src="vid/sunset.mp4" muted loop playsinline autoplay poster="img/agumbe.jpg"></video>
        <div class="cap"><h3>{bi('The sun goes down slowly', 'ಸೂರ್ಯ ನಿಧಾನವಾಗಿ ಮುಳುಗುತ್ತಾನೆ')}</h3><p>{bi('Agumbe, the sunset people travel for.', 'ಆಗುಂಬೆ, ಜನ ಪ್ರಯಾಣಿಸುವ ಸೂರ್ಯಾಸ್ತ.')}</p></div></div>
      <div class="panel-v"><video src="vid/ruins.mp4" muted loop playsinline autoplay poster="img/hampi.jpg"></video>
        <div class="cap"><h3>{bi('Stone that remembers', 'ನೆನಪಿಡುವ ಕಲ್ಲು')}</h3><p>{bi('Hampi, a city of boulders and a thousand years.', 'ಹಂಪಿ, ಬಂಡೆಗಳ ನಗರ ಮತ್ತು ಸಾವಿರ ವರ್ಷಗಳ ಇತಿಹಾಸ.')}</p></div></div>
    </div>
    <div class="count" id="count">01 / 04</div>
    <div class="prog" id="prog"></div>
  </div>
</section>

<section class="split">
  <div class="media"><video src="vid/coast.mp4" muted loop playsinline autoplay poster="img/mangalore.jpg"></video></div>
  <div class="txt rv">
    <span class="eyebrow">{bi('Group journeys', 'ಗುಂಪು ಪಯಣ')}</span>
    <h2>{bi('Strangers who become company.', 'ಅಪರಿಚಿತರು ಸಂಗಾತಿಗಳಾಗುವಾಗ.')}</h2>
    <p>{bi('Travelling alone but do not want to be alone? We plan the route, gather a small group, and walk it together. Many of our travellers come back with friends they met on the road.', 'ಒಬ್ಬರೇ ಪ್ರಯಾಣಿಸಲು ಬಯಸುತ್ತೀರಾ ಆದರೆ ಏಕಾಂಗಿಯಾಗಿರಲು ಇಷ್ಟವಿಲ್ಲವೇ? ನಾವು ದಾರಿ ಯೋಜಿಸಿ, ಸಣ್ಣ ಗುಂಪನ್ನು ಕೂಡಿಸಿ, ಒಟ್ಟಿಗೆ ನಡೆಯುತ್ತೇವೆ.')}</p>
    <div class="actions"><a class="btn" href="group-journeys.html">{bi('How group journeys work', 'ಗುಂಪು ಪಯಣ ಹೇಗೆ ನಡೆಯುತ್ತದೆ')}</a></div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="center rv" style="margin-bottom:64px">
      <span class="eyebrow">{bi('Where we take you', 'ನಾವು ಕರೆದೊಯ್ಯುವ ತಾಣಗಳು')}</span>
      <h2>{bi('Karnataka first. Then India. Then the world.', 'ಮೊದಲು ಕರ್ನಾಟಕ. ನಂತರ ಭಾರತ. ಆಮೇಲೆ ಜಗತ್ತು.')}</h2>
    </div>
    <div class="places">
      <div class="tile wide rv"><div class="ph" style="background-image:url('img/jog.jpg')"></div><div class="lab">{bi('Jog Falls', 'ಜೋಗ')}</div></div>
      <div class="tile tall rv d1"><div class="ph" style="background-image:url('img/agumbe.jpg')"></div><div class="lab">{bi('Agumbe', 'ಆಗುಂಬೆ')}</div></div>
      <div class="tile rv d2"><div class="ph" style="background-image:url('img/hampi.jpg')"></div><div class="lab">{bi('Hampi', 'ಹಂಪಿ')}</div></div>
      <div class="tile rv"><div class="ph" style="background-image:url('img/bandipur.jpg')"></div><div class="lab">{bi('Bandipur', 'ಬಂಡೀಪುರ')}</div></div>
      <div class="tile rv d1"><div class="ph" style="background-image:url('img/mysore.jpg')"></div><div class="lab">{bi('Mysuru', 'ಮೈಸೂರು')}</div></div>
      <div class="tile wide rv d2"><div class="ph" style="background-image:url('img/mangalore.jpg')"></div><div class="lab">{bi('Mangalore shore', 'ಮಂಗಳೂರು ತೀರ')}</div></div>
    </div>
    <div class="center" style="margin-top:48px"><a class="link" href="destinations.html">{bi('Explore all destinations', 'ಎಲ್ಲ ತಾಣಗಳನ್ನು ನೋಡಿ')}</a></div>
  </div>
</section>

<section class="bg-forest">
  <div class="wrap">
    <div class="center rv" style="margin-bottom:64px">
      <span class="eyebrow" style="color:var(--sun)">{bi('How it works', 'ಇದು ಹೇಗೆ ನಡೆಯುತ್ತದೆ')}</span>
      <h2>{bi('From a first message to the road.', 'ಮೊದಲ ಸಂದೇಶದಿಂದ ದಾರಿಯವರೆಗೆ.')}</h2>
    </div>
    <div class="grid g4 steps">
      <div class="step rv"><div class="n">1</div><h3>{bi('Tell us', 'ನಮಗೆ ಹೇಳಿ')}</h3><p>{bi('Where you want to go, who is travelling, and how many days you have.', 'ಎಲ್ಲಿಗೆ ಹೋಗಬೇಕು, ಯಾರು ಪ್ರಯಾಣಿಸುತ್ತಾರೆ, ಎಷ್ಟು ದಿನ ಇದೆ ಎಂದು ತಿಳಿಸಿ.')}</p></div>
      <div class="step rv d1"><div class="n">2</div><h3>{bi('We design', 'ನಾವು ರೂಪಿಸುತ್ತೇವೆ')}</h3><p>{bi('A route with stays, guides and experiences that suit your pace and budget.', 'ನಿಮ್ಮ ವೇಗ ಮತ್ತು ಬಜೆಟ್‌ಗೆ ತಕ್ಕ ವಾಸ್ತವ್ಯ, ಮಾರ್ಗದರ್ಶಕರು ಮತ್ತು ಅನುಭವಗಳ ದಾರಿ.')}</p></div>
      <div class="step rv d2"><div class="n">3</div><h3>{bi('You confirm', 'ನೀವು ದೃಢಪಡಿಸಿ')}</h3><p>{bi('We walk you through the plan and the costs before anything is booked.', 'ಏನನ್ನೂ ಬುಕ್ ಮಾಡುವ ಮೊದಲು ಯೋಜನೆ ಮತ್ತು ವೆಚ್ಚವನ್ನು ವಿವರಿಸುತ್ತೇವೆ.')}</p></div>
      <div class="step rv d3"><div class="n">4</div><h3>{bi('We travel with you', 'ನಿಮ್ಮ ಜೊತೆ ಪ್ರಯಾಣ')}</h3><p>{bi('Clear support on the road, so you can simply enjoy it.', 'ದಾರಿಯಲ್ಲಿ ಸ್ಪಷ್ಟ ಬೆಂಬಲ, ನೀವು ಆನಂದಿಸಲು.')}</p></div>
    </div>
  </div>
</section>

<section class="close">
  <video src="vid/sunset.mp4" muted loop playsinline autoplay poster="img/agumbe.jpg"></video>
  <div class="box rv">
    <span class="eyebrow">{bi('Begin', 'ಪ್ರಾರಂಭಿಸಿ')}</span>
    <h2>{bi('Tell us where your road begins.', 'ನಿಮ್ಮ ದಾರಿ ಎಲ್ಲಿ ಆರಂಭವಾಗುತ್ತದೆ ಹೇಳಿ.')}</h2>
    <p>{bi('A weekend close to home or a whole world. The first step is a conversation.', 'ಮನೆಯ ಹತ್ತಿರದ ವಾರಾಂತ್ಯವಾಗಲಿ ಅಥವಾ ಇಡೀ ಜಗತ್ತಾಗಲಿ, ಮೊದಲ ಹೆಜ್ಜೆ ಒಂದು ಮಾತುಕತೆ.')}</p>
    <div class="actions" style="justify-content:center"><a class="btn" href="contact.html">{bi('Start a journey', 'ಪಯಣ ಪ್ರಾರಂಭಿಸಿ')}</a></div>
  </div>
</section>
'''

# ---------------------------------------------------------------- ABOUT
ABOUT = hero_page(
    'About Payana', 'ನಮ್ಮ ಬಗ್ಗೆ',
    'Journeys shaped by people who know the land.', 'ನಾಡನ್ನು ಬಲ್ಲವರು ರೂಪಿಸುವ ಪಯಣ',
    'Payana is a travel company from Mangalore, Karnataka. Our word means journey in Kannada, and our first travellers are people from this land.',
    'ಪಯಣ ಮಂಗಳೂರು, ಕರ್ನಾಟಕದ ಪ್ರವಾಸ ಸಂಸ್ಥೆ. ನಮ್ಮ ಹೆಸರಿನ ಅರ್ಥ ಕನ್ನಡದಲ್ಲಿ ಪ್ರಯಾಣ. ನಮ್ಮ ಮೊದಲ ಪ್ರಯಾಣಿಕರು ಈ ನಾಡಿನ ಜನರೇ.',
    'hero.mp4' and 'vid/hero.mp4', 'img/tala.jpg', 'About')

ABOUT += sec(f'''
<div class="grid g2" style="align-items:center">
  <div class="rv">
    <span class="eyebrow">{bi('Our name', 'ನಮ್ಮ ಹೆಸರು')}</span>
    <h2>{bi('Pronounced pa-ya-na.', 'ಉಚ್ಚಾರಣೆ: ಪ-ಯ-ನ.')}</h2>
    <p>{bi('Payana (ಪಯಣ) is a Kannada word for journey. The Ya in our logo is the Kannada letter ಯ, so people from anywhere can read the name, and people from Karnataka feel at home.', 'ಪಯಣ ಎಂಬುದು ಕನ್ನಡದ ಪದ. ನಮ್ಮ ಲೋಗೋದಲ್ಲಿರುವ Ya ಎಂಬುದು ಕನ್ನಡದ ಅಕ್ಷರ ಯ. ಯಾರಾದರೂ ಹೆಸರನ್ನು ಓದಬಹುದು, ಕರ್ನಾಟಕದವರಿಗೆ ಅದು ತನ್ನದೇ ಅನಿಸುತ್ತದೆ.')}</p>
  </div>
  <div class="card rv d1" style="padding:50px">
    <div style="font-family:'Noto Sans Kannada',sans-serif;font-size:clamp(56px,8vw,96px);color:var(--sea);font-weight:700;line-height:1;overflow-wrap:anywhere">ಪಯಣ</div>
    <p style="margin-top:18px">{bi('Journey · travel · the road you walk.', 'ಪ್ರಯಾಣ · ಪಯಣ · ನೀವು ನಡೆಯುವ ದಾರಿ.')}</p>
  </div>
</div>''')

ABOUT += sec(f'''
<div class="grid g2" style="gap:60px">
  <div class="rv">
    <span class="eyebrow">{bi('Our mission', 'ನಮ್ಮ ಧ್ಯೇಯ')}</span>
    <h2>{bi('We take people across India and the world, starting from home.', 'ನಾವು ಮನೆಯಿಂದ ಆರಂಭಿಸಿ ಭಾರತ ಮತ್ತು ಜಗತ್ತಿನಾದ್ಯಂತ ಕರೆದೊಯ್ಯುತ್ತೇವೆ.')}</h2>
  </div>
  <div class="rv d1">
    <span class="eyebrow">{bi('Our vision', 'ನಮ್ಮ ದೃಷ್ಟಿ')}</span>
    <p class="lead">{bi('Karnataka’s travellers, out across India and around the world, together on the road.', 'ಕರ್ನಾಟಕದ ಪ್ರಯಾಣಿಕರು, ಭಾರತ ಮತ್ತು ಜಗತ್ತಿನಾದ್ಯಂತ, ಒಟ್ಟಾಗಿ ದಾರಿಯಲ್ಲಿ.')}</p>
    <p style="margin-top:20px">{bi('We partner with tourism places everywhere we go, plan and book journeys across India and abroad, and organise group trips where strangers become travel companions.', 'ನಾವು ಹೋದೆಡೆಯೆಲ್ಲ ಪ್ರವಾಸೀ ತಾಣಗಳೊಂದಿಗೆ ಪಾಲುದಾರಿಕೆ ಮಾಡುತ್ತೇವೆ, ಭಾರತ ಮತ್ತು ವಿದೇಶಗಳ ಪಯಣಗಳನ್ನು ಯೋಜಿಸಿ ಬುಕ್ ಮಾಡುತ್ತೇವೆ, ಅಪರಿಚಿತರು ಸಹಪ್ರಯಾಣಿಕರಾಗುವ ಗುಂಪು ಪ್ರವಾಸಗಳನ್ನು ಆಯೋಜಿಸುತ್ತೇವೆ.')}</p>
  </div>
</div>''')

ABOUT += sec(f'''
<div class="center rv" style="margin-bottom:60px">
  <span class="eyebrow">{bi('What we stand for', 'ನಾವು ಯಾವುದಕ್ಕಾಗಿ ನಿಲ್ಲುತ್ತೇವೆ')}</span>
  <h2>{bi('Three values', 'ಮೂರು ಮೌಲ್ಯಗಳು')}</h2>
</div>
<div class="grid g3 vals">
  <div class="v rv"><h3>{bi('Nature first', 'ಪ್ರಕೃತಿ ಮೊದಲು')}</h3><p>{bi('We choose places that feel real: hills, forests, rivers and the sea, and we leave them as we found them.', 'ನಿಜವೆನಿಸುವ ತಾಣಗಳನ್ನು ಆರಿಸುತ್ತೇವೆ: ಬೆಟ್ಟ, ಕಾಡು, ನದಿ ಮತ್ತು ಸಮುದ್ರ. ಕಂಡುಕೊಂಡ ಹಾಗೆಯೇ ಉಳಿಸುತ್ತೇವೆ.')}</p></div>
  <div class="v rv d1"><h3>{bi('Travel together', 'ಒಟ್ಟಿಗೆ ಪಯಣ')}</h3><p>{bi('Journeys are better shared. We make it easy for solo travellers and strangers to join a group and feel welcome.', 'ಪಯಣ ಹಂಚಿಕೊಂಡಾಗ ಸುಂದರ. ಏಕಾಂಗಿ ಪ್ರಯಾಣಿಕರು ಮತ್ತು ಅಪರಿಚಿತರು ಗುಂಪಿಗೆ ಸೇರಿ ಸ್ವಾಗತ ಅನುಭವಿಸುವಂತೆ ಮಾಡುತ್ತೇವೆ.')}</p></div>
  <div class="v rv d2"><h3>{bi('Honest journeys', 'ಪ್ರಾಮಾಣಿಕ ಪಯಣ')}</h3><p>{bi('Clear prices, real photographs, and no surprises. What we show is what you will see.', 'ಸ್ಪಷ್ಟ ದರ, ನಿಜ ಛಾಯಾಚಿತ್ರಗಳು, ಅನಿರೀಕ್ಷಿತ ಆಶ್ಚರ್ಯಗಳಿಲ್ಲ. ನಾವು ತೋರಿಸುವುದೇ ನೀವು ಕಾಣುವುದು.')}</p></div>
</div>''', 'bg-sky')

ABOUT += sec(f'''
<div class="center rv" style="margin-bottom:60px">
  <span class="eyebrow">{bi('What we do', 'ನಾವು ಏನು ಮಾಡುತ್ತೇವೆ')}</span>
  <h2>{bi('Three ways we serve you', 'ನಿಮಗೆ ಸೇವೆ ನೀಡುವ ಮೂರು ರೀತಿ')}</h2>
</div>
<div class="grid g3">
  <div class="card rv"><div class="num">i</div><h3>{bi('Tourism partnerships', 'ಪ್ರವಾಸಿ ಪಾಲುದಾರಿಕೆ')}</h3><p>{bi('We work with resorts, homestays, guides, heritage sites and tour operators in India and around the world.', 'ಭಾರತ ಮತ್ತು ಜಗತ್ತಿನ ರೆಸಾರ್ಟ್, ಹೋಮ್‌ಸ್ಟೇ, ಮಾರ್ಗದರ್ಶಕರು, ಪರಂಪರೆಯ ತಾಣಗಳು ಮತ್ತು ಪ್ರವಾಸ ಸಂಸ್ಥೆಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತೇವೆ.')}</p><a class="tag" href="partners.html" style="color:var(--laterite)">{bi('See partners', 'ಪಾಲುದಾರರನ್ನು ನೋಡಿ')}</a></div>
  <div class="card rv d1"><div class="num">ii</div><h3>{bi('Packages for everyone', 'ಎಲ್ಲರಿಗೂ ಪ್ಯಾಕೇಜ್')}</h3><p>{bi('Ready-made and custom packages for couples, individuals, solo travellers, families and groups, from a weekend escape to a world trip.', 'ಜೋಡಿ, ವ್ಯಕ್ತಿಗಳು, ಏಕಾಂಗಿ ಪ್ರಯಾಣಿಕರು, ಕುಟುಂಬ ಮತ್ತು ಗುಂಪುಗಳಿಗೆ ಸಿದ್ಧ ಮತ್ತು ವಿಶೇಷ ಪ್ಯಾಕೇಜ್‌ಗಳು.')}</p><a class="tag" href="packages.html" style="color:var(--laterite)">{bi('See packages', 'ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ನೋಡಿ')}</a></div>
  <div class="card rv d2"><div class="num">iii</div><h3>{bi('Group journeys', 'ಗುಂಪು ಪಯಣ')}</h3><p>{bi('We plan the route and bring strangers together into one group. Solo travellers join a shared trip and return with new friends.', 'ದಾರಿ ಯೋಜಿಸಿ ಅಪರಿಚಿತರನ್ನು ಒಂದು ಗುಂಪಿಗೆ ಕೂಡಿಸುತ್ತೇವೆ. ಏಕಾಂಗಿ ಪ್ರಯಾಣಿಕರು ಹಂಚಿಕೊಂಡ ಪ್ರವಾಸಕ್ಕೆ ಸೇರಿ ಹೊಸ ಗೆಳೆಯರೊಂದಿಗೆ ಮರಳುತ್ತಾರೆ.')}</p><a class="tag" href="group-journeys.html" style="color:var(--laterite)">{bi('How it works', 'ಇದು ಹೇಗೆ ನಡೆಯುತ್ತದೆ')}</a></div>
</div>''')

ABOUT += sec(f'''
<div class="center rv">
  <h2 style="margin-bottom:22px">{bi('Ready when you are.', 'ನೀವು ಸಿದ್ಧರಾದಾಗ.')}</h2>
  <div class="actions" style="justify-content:center"><a class="btn" href="contact.html">{bi('Talk to us', 'ನಮ್ಮೊಂದಿಗೆ ಮಾತನಾಡಿ')}</a><a class="btn ghost" href="packages.html">{bi('Browse packages', 'ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ನೋಡಿ')}</a></div>
</div>''')

# ---------------------------------------------------------------- PACKAGES
def pkg(cat, cat_label, img, title_en, title_kn, days, items, price_note, slug, bg=None):
    style = f"background-image:url('{img}')" if img else f"background:linear-gradient(135deg,var(--sea),var(--forest))"
    lis = ''.join(f'<li>{bi(a, b)}</li>' for a, b in items)
    return f'''
<article class="pkg rv" data-cat="{cat}">
  <div class="pic" style="{style}"><span class="type">{cat_label}</span></div>
  <div class="body">
    <h3>{bi(title_en, title_kn)}</h3>
    <div class="days">{days}</div>
    <ul>{lis}</ul>
    <div class="foot">
      <span>{price_note}</span>
      <a class="btn" href="contact.html?package={slug}">{bi('Enquire', 'ವಿಚಾರಿಸಿ')}</a>
    </div>
  </div>
</article>'''

PACKAGES_CARDS = ''.join([
    pkg('couples', 'Couples', 'img/gokarna.jpg', 'Gokarna sunsets for two', 'ಗೋಕರ್ಣ ಸೂರ್ಯಾಸ್ತ ಜೋಡಿಗೆ',
        'Sample · 3 days / 2 nights',
        [('Beach stay near Gokarna', 'ಗೋಕರ್ಣ ಸಮೀಪ ಕಡಲ ತೀರದ ವಾಸ್ತವ್ಯ'), ('Sunset walk and a quiet dinner', 'ಸೂರ್ಯಾಸ್ತದ ನಡಿಗೆ ಮತ್ತು ಶಾಂತ ಭೋಜನ'), ('Option to add a boat ride', 'ದೋಣಿ ವಿಹಾರ ಸೇರಿಸುವ ಆಯ್ಕೆ')],
        'Price on enquiry', 'gokarna-sunsets'),
    pkg('couples solo', 'Couples', 'img/coorg.jpg', 'Coorg hills and coffee', 'ಕೊಡಗಿನ ಬೆಟ್ಟ ಮತ್ತು ಕಾಫಿ',
        'Sample · 3 days / 2 nights',
        [('Estate stay among coffee hills', 'ಕಾಫಿ ಬೆಟ್ಟಗಳ ನಡುವೆ ತೋಟದ ವಾಸ್ತವ್ಯ'), ('Guided walk through the forest', 'ಕಾಡಿನ ಮೂಲಕ ಮಾರ್ಗದರ್ಶಿತ ನಡಿಗೆ'), ('Slow mornings, no rush', 'ನಿಧಾನ ಬೆಳಗುಗಳು, ಅವಸರವಿಲ್ಲ')],
        'Price on enquiry', 'coorg-hills'),
    pkg('solo', 'Solo', 'img/ghats.jpg', 'Western Ghats, your own pace', 'ಪಶ್ಚಿಮ ಘಟ್ಟ, ನಿಮ್ಮ ವೇಗ',
        'Sample · 4 days / 3 nights',
        [('Flexible route through the Ghats', 'ಘಟ್ಟಗಳ ಮೂಲಕ ಹೊಂದಿಕೊಳ್ಳುವ ದಾರಿ'), ('Stays chosen for solo travellers', 'ಏಕಾಂಗಿ ಪ್ರಯಾಣಿಕರಿಗಾಗಿ ಆಯ್ದ ವಾಸ್ತವ್ಯ'), ('Join a group day if you like', 'ಬೇಕಾದರೆ ಗುಂಪು ದಿನಕ್ಕೆ ಸೇರಿ')],
        'Price on enquiry', 'western-ghats-solo'),
    pkg('solo', 'Solo', 'img/hampi.jpg', 'Hampi at dusk', 'ಹಂಪಿ ಸಂಜೆಗಳು',
        'Sample · 2 days / 1 night',
        [('Stone ruins and temple evenings', 'ಕಲ್ಲಿನ ಅವಶೇಷಗಳು ಮತ್ತು ದೇಗುಲ ಸಂಜೆಗಳು'), ('Local guide who tells the stories', 'ಕಥೆ ಹೇಳುವ ಸ್ಥಳೀಯ ಮಾರ್ಗದರ್ಶಕ'), ('Sunset above the boulders', 'ಬಂಡೆಗಳ ಮೇಲೆ ಸೂರ್ಯಾಸ್ತ')],
        'Price on enquiry', 'hampi-dusk'),
    pkg('families', 'Families', 'img/mysore.jpg', 'Mysuru palace and Bandipur safari', 'ಮೈಸೂರು ಅರಮನೆ ಮತ್ತು ಬಂಡೀಪುರ ಸಫಾರಿ',
        'Sample · 3 days / 2 nights',
        [('Palace visit and city evening', 'ಅರಮನೆ ಭೇಟಿ ಮತ್ತು ನಗರದ ಸಂಜೆ'), ('Jeep safari in Bandipur forest', 'ಬಂಡೀಪುರ ಕಾಡಿನಲ್ಲಿ ಜೀಪ್ ಸಫಾರಿ'), ('Family-friendly stays', 'ಕುಟುಂಬ ಸ್ನೇಹಿ ವಾಸ್ತವ್ಯ')],
        'Price on enquiry', 'mysuru-bandipur'),
    pkg('families', 'Families', 'img/jog.jpg', 'Jog Falls and Agumbe weekend', 'ಜೋಗ ಜಲಪಾತ ಮತ್ತು ಆಗುಂಬೆ ವಾರಾಂತ್ಯ',
        'Sample · 3 days / 2 nights',
        [('Waterfall viewpoints', 'ಜಲಪಾತ ವೀಕ್ಷಣಾ ತಾಣಗಳು'), ('Sunset at Agumbe', 'ಆಗುಂಬೆಯಲ್ಲಿ ಸೂರ್ಯಾಸ್ತ'), ('Easy walks for all ages', 'ಎಲ್ಲ ವಯಸ್ಸಿನವರಿಗೂ ಸುಲಭ ನಡಿಗೆ')],
        'Price on enquiry', 'jog-agumbe'),
    pkg('groups', 'Group', 'img/tala.jpg', 'Karnataka group escape', 'ಕರ್ನಾಟಕ ಗುಂಪು ಪ್ರವಾಸ',
        'Sample · 4 days / 3 nights',
        [('Small group, planned together', 'ಸಣ್ಣ ಗುಂಪು, ಒಟ್ಟಿಗೆ ಯೋಜಿತ'), ('Forest and waterfall trails', 'ಕಾಡು ಮತ್ತು ಜಲಪಾತ ದಾರಿಗಳು'), ('Shared dinners on the road', 'ದಾರಿಯಲ್ಲಿ ಹಂಚಿಕೊಂಡ ಊಟ')],
        'Price on enquiry', 'karnataka-group'),
    pkg('groups', 'Group', 'img/mangalore.jpg', 'Coast and temple group', 'ತೀರ ಮತ್ತು ದೇಗುಲ ಗುಂಪು',
        'Sample · 3 days / 2 nights',
        [('Mangalore coast and temple towns', 'ಮಂಗಳೂರು ತೀರ ಮತ್ತು ದೇಗುಲ ಪಟ್ಟಣಗಳು'), ('Local food walk', 'ಸ್ಥಳೀಯ ಆಹಾರದ ನಡಿಗೆ'), ('Meet your group on day one', 'ಮೊದಲ ದಿನವೇ ನಿಮ್ಮ ಗುಂಪನ್ನು ಭೇಟಿಯಾಗಿ')],
        'Price on enquiry', 'coast-group'),
    pkg('world', 'World', None, 'Beyond India: a world journey', 'ಭಾರತದಾಚೆ: ವಿಶ್ವ ಪಯಣ',
        'Custom · any length',
        [('Tailored to your dates and budget', 'ನಿಮ್ಮ ದಿನಾಂಕ ಮತ್ತು ಬಜೆಟ್‌ಗೆ ತಕ್ಕಂತೆ'), ('Partner stays and local guides', 'ಪಾಲುದಾರ ವಾಸ್ತವ್ಯ ಮತ್ತು ಸ್ಥಳೀಯ ಮಾರ್ಗದರ್ಶಕರು'), ('Group or private', 'ಗುಂಪು ಅಥವಾ ಖಾಸಗಿ')],
        'Enquire for a quote', 'world-journey'),
])

PACKAGES = hero_page(
    'Packages', 'ಪ್ಯಾಕೇಜ್‌ಗಳು',
    'Pick a way to travel.', 'ಪ್ರಯಾಣದ ದಾರಿ ಆರಿಸಿ',
    'Every package is a starting point. Tell us the dates and the people, and we shape the trip around you. Prices are shared on enquiry, after we understand your plan.',
    'ಪ್ರತಿ ಪ್ಯಾಕೇಜ್ ಒಂದು ಆರಂಭಬಿಂದು. ದಿನಾಂಕ ಮತ್ತು ಜನರನ್ನು ತಿಳಿಸಿ, ನಾವು ನಿಮ್ಮ ಪಯಣವನ್ನು ರೂಪಿಸುತ್ತೇವೆ. ದರವನ್ನು ನಿಮ್ಮ ಯೋಜನೆ ತಿಳಿದ ನಂತರ ಹಂಚಿಕೊಳ್ಳುತ್ತೇವೆ.',
    'vid/falls.mp4', 'img/jog.jpg', 'Packages')

PACKAGES += sec(f'''
<div class="filters" role="group" aria-label="Filter packages">
  <button class="chip on" data-filter="all">{bi('All', 'ಎಲ್ಲ')}</button>
  <button class="chip" data-filter="couples">{bi('Couples', 'ಜೋಡಿ')}</button>
  <button class="chip" data-filter="solo">{bi('Solo', 'ಏಕಾಂಗಿ')}</button>
  <button class="chip" data-filter="families">{bi('Families', 'ಕುಟುಂಬ')}</button>
  <button class="chip" data-filter="groups">{bi('Groups', 'ಗುಂಪು')}</button>
  <button class="chip" data-filter="world">{bi('World', 'ಜಗತ್ತು')}</button>
</div>
<div class="grid g3" id="pkgs">{PACKAGES_CARDS}</div>
<p class="notice" style="margin-top:40px">{bi('The packages above are samples to show the shape of a trip. Every journey is designed for you. Prices and dates are shared when you enquire.', 'ಮೇಲಿನ ಪ್ಯಾಕೇಜ್‌ಗಳು ಪಯಣದ ಮಾದರಿಗಳು. ಪ್ರತಿ ಪಯಣವೂ ನಿಮಗಾಗಿ ರೂಪಿಸಲ್ಪಡುತ್ತದೆ. ದರ ಮತ್ತು ದಿನಾಂಕಗಳನ್ನು ವಿಚಾರಿಸಿದಾಗ ಹಂಚಿಕೊಳ್ಳುತ್ತೇವೆ.')}</p>
''')

# ---------------------------------------------------------------- DESTINATIONS
INDIA = [
    ('Karnataka', 'ಕರ್ನಾಟಕ', 'Waterfalls, forests, coffee hills, temple ruins and the Arabian Sea coast. Our home ground, and our deepest knowledge.', 'ನಮ್ಮ ನೆಲ. ಜಲಪಾತ, ಕಾಡು, ಕಾಫಿ ಬೆಟ್ಟ, ದೇಗುಲ ಅವಶೇಷ ಮತ್ತು ಅರಬ್ಬಿ ಸಮುದ್ರ ತೀರ.'),
    ('Kerala', 'ಕೇರಳ', 'Backwaters, tea country and a slow rhythm by the water.', 'ಹಿನ್ನೀರು, ಚಹಾ ತೋಟ ಮತ್ತು ನೀರಿನ ಬಳಿಯ ನಿಧಾನ ಲಯ.'),
    ('Goa', 'ಗೋವಾ', 'Beaches, Portuguese-era towns and easy coastal days.', 'ಕಡಲ ತೀರಗಳು, ಪೋರ್ಚುಗೀಸ್ ಕಾಲದ ಪಟ್ಟಣಗಳು ಮತ್ತು ಸುಲಭ ಕರಾವಳಿ ದಿನಗಳು.'),
    ('Himachal Pradesh', 'ಹಿಮಾಚಲ ಪ್ರದೇಶ', 'Himalayan valleys, pine forests and mountain towns.', 'ಹಿಮಾಲಯದ ಕಣಿವೆ, ಪೈನ್ ಕಾಡು ಮತ್ತು ಪರ್ವತ ಪಟ್ಟಣಗಳು.'),
    ('Rajasthan', 'ರಾಜಸ್ಥಾನ', 'Forts, desert light and royal cities.', 'ಕೋಟೆ, ಮರುಭೂಮಿ ಬೆಳಕು ಮತ್ತು ರಾಜಮನೆತನದ ನಗರಗಳು.'),
    ('Ladakh', 'ಲಡಾಖ್', 'High passes, monasteries and wide cold skies.', 'ಎತ್ತರದ ಕಣಿವೆ, ಮಠಗಳು ಮತ್ತು ವಿಶಾಲ ತಣ್ಣನೆಯ ಆಕಾಶ.'),
]
WORLD = [
    ('Japan', 'ಜಪಾನ್', 'Temples, gardens, trains and seasons that change the city.'),
    ('Nepal', 'ನೇಪಾಳ', 'Mountain trails, monasteries and the Himalayan horizon.'),
    ('Sri Lanka', 'ಶ್ರೀಲಂಕಾ', 'Hill country, ancient cities and a coast that rewards slow travel.'),
    ('Southeast Asia', 'ಆಗ್ನೇಯ ಏಷ್ಯಾ', 'Islands, markets and temples across several countries.'),
    ('Europe', 'ಯುರೋಪ್', 'Old towns, rail routes and a different kind of history.'),
    ('Middle East', 'ಮಧ್ಯಪ್ರಾಚ್ಯ', 'Desert cities, markets and long-standing trade routes.'),
]

INDIA_HTML = ''.join(
    f'<div class="wcard rv"><h3>{bi(n, k)}</h3><p>{bi(d, dk)}</p></div>'
    for n, k, d, dk in INDIA)
WORLD_HTML = ''.join(
    f'<div class="wcard rv"><h3>{bi(n, k)}</h3><p>{bi(d, d)}</p></div>'
    for n, k, d in WORLD)

DEST = hero_page(
    'Destinations', 'ತಾಣಗಳು',
    'Karnataka, India, and the world.', 'ಕರ್ನಾಟಕ, ಭಾರತ, ಮತ್ತು ಜಗತ್ತು',
    'We start with the land we know best. From there we travel across India, and beyond it to the wider world.',
    'ನಮಗೆ ಚೆನ್ನಾಗಿ ತಿಳಿದ ನೆಲದಿಂದ ಆರಂಭಿಸುತ್ತೇವೆ. ಅಲ್ಲಿಂದ ಭಾರತದಾದ್ಯಂತ, ಮತ್ತು ವಿಶಾಲ ಜಗತ್ತಿನವರೆಗೆ.',
    'vid/ruins.mp4', 'img/hampi.jpg', 'Destinations')

DEST += sec(f'''
<div class="center rv" style="margin-bottom:60px">
  <span class="eyebrow">{bi('Karnataka · our home', 'ಕರ್ನಾಟಕ · ನಮ್ಮ ನೆಲ')}</span>
  <h2>{bi('Where we know every road.', 'ಪ್ರತಿ ದಾರಿಯೂ ಗೊತ್ತಿರುವ ನೆಲ.')}</h2>
</div>
<div class="places">
  <div class="tile wide rv"><div class="ph" style="background-image:url('img/jog.jpg')"></div><div class="lab">{bi('Jog Falls', 'ಜೋಗ ಜಲಪಾತ')}</div></div>
  <div class="tile tall rv d1"><div class="ph" style="background-image:url('img/agumbe.jpg')"></div><div class="lab">{bi('Agumbe', 'ಆಗುಂಬೆ')}</div></div>
  <div class="tile rv d2"><div class="ph" style="background-image:url('img/hampi.jpg')"></div><div class="lab">{bi('Hampi', 'ಹಂಪಿ')}</div></div>
  <div class="tile rv"><div class="ph" style="background-image:url('img/bandipur.jpg')"></div><div class="lab">{bi('Bandipur', 'ಬಂಡೀಪುರ')}</div></div>
  <div class="tile rv d1"><div class="ph" style="background-image:url('img/coorg.jpg')"></div><div class="lab">{bi('Coorg', 'ಕೊಡಗು')}</div></div>
  <div class="tile wide rv d2"><div class="ph" style="background-image:url('img/mangalore.jpg')"></div><div class="lab">{bi('Mangalore shore', 'ಮಂಗಳೂರು ತೀರ')}</div></div>
</div>
''', 'bg-sky')

DEST += sec(f'''
<div class="center rv" style="margin-bottom:60px">
  <span class="eyebrow">{bi('Across India', 'ಭಾರತದಾದ್ಯಂತ')}</span>
  <h2>{bi('Beyond Karnataka', 'ಕರ್ನಾಟಕದಾಚೆ')}</h2>
</div>
<div class="world">{INDIA_HTML}</div>
''')

DEST += sec(f'''
<div class="center rv" style="margin-bottom:60px">
  <span class="eyebrow">{bi('Around the world', 'ಜಗತ್ತಿನಾದ್ಯಂತ')}</span>
  <h2>{bi('Further than India', 'ಭಾರತದಾಚೆಯ ದೂರ')}</h2>
  <p style="margin:18px auto 0">{bi('International journeys are tailored to your dates, your budget and your travel companions. Tell us the place, and we will design the road.', 'ವಿದೇಶ ಪಯಣಗಳನ್ನು ನಿಮ್ಮ ದಿನಾಂಕ, ಬಜೆಟ್ ಮತ್ತು ಸಹಪ್ರಯಾಣಿಕರಿಗೆ ತಕ್ಕಂತೆ ರೂಪಿಸುತ್ತೇವೆ. ತಾಣ ತಿಳಿಸಿ, ದಾರಿ ನಾವು ರೂಪಿಸುತ್ತೇವೆ.')}</p>
</div>
<div class="world">{WORLD_HTML}</div>
<div class="center" style="margin-top:50px"><a class="btn" href="contact.html">{bi('Ask about a destination', 'ತಾಣದ ಬಗ್ಗೆ ವಿಚಾರಿಸಿ')}</a></div>
''', 'bg-sky')

# ---------------------------------------------------------------- GROUP JOURNEYS
GROUP = hero_page(
    'Group journeys', 'ಗುಂಪು ಪಯಣ',
    'Strangers who become company.', 'ಅಪರಿಚಿತರು ಸಂಗಾತಿಗಳಾಗುವಾಗ',
    'Travelling alone, but not wanting to be alone? We plan the route, gather a small group, and walk it together.',
    'ಒಬ್ಬರೇ ಪ್ರಯಾಣಿಸಲು ಬಯಸುತ್ತೀರಾ ಆದರೆ ಏಕಾಂಗಿಯಾಗಿರಲು ಇಷ್ಟವಿಲ್ಲವೇ? ದಾರಿ ಯೋಜಿಸಿ, ಸಣ್ಣ ಗುಂಪನ್ನು ಕೂಡಿಸಿ, ಒಟ್ಟಿಗೆ ನಡೆಯುತ್ತೇವೆ.',
    'vid/coast.mp4', 'img/mangalore.jpg', 'Group journeys')

GROUP += sec(f'''
<div class="center rv" style="margin-bottom:64px">
  <span class="eyebrow">{bi('How a group journey works', 'ಗುಂಪು ಪಯಣ ಹೇಗೆ ನಡೆಯುತ್ತದೆ')}</span>
  <h2>{bi('Four steps, one group.', 'ನಾಲ್ಕು ಹಂತ, ಒಂದೇ ಗುಂಪು.')}</h2>
</div>
<div class="grid g4 steps">
  <div class="step rv"><div class="n">1</div><h3>{bi('Choose a trip', 'ಪ್ರವಾಸ ಆರಿಸಿ')}</h3><p>{bi('Pick a group route, or suggest one you would like us to plan.', 'ಗುಂಪು ದಾರಿ ಆರಿಸಿ, ಅಥವಾ ನೀವು ಬಯಸುವ ದಾರಿಯನ್ನು ಸೂಚಿಸಿ.')}</p></div>
  <div class="step rv d1"><div class="n">2</div><h3>{bi('We gather the group', 'ನಾವು ಗುಂಪನ್ನು ಕೂಡಿಸುತ್ತೇವೆ')}</h3><p>{bi('We bring together travellers with similar pace and interests.', 'ಒಂದೇ ವೇಗ ಮತ್ತು ಆಸಕ್ತಿಯ ಪ್ರಯಾಣಿಕರನ್ನು ಒಟ್ಟುಗೂಡಿಸುತ್ತೇವೆ.')}</p></div>
  <div class="step rv d2"><div class="n">3</div><h3>{bi('Meet before you go', 'ಹೋಗುವ ಮೊದಲು ಭೇಟಿ')}</h3><p>{bi('We share the plan and the people, so the trip begins before the road does.', 'ಯೋಜನೆ ಮತ್ತು ಜನರನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತೇವೆ, ದಾರಿಗಿಂತ ಮೊದಲೇ ಪಯಣ ಆರಂಭ.')}</p></div>
  <div class="step rv d3"><div class="n">4</div><h3>{bi('Travel together', 'ಒಟ್ಟಿಗೆ ಪ್ರಯಾಣ')}</h3><p>{bi('Shared meals, shared trails, and friends to bring home.', 'ಹಂಚಿಕೊಂಡ ಊಟ, ಹಂಚಿಕೊಂಡ ದಾರಿ, ಮನೆಗೆ ತರುವ ಗೆಳೆಯರು.')}</p></div>
</div>
''', 'bg-sky')

GROUP += sec(f'''
<div class="grid g2" style="gap:60px;align-items:start">
  <div class="rv">
    <span class="eyebrow">{bi('Good to know', 'ತಿಳಿದಿರಲಿ')}</span>
    <h2>{bi('Questions people ask', 'ಜನರು ಕೇಳುವ ಪ್ರಶ್ನೆಗಳು')}</h2>
  </div>
  <div class="rv d1">
    <details open><summary>{bi('Do I need to know anyone in the group?', 'ಗುಂಪಿನ ಯಾರಾದರೂ ನನಗೆ ಗೊತ್ತಿರಬೇಕೇ?')}</summary><p>{bi('No. Most of our group travellers come alone. The trip is designed so people get to know each other naturally, over meals and shared walks.', 'ಇಲ್ಲ. ನಮ್ಮ ಗುಂಪು ಪ್ರಯಾಣಿಕರಲ್ಲಿ ಹೆಚ್ಚಿನವರು ಒಬ್ಬರೇ ಬರುತ್ತಾರೆ. ಊಟ ಮತ್ತು ಜೊತೆಯ ನಡಿಗೆಗಳಲ್ಲಿ ಪರಸ್ಪರ ಪರಿಚಯವಾಗುವಂತೆ ಪಯಣ ರೂಪಿಸಲ್ಪಡುತ್ತದೆ.')}</p></details>
    <details><summary>{bi('Can I join a group for part of a trip?', 'ಪ್ರವಾಸದ ಒಂದು ಭಾಗಕ್ಕೆ ಗುಂಪಿಗೆ ಸೇರಬಹುದೇ?')}</summary><p>{bi('Often yes. Tell us which days you can join, and we will check what is planned for those days.', 'ಸಾಮಾನ್ಯವಾಗಿ ಹೌದು. ಯಾವ ದಿನ ಸೇರಬಹುದು ಎಂದು ತಿಳಿಸಿ, ಆ ದಿನಗಳ ಯೋಜನೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತೇವೆ.')}</p></details>
    <details><summary>{bi('How is the group size decided?', 'ಗುಂಪಿನ ಗಾತ್ರ ಹೇಗೆ ನಿರ್ಧಾರವಾಗುತ್ತದೆ?')}</summary><p>{bi('Groups are kept small enough to move together and large enough to share the cost. We confirm the final group with you before you book.', 'ಒಟ್ಟಿಗೆ ಸಾಗಲು ಸಾಕಷ್ಟು ಸಣ್ಣದು, ವೆಚ್ಚ ಹಂಚಿಕೊಳ್ಳಲು ಸಾಕಷ್ಟು ದೊಡ್ಡದು. ಬುಕ್ ಮಾಡುವ ಮೊದಲು ಅಂತಿಮ ಗುಂಪನ್ನು ನಿಮ್ಮೊಂದಿಗೆ ದೃಢಪಡಿಸುತ್ತೇವೆ.')}</p></details>
    <details><summary>{bi('What about costs?', 'ವೆಚ್ಚದ ಬಗ್ಗೆ?')}</summary><p>{bi('Costs are shared on enquiry, with the plan. Nothing is booked until you have seen the breakdown and agreed to it.', 'ವೆಚ್ಚವನ್ನು ವಿಚಾರಿಸಿದಾಗ ಯೋಜನೆಯೊಂದಿಗೆ ಹಂಚಿಕೊಳ್ಳುತ್ತೇವೆ. ವಿವರ ನೋಡಿ ಒಪ್ಪುವವರೆಗೆ ಏನನ್ನೂ ಬುಕ್ ಮಾಡುವುದಿಲ್ಲ.')}</p></details>
  </div>
</div>''')

GROUP += sec(f'''
<div class="center rv">
  <h2 style="margin-bottom:22px">{bi('Find your group.', 'ನಿಮ್ಮ ಗುಂಪನ್ನು ಹುಡುಕಿ.')}</h2>
  <div class="actions" style="justify-content:center"><a class="btn" href="contact.html?package=group-journey">{bi('Enquire about a group', 'ಗುಂಪಿನ ಬಗ್ಗೆ ವಿಚಾರಿಸಿ')}</a><a class="btn ghost" href="packages.html?cat=groups">{bi('See group packages', 'ಗುಂಪು ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ನೋಡಿ')}</a></div>
</div>''', 'bg-forest')

# ---------------------------------------------------------------- PARTNERS
PARTNERS = hero_page(
    'Partners', 'ಪಾಲುದಾರರು',
    'The places behind every journey.', 'ಪ್ರತಿ ಪಯಣದ ಹಿಂದಿನ ತಾಣಗಳು',
    'We work with the people who make places feel like home: stay hosts, guides, heritage sites and local operators.',
    'ತಾಣಗಳನ್ನು ಮನೆಯಂತೆ ಅನಿಸುವಂತೆ ಮಾಡುವ ಜನರೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತೇವೆ: ವಾಸ್ತವ್ಯದ ಆತಿಥೇಯರು, ಮಾರ್ಗದರ್ಶಕರು, ಪರಂಪರೆಯ ತಾಣಗಳು ಮತ್ತು ಸ್ಥಳೀಯ ಸಂಸ್ಥೆಗಳು.',
    'vid/sunset.mp4', 'img/agumbe.jpg', 'Partners')

PARTNERS += sec(f'''
<div class="center rv" style="margin-bottom:60px">
  <span class="eyebrow">{bi('Who we partner with', 'ನಾವು ಯಾರೊಂದಿಗೆ ಪಾಲುದಾರರು')}</span>
  <h2>{bi('Four kinds of partners', 'ನಾಲ್ಕು ರೀತಿಯ ಪಾಲುದಾರರು')}</h2>
</div>
<div class="grid g2">
  <div class="pcat rv"><div class="ic">R</div><h3>{bi('Resorts and homestays', 'ರೆಸಾರ್ಟ್ ಮತ್ತು ಹೋಮ್‌ಸ್ಟೇ')}</h3><p>{bi('Places to stay that are clean, honest and kind to the land around them.', 'ಸ್ವಚ್ಛ, ಪ್ರಾಮಾಣಿಕ ಮತ್ತು ಸುತ್ತಲಿನ ನೆಲಕ್ಕೆ ದಯೆ ತೋರುವ ವಾಸ್ತವ್ಯ.')}</p></div>
  <div class="pcat rv d1"><div class="ic">G</div><h3>{bi('Local guides', 'ಸ್ಥಳೀಯ ಮಾರ್ಗದರ್ಶಕರು')}</h3><p>{bi('People who know the stories, the trails and the best hours of the day.', 'ಕಥೆ, ದಾರಿ ಮತ್ತು ದಿನದ ಉತ್ತಮ ಸಮಯ ಗೊತ್ತಿರುವ ಜನರು.')}</p></div>
  <div class="pcat rv"><div class="ic">H</div><h3>{bi('Heritage and nature sites', 'ಪರಂಪರೆ ಮತ್ತು ಪ್ರಕೃತಿ ತಾಣಗಳು')}</h3><p>{bi('Temples, ruins, parks and waterfalls we visit with care.', 'ದೇಗುಲ, ಅವಶೇಷ, ಉದ್ಯಾನ ಮತ್ತು ಜಲಪಾತ, ಕಾಳಜಿಯಿಂದ ಭೇಟಿ ನೀಡುವ ತಾಣಗಳು.')}</p></div>
  <div class="pcat rv d1"><div class="ic">T</div><h3>{bi('Tour operators abroad', 'ವಿದೇಶದ ಪ್ರವಾಸ ಸಂಸ್ಥೆಗಳು')}</h3><p>{bi('For journeys beyond India, we work with trusted operators in each place.', 'ಭಾರತದಾಚೆಯ ಪಯಣಗಳಿಗೆ, ಪ್ರತಿ ಸ್ಥಳದ ನಂಬಿಕಾರ್ಹ ಸಂಸ್ಥೆಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತೇವೆ.')}</p></div>
</div>
''')

PARTNERS += sec(f'''
<div class="grid g2" style="gap:60px;align-items:center">
  <div class="rv">
    <span class="eyebrow">{bi('Become a partner', 'ಪಾಲುದಾರರಾಗಿ')}</span>
    <h2>{bi('Have a place worth sharing?', 'ಹಂಚಿಕೊಳ್ಳಲು ಯೋಗ್ಯ ತಾಣವಿದೆಯೇ?')}</h2>
    <p>{bi('Tell us about your stay, your guides or your site. We will get in touch to talk about how we can work together.', 'ನಿಮ್ಮ ವಾಸ್ತವ್ಯ, ಮಾರ್ಗದರ್ಶಕರು ಅಥವಾ ತಾಣದ ಬಗ್ಗೆ ತಿಳಿಸಿ. ಒಟ್ಟಿಗೆ ಹೇಗೆ ಕೆಲಸ ಮಾಡಬಹುದು ಎಂದು ಮಾತನಾಡಲು ಸಂಪರ್ಕಿಸುತ್ತೇವೆ.')}</p>
    <div class="actions"><a class="btn" href="contact.html?package=partnership">{bi('Get in touch', 'ಸಂಪರ್ಕಿಸಿ')}</a></div>
  </div>
  <div class="rv d1"><div class="ph" style="height:440px;border-radius:20px;background:url('img/gokarna.jpg') center/cover no-repeat"></div></div>
</div>''')

# ---------------------------------------------------------------- CONTACT
CONTACT = hero_page(
    'Contact', 'ಸಂಪರ್ಕ',
    'Tell us about your journey.', 'ನಿಮ್ಮ ಪಯಣದ ಬಗ್ಗೆ ತಿಳಿಸಿ',
    'Share a few details and we will reply with ideas and a plan. No obligation, and no booking until you say yes.',
    'ಕೆಲವು ವಿವರ ಹಂಚಿಕೊಳ್ಳಿ, ನಾವು ಆಲೋಚನೆ ಮತ್ತು ಯೋಜನೆಯೊಂದಿಗೆ ಉತ್ತರಿಸುತ್ತೇವೆ. ಬಾಧ್ಯತೆ ಇಲ್ಲ, ನೀವು ಹೌದು ಎನ್ನುವವರೆಗೆ ಬುಕ್ಕಿಂಗ್ ಇಲ್ಲ.',
    'vid/hero.mp4', 'img/cover.jpg', 'Contact')

CONTACT += sec(f'''
<div class="grid g2" style="gap:64px;align-items:start">
  <div class="rv">
    <span class="eyebrow">{bi('Enquiry', 'ವಿಚಾರಣೆ')}</span>
    <h2 style="margin-bottom:24px">{bi('Start with a few details.', 'ಕೆಲವು ವಿವರಗಳೊಂದಿಗೆ ಆರಂಭಿಸಿ.')}</h2>
    <form class="enq" id="enq">
      <label>{bi('Your name', 'ನಿಮ್ಮ ಹೆಸರು')}<input name="name" required autocomplete="name" /></label>
      <label>{bi('Email', 'ಇಮೇಲ್')}<input name="email" type="email" required autocomplete="email" /></label>
      <label>{bi('Phone (optional)', 'ಫೋನ್ (ಐಚ್ಛಿಕ)')}<input name="phone" type="tel" autocomplete="tel" /></label>
      <label>{bi('Trip type', 'ಪ್ರವಾಸದ ಪ್ರಕಾರ')}
        <select name="trip">
          <option>Couples</option><option>Solo</option><option>Families</option><option>Group journey</option><option>World journey</option><option>Partnership</option><option>Not sure yet</option>
        </select></label>
      <label>{bi('Travellers', 'ಪ್ರಯಾಣಿಕರು')}<input name="travellers" placeholder="e.g. 2 adults" /></label>
      <label>{bi('Preferred dates', 'ಆದ್ಯತೆಯ ದಿನಾಂಕ')}<input name="dates" placeholder="e.g. March, 4 days" /></label>
      <label class="full">{bi('Where would you like to go?', 'ಎಲ್ಲಿಗೆ ಹೋಗಲು ಬಯಸುತ್ತೀರಿ?')}<input name="where" placeholder="Karnataka, Kerala, Japan..." /></label>
      <label class="full">{bi('Anything else we should know', 'ತಿಳಿದಿರಬೇಕಾದ ಇನ್ನೇನಾದರೂ')}<textarea name="message"></textarea></label>
      <div class="full"><button class="btn" type="submit">{bi('Send enquiry', 'ವಿಚಾರಣೆ ಕಳುಹಿಸಿ')}</button></div>
    </form>
    <p class="notice">{bi('Sending opens your email app with these details filled in, so nothing leaves your device until you press send.', 'ಕಳುಹಿಸಿದಾಗ ನಿಮ್ಮ ಇಮೇಲ್ ಆ್ಯಪ್ ಈ ವಿವರಗಳೊಂದಿಗೆ ತೆರೆಯುತ್ತದೆ. ನೀವು ಕಳುಹಿಸುವವರೆಗೆ ಏನೂ ಹೊರಹೋಗುವುದಿಲ್ಲ.')}</p>
  </div>
  <div class="rv d1">
    <div class="card" style="margin-bottom:26px">
      <h3>{bi('Write to us', 'ನಮಗೆ ಬರೆಯಿರಿ')}</h3>
      <p><a class="link" href="mailto:hello@payana.travel">hello@payana.travel</a></p>
    </div>
    <div class="card" style="margin-bottom:26px">
      <h3>{bi('Where we are', 'ನಾವು ಎಲ್ಲಿದ್ದೇವೆ')}</h3>
      <p>{bi('Mangalore, Karnataka, India', 'ಮಂಗಳೂರು, ಕರ್ನಾಟಕ, ಭಾರತ')}</p>
    </div>
    <div class="ph" style="height:380px;border-radius:20px;background:url('img/mysore.jpg') center/cover no-repeat"></div>
  </div>
</div>''')

# ---------------------------------------------------------------- WRITE
pages = {
    'index.html': ('Journeys from Karnataka · Beyond the bend', 'Payana designs journeys for couples, solo travellers, families and groups, across India and around the world.', HOME),
    'about.html': ('About', 'Payana is a travel company from Mangalore, Karnataka. Our word means journey in Kannada.', ABOUT),
    'packages.html': ('Packages', 'Packages for couples, solo travellers, families and groups, across India and the world.', PACKAGES),
    'destinations.html': ('Destinations', 'Karnataka first, then India, then the world.', DEST),
    'group-journeys.html': ('Group journeys', 'Travel alone, arrive with friends. How Payana group journeys work.', GROUP),
    'partners.html': ('Partners', 'The stays, guides and sites behind every Payana journey.', PARTNERS),
    'contact.html': ('Contact', 'Tell us about your journey. Enquire about a trip with Payana.', CONTACT),
}
for name, (title, desc, body) in pages.items():
    page(name, title, desc, name, body)
