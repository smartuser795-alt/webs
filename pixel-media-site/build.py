#!/usr/bin/env python3
"""Generates the six service pages and rewrites the nav across the site.

Run from pixel-media-site/:  python3 build.py
Edit content here, not in the generated HTML — the pages are overwritten.
"""

import os, re

# ── the services menu ────────────────────────────────────────
NAV = [
    ("website-development",   "Website Development",    "Landing, ecommerce, corporate, cinematic"),
    ("web-app-development",   "Web App Development",    "CRM, lead systems, WhatsApp automation"),
    ("crypto-payment-gateway","Crypto Payment Gateway", "Accept USDT, BTC and ETH on your site"),
    ("meta-advertising",      "Meta Advertising",       "Facebook and Instagram lead campaigns"),
    ("google-advertising",    "Google Advertising",     "Search, Performance Max and YouTube"),
    ("ai-performance-marketing","AI Performance Marketing","Creative testing and budget automation"),
]

# ── mockup builders (pure CSS/SVG, no image files) ───────────
def browser(url, inner, label):
    return f'''<figure class="mock">
  <div class="mock__bar"><span class="mock__d"></span><span class="mock__d"></span><span class="mock__d"></span>
    <span class="mock__url">{url}</span></div>
  <div class="mock__body">{inner}</div>
  <figcaption class="mock__cap">{label}</figcaption>
</figure>'''

def app(title, inner, label):
    return f'''<figure class="mock mock--app">
  <div class="mock__bar mock__bar--app"><span class="mock__dot"></span><span class="mock__t">{title}</span></div>
  <div class="mock__body">{inner}</div>
  <figcaption class="mock__cap">{label}</figcaption>
</figure>'''

def bar(w, h=8, c=""):
    return f'<span class="mk-bar{c}" style="width:{w}%;height:{h}px"></span>'

M = {}

M["landing"] = browser("clientsite.in/apply", f'''
<div class="mk mk--hero">
  <div class="mk-nav"><span class="mk-logo"></span><span class="mk-links">{bar(14,6)}{bar(14,6)}{bar(14,6)}</span><span class="mk-btn"></span></div>
  <div class="mk-pad">
    {bar(74,17)}{bar(52,17)}
    <div class="mk-sp"></div>{bar(88,6," mk-bar--mute")}{bar(70,6," mk-bar--mute")}
    <div class="mk-row"><span class="mk-cta"></span><span class="mk-cta mk-cta--g"></span></div>
    <div class="mk-form"><span class="mk-fi"></span><span class="mk-fi"></span><span class="mk-fs"></span></div>
  </div>
</div>''', "Lead-capture landing page — form above the fold, one action")

M["ecom"] = browser("clientstore.in/collections", f'''
<div class="mk">
  <div class="mk-nav"><span class="mk-logo"></span><span class="mk-links">{bar(18,6)}{bar(18,6)}</span><span class="mk-cart"></span></div>
  <div class="mk-pad">
    {bar(46,12)}<div class="mk-sp"></div>
    <div class="mk-grid mk-grid--4">
      <span class="mk-card"><i class="mk-img"></i>{bar(80,6)}{bar(44,6," mk-bar--brand")}</span>
      <span class="mk-card"><i class="mk-img"></i>{bar(70,6)}{bar(44,6," mk-bar--brand")}</span>
      <span class="mk-card"><i class="mk-img"></i>{bar(86,6)}{bar(44,6," mk-bar--brand")}</span>
      <span class="mk-card"><i class="mk-img"></i>{bar(62,6)}{bar(44,6," mk-bar--brand")}</span>
    </div>
  </div>
</div>''', "Ecommerce catalogue — filters, grid, one-tap checkout")

M["corp"] = browser("clientgroup.com", f'''
<div class="mk">
  <div class="mk-nav"><span class="mk-logo"></span><span class="mk-links">{bar(12,6)}{bar(12,6)}{bar(12,6)}{bar(12,6)}</span><span class="mk-btn"></span></div>
  <div class="mk-pad">
    {bar(64,15)}<div class="mk-sp"></div>{bar(84,6," mk-bar--mute")}
    <div class="mk-grid mk-grid--3">
      <span class="mk-card mk-card--tall">{bar(40,7," mk-bar--brand")}{bar(88,5," mk-bar--mute")}{bar(72,5," mk-bar--mute")}</span>
      <span class="mk-card mk-card--tall">{bar(40,7," mk-bar--brand")}{bar(82,5," mk-bar--mute")}{bar(66,5," mk-bar--mute")}</span>
      <span class="mk-card mk-card--tall">{bar(40,7," mk-bar--brand")}{bar(90,5," mk-bar--mute")}{bar(58,5," mk-bar--mute")}</span>
    </div>
  </div>
</div>''', "Corporate site — services, credentials, investor-safe tone")

M["cine"] = browser("clientstudio.com", f'''
<div class="mk mk--dark">
  <div class="mk-nav mk-nav--dark"><span class="mk-logo mk-logo--l"></span><span class="mk-links">{bar(14,6)}{bar(14,6)}</span></div>
  <div class="mk-stage">
    <span class="mk-glow"></span>
    <span class="mk-ttl">{bar(70,20," mk-bar--l")}{bar(44,20," mk-bar--l")}</span>
    <span class="mk-scroll"></span>
  </div>
  <div class="mk-strip">{bar(20,5," mk-bar--l")}{bar(20,5," mk-bar--l")}{bar(20,5," mk-bar--l")}</div>
</div>''', "Cinematic site — full-bleed motion, scroll-driven story")

M["crm"] = app("FX Broker CRM · Desk view", f'''
<div class="mk-app">
  <div class="mk-side">{bar(70,6," mk-bar--brand")}{bar(56,6)}{bar(64,6)}{bar(48,6)}{bar(60,6)}</div>
  <div class="mk-main">
    <div class="mk-kpis"><span class="mk-kpi">{bar(52,5," mk-bar--mute")}{bar(72,11)}</span><span class="mk-kpi">{bar(46,5," mk-bar--mute")}{bar(64,11)}</span><span class="mk-kpi">{bar(56,5," mk-bar--mute")}{bar(58,11)}</span></div>
    <div class="mk-tbl">
      <span class="mk-tr mk-tr--h">{bar(22,5," mk-bar--mute")}{bar(16,5," mk-bar--mute")}{bar(14,5," mk-bar--mute")}{bar(12,5," mk-bar--mute")}</span>
      <span class="mk-tr">{bar(24,6)}{bar(15,6)}<i class="mk-pill mk-pill--g"></i>{bar(12,6)}</span>
      <span class="mk-tr">{bar(19,6)}{bar(17,6)}<i class="mk-pill mk-pill--a"></i>{bar(12,6)}</span>
      <span class="mk-tr">{bar(27,6)}{bar(13,6)}<i class="mk-pill mk-pill--g"></i>{bar(12,6)}</span>
      <span class="mk-tr">{bar(21,6)}{bar(18,6)}<i class="mk-pill"></i>{bar(12,6)}</span>
    </div>
  </div>
</div>''', "FX broker CRM — KYC states, desk routing, deposit ledger")

M["leads"] = app("Lead Management · Pipeline", f'''
<div class="mk-app">
  <div class="mk-side">{bar(64,6," mk-bar--brand")}{bar(52,6)}{bar(58,6)}{bar(44,6)}</div>
  <div class="mk-main">
    <div class="mk-kan">
      <span class="mk-col">{bar(56,5," mk-bar--mute")}<i class="mk-tile"></i><i class="mk-tile"></i><i class="mk-tile"></i></span>
      <span class="mk-col">{bar(48,5," mk-bar--mute")}<i class="mk-tile"></i><i class="mk-tile"></i></span>
      <span class="mk-col">{bar(52,5," mk-bar--mute")}<i class="mk-tile mk-tile--b"></i><i class="mk-tile"></i><i class="mk-tile"></i></span>
      <span class="mk-col">{bar(44,5," mk-bar--mute")}<i class="mk-tile mk-tile--g"></i></span>
    </div>
  </div>
</div>''', "Lead management — stages, owners, source attribution")

M["wa"] = app("WhatsApp Automation · Flow", f'''
<div class="mk-app">
  <div class="mk-flow">
    <span class="mk-node mk-node--b">{bar(66,7," mk-bar--l")}</span>
    <span class="mk-line"></span>
    <span class="mk-node">{bar(74,7)}{bar(52,7," mk-bar--mute")}</span>
    <span class="mk-line"></span>
    <span class="mk-fork"><span class="mk-node mk-node--sm">{bar(70,7," mk-bar--mute")}</span><span class="mk-node mk-node--sm">{bar(70,7," mk-bar--mute")}</span></span>
  </div>
  <div class="mk-chat">
    <span class="mk-msg mk-msg--in">{bar(84,7)}{bar(58,7," mk-bar--mute")}</span>
    <span class="mk-msg mk-msg--out">{bar(72,7," mk-bar--l")}{bar(46,7," mk-bar--l")}</span>
    <span class="mk-msg mk-msg--in">{bar(64,7)}</span>
  </div>
</div>''', "WhatsApp automation — trigger, branch, handoff to a human")

M["pay"] = app("Crypto Checkout · Payment", f'''
<div class="mk-app mk-app--pay">
  <div class="mk-pay">
    {bar(44,6," mk-bar--mute")}<div class="mk-amt">{bar(56,20)}</div>
    <div class="mk-chain"><i class="mk-tok mk-tok--on"></i><i class="mk-tok"></i><i class="mk-tok"></i></div>
    <span class="mk-qr"></span>
    {bar(84,5," mk-bar--mute")}
    <div class="mk-conf"><i class="mk-tick"></i>{bar(52,6," mk-bar--good")}</div>
  </div>
</div>''', "Crypto checkout — network pick, QR, on-chain confirmation")


# ── page content ─────────────────────────────────────────────
def offer(t, d, m):
    return {"t": t, "d": d, "m": m}

PAGES = {
"website-development": dict(
  eyebrow="Website Development",
  h1="Sites built to <em>convert</em>, not just to launch.",
  sub="Every page we ship is wired to the ad account from day one — Pixel, Conversions API, and a form that actually reports back. If it can't be measured, we don't build it.",
  stats=[("Typical build","2–5 weeks"),("Lighthouse target","90+"),("Tracking","Pixel + CAPI"),("Handover","Full source")],
  intro="Four kinds of build, depending on what the page has to do.",
  offers=[
    offer("Landing pages","One page, one action. Form above the fold, proof underneath, and nothing competing for the click. This is what most ad traffic should hit — a landing page beats a homepage on cost per lead almost every time.", M["landing"]),
    offer("Ecommerce sites","Catalogue, cart, checkout, and the event tracking that makes ROAS reportable. Built on Shopify or WooCommerce where that fits, custom where it doesn't.", M["ecom"]),
    offer("Corporate sites","For businesses that get judged on their website before the first call — services, credentials, team, and a contact route that doesn't go to a dead inbox.", M["corp"]),
    offer("Cinematic websites","Full-bleed video, scroll-driven sequences, and motion that carries the brand. Heavier to build and only worth it when the product is visual — we'll tell you if it isn't.", M["cine"]),
  ],
  steps=[("Scope","We agree the pages, the one action each must drive, and what gets tracked."),
         ("Design","Layout and type direction first, in the browser, not a static mockup."),
         ("Build","Responsive, fast, accessible. Pixel and CAPI wired before launch."),
         ("Handover","You get the source, the hosting, and the tracking documentation.")],
),
"web-app-development": dict(
  eyebrow="Web App Development",
  h1="Internal tools that hold the <em>whole</em> operation.",
  sub="When a spreadsheet stops coping, this is what replaces it. Systems for brokers, sales desks and support teams — built around your actual workflow, not a template's idea of it.",
  stats=[("Typical build","6–12 weeks"),("Stack","Node · Postgres"),("Auth","Role-based"),("Hosting","Yours or ours")],
  intro="Four systems we build most often.",
  offers=[
    offer("FX broker CRM","Client onboarding, KYC states, desk routing, deposits and withdrawals in one ledger. Built for teams working leads at volume, with an audit trail on every state change.", M["crm"]),
    offer("Custom lead management","Your pipeline, your stages, your rules. Leads arrive from Meta and Google with their source intact, get assigned, and stop falling through gaps between tools.", M["leads"]),
    offer("WhatsApp automation","Instant reply on every lead, qualification questions, and a clean handoff to a human when the answer needs one. Built on the WhatsApp Business API, not a browser hack.", M["wa"]),
    offer("Crypto payment gateway","Accept stablecoins and major chains on your own checkout, with confirmations and settlement reporting. Detailed on <a href=\"crypto-payment-gateway.html\">its own page</a>.", M["pay"]),
  ],
  steps=[("Map the workflow","We sit with the team doing the work and write down what actually happens."),
         ("Data model","Entities, states, permissions. Getting this wrong is what makes tools rot."),
         ("Build in slices","One working slice at a time, in your hands, rather than six months of silence."),
         ("Run it","Deployment, backups, and a support window while your team settles in.")],
),
"crypto-payment-gateway": dict(
  eyebrow="Crypto Payment Gateway",
  h1="Take stablecoin payments <em>without</em> the custody headache.",
  sub="A checkout that accepts USDT, USDC, BTC and ETH, confirms on-chain, and reports settlement in a form your accountant can use. Non-custodial by default — funds land in your wallet, not ours.",
  stats=[("Networks","TRC20 · ERC20 · BEP20"),("Settlement","Direct to wallet"),("Confirmation","Webhook + email"),("Integration","REST + hosted page")],
  intro="What comes with the build.",
  offers=[
    offer("Hosted checkout","A payment page that handles network selection, address generation, QR display and confirmation states — drop in a link and you're taking payments.", M["pay"]),
    offer("Reconciliation reporting","Every payment recorded with its transaction hash, network, rate at time of payment, and INR equivalent, exportable for accounting.", None),
    offer("Webhooks into your system","Confirmed payments push straight into your CRM or order system, so fulfilment doesn't wait on someone refreshing a block explorer.", None),
  ],
  steps=[("Wallet setup","You control the receiving wallets. We never hold your funds or your keys."),
         ("Integration","Hosted page for a fast start, or the REST API when you want it inside your own checkout."),
         ("Testing","Full testnet run before a single real rupee moves."),
         ("Go live","Monitoring on confirmations, plus alerting when a payment stalls.")],
  note="Crypto payment acceptance is regulated differently across jurisdictions, and tax treatment in India is specific. We build the technical rails — take your own legal and tax advice on whether and how to use them.",
),
"meta-advertising": dict(
  eyebrow="Meta Advertising",
  h1="Facebook and Instagram, run to a <em>cost per lead</em>.",
  sub="The core of what Pixel Media does. 78 campaigns across the account, 3,277 leads delivered, and a cost per lead we agree on before any budget moves.",
  stats=[("Campaigns run","78"),("Leads delivered","3,277"),("Best cost per lead","₹19.59"),("Widest reach","434,167")],
  intro="What running the account actually involves.",
  offers=[
    offer("Lead campaigns","Instant forms and on-site conversions. Several angles tested small, losers cut fast, budget concentrated on what converts — that's the whole method.", None),
    offer("Awareness and reach","For launches and category building, where the job is to be seen cheaply and often enough to be remembered without burning frequency.", None),
    offer("Creative production","Static, video and carousel built for the feed, not repurposed from a brochure. New angles weekly while a campaign is scaling.", None),
    offer("Tracking that survives iOS","Pixel plus Conversions API, server-side, so the numbers you optimise on hold up after the browser stops cooperating.", None),
  ],
  steps=[("Audit","Existing account, tracking, and a written cost per lead we believe is reachable."),
         ("Test wide","Several angles and audiences on small budgets, to find the losers fast."),
         ("Cut and concentrate","Budget moves to what converts. Frequency held roughly between 1.0 and 2.2."),
         ("Scale and report","Daily budgets up while cost per lead holds. You get the same Ads Manager view we use.")],
  proof=True,
),
"google-advertising": dict(
  eyebrow="Google Advertising",
  h1="Catch the people already <em>looking</em> for you.",
  sub="Meta creates demand; Search captures it. Most accounts we run need both — Search for intent that already exists, Performance Max and YouTube to widen the top of the funnel.",
  stats=[("Formats","Search · PMax · YouTube"),("Match control","Negatives from week 1"),("Tracking","GA4 + offline import"),("Reporting","Query-level")],
  intro="The formats, and when each earns its budget.",
  offers=[
    offer("Search campaigns","Someone typing your service into Google is the warmest traffic there is. Tight match types, an aggressive negative list from week one, and ad copy written per ad group.", None),
    offer("Performance Max","Useful once Search is converting and you have a signal worth feeding it. Run too early it just spends — we hold it back until the conversion data supports it.", None),
    offer("YouTube","For demand generation where the product needs showing rather than describing. Cheap reach when the creative earns attention in the first five seconds.", None),
    offer("Conversion tracking","GA4, enhanced conversions, and offline conversion import so closed deals feed back into bidding rather than dying in your CRM.", None),
  ],
  steps=[("Keyword and intent map","What people actually type, and which of it is worth paying for."),
         ("Build tight","Small ad groups, matched copy, negatives in place before spend starts."),
         ("Read the queries","Weekly search-term review. This is where wasted budget hides."),
         ("Feed the algorithm","Offline conversions back into Google so bidding optimises to revenue, not form fills.")],
),
"ai-performance-marketing": dict(
  eyebrow="AI Performance Marketing",
  h1="More angles tested, <em>faster</em>, without more people.",
  sub="AI has not replaced media buying — it has made the boring half cheaper. We use it to generate and test more creative variants, spot decay early, and keep reporting current. A human still decides where the money goes.",
  stats=[("Variants per cycle","20–40"),("Review cadence","Daily"),("Decision-maker","Human"),("Reporting","Automated"),],
  intro="Where it genuinely helps, and where it doesn't.",
  offers=[
    offer("Creative generation at volume","Twenty to forty variants of a working angle in the time it used to take to make three. More shots on goal is the single biggest lever in paid social.", None),
    offer("Fatigue detection","Watching frequency and cost-per-result trends per creative, so a winner gets replaced before it drags the whole ad set down.", None),
    offer("Budget signals","Models flag which ad sets are drifting and by how much. The reallocation decision stays with the buyer running your account.", None),
    offer("Reporting that writes itself","Daily account summaries in plain language, so you know where things stand without waiting for a monthly deck.", None),
  ],
  steps=[("Find the angle manually","AI is good at variations, bad at knowing what will land. The first winner is human work."),
         ("Generate variants","Scale the angle that worked into many executions across formats."),
         ("Test and cut","Same discipline as any campaign — small budgets, fast cuts, concentrate on winners."),
         ("Human review","Every budget move above a threshold is signed off by the person running the account.")],
  note="We are deliberate about this: nothing here runs unsupervised on your money. Tools that auto-scale budgets without a human check are how accounts lose a month's spend in a weekend.",
),
}


# ── templating ───────────────────────────────────────────────
def nav_html(base, current=None):
    items = ""
    for slug, title, desc in NAV:
        on = ' aria-current="page"' if slug == current else ""
        items += f'<a href="{base}services/{slug}.html"{on}><b>{title}</b><small>{desc}</small></a>\n        '
    return f'''<nav class="tabs" aria-label="Sections">
      <div class="drop">
        <button class="drop__t" type="button" aria-expanded="false">Services
          <svg viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
        </button>
        <div class="drop__m">
        {items.strip()}
        </div>
      </div>
      <a href="{base}index.html#proof">Proof</a>
      <a href="{base}index.html#process">Process</a>
    </nav>'''

HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Pixel Media</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&family=IBM+Plex+Mono:wght@400;500;600&family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../styles.css?v=3">
<style>
/* Critical header rules, inlined so a stale or partial styles.css can never
   leave the Services menu expanded across the page. Keep in sync with the
   .drop / .bar blocks in styles.css. */
.bar{{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.88);border-bottom:1px solid #DFE6F1}}
.bar__in{{width:100%;max-width:1180px;margin-inline:auto;padding:0 clamp(20px,5vw,40px);height:62px;display:flex;align-items:center;gap:24px}}
.brand{{display:flex;align-items:center;gap:9px;text-decoration:none;margin-right:auto}}
.brand__logo{{height:30px;width:auto;display:block}}
.tabs{{display:flex;gap:4px;align-items:center}}
.drop__t{{display:inline-flex;align-items:center;gap:6px;appearance:none;background:none;border:0;cursor:pointer;font:500 14px/1 inherit;color:#5A6B87;padding:9px 13px;border-radius:8px}}
.drop__t svg{{width:10px;height:6px;flex:none}}
.tabs a{{font:500 14px/1 inherit;color:#5A6B87;text-decoration:none;padding:9px 13px;border-radius:8px}}
.drop{{position:relative}}
.drop__m{{position:absolute;top:calc(100% + 8px);left:0;z-index:50;width:min(92vw,340px);
  opacity:0;visibility:hidden;background:#fff;border:1px solid #DFE6F1;border-radius:12px;padding:7px}}
.drop.is-open .drop__m{{opacity:1;visibility:visible}}
.drop__m a{{display:block;padding:10px 12px;text-decoration:none}}
.drop__m b{{display:block}}
.drop__m small{{display:block}}
.bar__cta{{white-space:nowrap}}
@media (max-width:760px){{.tabs{{display:none}}}}
</style>
<link rel="icon" href="../favicon.png" type="image/png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<meta property="og:image" content="../assets/logo-large.png">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<header class="bar">
  <div class="bar__in">
    <a class="brand" href="../index.html" aria-label="Pixel Media, home">
      <img class="brand__logo" src="../assets/logo.png" width="357" height="72" alt="Pixel Media — Meta ad agency and site development">
    </a>
    {nav}
    <a class="btn btn--go bar__cta" href="../index.html#contact">Book an audit</a>
  </div>
</header>

<main id="main">
'''

FOOT = '''</main>

<footer class="foot">
  <div class="wrap foot__in">
    <p class="foot__b">Pixel&nbsp;Media</p>
    <p class="foot__t">Meta ad agency · Site development</p>
    <p class="foot__l"><a href="mailto:hello@pixelmedia.in">hello@pixelmedia.in</a></p>
    <p class="foot__c">Campaign data shown is from Pixel Media's own Meta Ads Manager account. Interface visuals on service pages are illustrative mockups of the kind of product we build, not screenshots of delivered client systems. Past performance on one account does not guarantee the same result on another.</p>
  </div>
</footer>
<script src="../services.js?v=3"></script>
</body>
</html>
'''

def build(slug, p):
    stats = "".join(f'<div class="strip__c"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p["stats"])

    blocks = ""
    for i, o in enumerate(p["offers"]):
        mock = o["m"] or ""
        flip = " svc--flip" if i % 2 else ""
        blocks += f'''
      <article class="svc{flip}">
        <div class="svc__t">
          <h3 class="svc__h">{o["t"]}</h3>
          <p class="svc__p">{o["d"]}</p>
        </div>
        <div class="svc__v">{mock}</div>
      </article>'''

    steps = "".join(
        f'<li class="step"><p class="step__n">Step {i+1}</p><h3 class="step__h">{t}</h3><p class="step__p">{d}</p></li>'
        for i, (t, d) in enumerate(p["steps"]))

    note = f'<p class="warn">{p["note"]}</p>' if p.get("note") else ""
    proof = ('<p class="head__p"><a class="lnk" href="../index.html#proof">See all 78 campaigns in the live account →</a></p>'
             if p.get("proof") else "")

    crumb = f'<nav class="crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a><span aria-hidden="true">/</span><span>{p["eyebrow"]}</span></nav>'

    body = f'''
<section class="hero">
  <div class="wrap">
    {crumb}
    <p class="eyebrow">{p["eyebrow"]}</p>
    <h1 class="hero__h hero__h--svc">{p["h1"]}</h1>
    <p class="hero__sub">{p["sub"]}</p>
    <div class="hero__cta">
      <a class="btn btn--go" href="../index.html#contact">Book an audit</a>
      <a class="btn btn--ghost" href="../index.html#proof">See the numbers</a>
    </div>
    <dl class="strip strip--svc">{stats}</dl>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <header class="head"><p class="eyebrow">What we build</p><h2 class="head__h">{p["intro"]}</h2>{proof}</header>
    {blocks}
    {note}
  </div>
</section>

<section class="band band--ink">
  <div class="wrap">
    <header class="head head--ink"><p class="eyebrow">How it runs</p><h2 class="head__h">From first call to live</h2></header>
    <ol class="steps steps--ink">{steps}</ol>
  </div>
</section>

<section class="band band--cta">
  <div class="wrap cta cta--mid">
    <div class="cta__l">
      <h2 class="cta__h">Tell us what this needs to do.</h2>
      <p class="cta__p">Describe the job in a line or two and we'll come back with scope, timeline and a number. Free, and useful even if you don't hire us.</p>
      <a class="btn btn--go" href="../index.html#contact">Start the conversation</a>
    </div>
    <div class="cta__r">
      <p class="cta__lab">Other services</p>
      <ul class="rel">{"".join(f'<li><a href="{s}.html">{t}</a></li>' for s, t, _ in NAV if s != slug)}</ul>
    </div>
  </div>
</section>
'''
    title = p["eyebrow"]
    desc = re.sub(r"<[^>]+>", "", p["sub"])[:155]
    return (HEAD.format(title=title, desc=desc, nav=nav_html("../", slug)) + body + FOOT)


here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(here, "services"), exist_ok=True)
for slug, p in PAGES.items():
    with open(os.path.join(here, "services", slug + ".html"), "w") as f:
        f.write(build(slug, p))
    print("wrote services/" + slug + ".html")

# ── swap the nav on the homepage ─────────────────────────────
idx = os.path.join(here, "index.html")
html = open(idx).read()
html = re.sub(r'<nav class="tabs".*?</nav>', nav_html(""), html, flags=re.S)
if 'services.js' not in html:
    html = html.replace('<script src="script.js"></script>',
                        '<script src="services.js"></script>\n<script src="script.js"></script>')
open(idx, "w").write(html)
print("updated index.html nav")
