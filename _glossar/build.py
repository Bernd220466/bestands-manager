import re, json, html, sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from terms import TERMS
def slug(t):
    t=t.lower().replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss')
    return re.sub(r'[^a-z0-9]+','-',t).strip('-')
names={t[0] for t in TERMS}
for t in TERMS:
    for r in t[4]: assert r in names,(t[0],r)
T=sorted(TERMS,key=lambda x:x[0].lower().replace('ä','a').replace('ö','o').replace('ü','u'))
letters=[]; body=[]
cur=None
for name,cat,defi,form,rel in T:
    L=name[0].upper()
    if L!=cur:
        if cur: body.append('</div>')
        cur=L; letters.append(L)
        body.append(f'<h2 class="g-letter" id="buchstabe-{L.lower()}">{L}</h2><div class="g-group">')
    rels=' · '.join(f'<a href="#{slug(r)}">{html.escape(r)}</a>' for r in rel)
    fh=f'<p class="g-formula"><span>Formel</span>{html.escape(form)}</p>' if form else ''
    body.append(f'''<article class="g-term" id="{slug(name)}" data-cat="{cat}" data-text="{html.escape((name+' '+defi).lower())}">
<h3>{html.escape(name)} <span class="g-cat">{cat}</span></h3>
<p>{html.escape(defi)}</p>{fh}
<p class="g-rel">Siehe auch: {rels}</p></article>''')
body.append('</div>')
cats=sorted({t[1] for t in TERMS})
# Gratis-Paket-Kasten: Formular und Hinweistext kommen aus der Startseite, damit beide immer gleich sind.
_root=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
_idx=open(__import__('os').path.join(_root,'index.html'),encoding='utf-8').read()
_g=_idx[_idx.index('<section id="gratis"'):]; _g=_g[:_g.index('</section>')]
_form=re.search(r'(<div class="gratis-form">.*?</div>)\s*</div>\s*$',_g,re.S).group(1)
GRATIS=f'''<section class="gp" id="gratis" aria-labelledby="gratis-h">
<div class="gp-text"><p class="eyebrow">Gratis-Paket</p>
<h2 id="gratis-h">Wie viel Geld liegt in Ihren Ladenhütern?</h2>
<p>Der „Ladenhüter-Schnellcheck“ (Excel) zeigt in 15 Minuten, wie viel Kapital in Ware steckt, die sich seit Monaten nicht verkauft – und mit welchen 20 Artikeln Sie anfangen. Mit dem Export, den Ihre Warenwirtschaft schon liefert.</p>
<ul><li>Kein Makro, keine Software, Ihre Daten bleiben bei Ihnen</li><li>Nur 6 Spalten nötig, inklusive letztes Verkaufsdatum</li><li>Dazu gratis: die Buchvorschau „Geld im Regal“ und die Leseprobe „KI im Einkauf und Lager“</li></ul></div>
{_form}
</section>'''

ld={"@context":"https://schema.org","@type":"DefinedTermSet","name":"Glossar Bestandsmanagement","url":"https://bestands-manager.com/glossar.html",
    "hasDefinedTerm":[{"@type":"DefinedTerm","name":t[0],"description":t[2],"url":"https://bestands-manager.com/glossar.html#"+slug(t[0])} for t in T]}
page=f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Glossar Bestandsmanagement · Bestands-Manager.com</title>
<meta name="description" content="Glossar Bestandsmanagement: {len(T)} Begriffe von ABC-Analyse bis Ziel-Reichweite – verständlich erklärt, mit Formeln. Für Händler, Einkäufer und Disponenten.">
<link rel="canonical" href="https://bestands-manager.com/glossar.html">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<meta name="theme-color" content="#0F1E38">
<meta property="og:image" content="https://bestands-manager.com/img/vorschaubild.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<style>
.glossar{{max-width:860px;margin:0 auto;padding-block:48px 72px}}
.glossar h1{{font-size:clamp(2.4rem,6vw,3.4rem);margin-bottom:14px}}
.g-lead{{color:var(--muted);font-size:1.1rem;max-width:62ch;margin:0 0 28px}}
.g-tools{{position:static;z-index:5;background:var(--bg);padding:14px 0 12px;border-bottom:1px solid var(--line);margin-bottom:8px}}
@media (min-width:760px){{.g-tools{{position:sticky;top:0;z-index:5}}}}
.g-search{{width:100%;font:inherit;font-size:1.05rem;padding:12px 14px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink)}}
.g-search:focus{{outline:3px solid var(--orange);outline-offset:1px}}
.g-chips{{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}}
.g-chips button{{font:inherit;font-size:.9rem;padding:5px 12px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--ink);cursor:pointer}}
.g-chips button[aria-pressed="true"]{{background:var(--navy);color:var(--on-navy);border-color:var(--navy)}}
.g-az{{display:flex;flex-wrap:wrap;gap:4px 10px;margin-top:10px;font-family:var(--display);font-weight:700;font-size:1.1rem}}
.g-az a{{text-decoration:none;color:var(--orange-ink)}}
.g-letter{{font-size:2rem;color:var(--orange-ink);margin:34px 0 6px;scroll-margin-top:170px}}
.g-term{{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:18px 20px;margin:12px 0;scroll-margin-top:170px}}
.g-term:target{{border-color:var(--orange);box-shadow:0 0 0 3px var(--orange-soft)}}
.g-term h3{{font-size:1.45rem;margin:0 0 6px;display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 12px}}
.g-term p{{margin:0 0 8px}}
.g-cat{{font-family:var(--body);font-weight:600;font-size:.75rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}}
.g-formula{{font-size:.95rem;background:var(--bg);border-left:3px solid var(--orange);padding:8px 12px;border-radius:4px}}
.g-formula span{{display:block;font-size:.72rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--orange-ink)}}
.g-rel{{font-size:.92rem;color:var(--muted)}}
.g-empty{{display:none;color:var(--muted);margin-top:24px}}
.gp{{background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--orange);border-radius:10px;padding:22px 24px;margin-top:48px;display:grid;gap:18px}}
.gp h2{{font-size:1.9rem;margin:4px 0 8px}}.gp ul{{padding-left:1.2em;margin:8px 0 0}}.gp li{{margin:4px 0}}
.gp .gratis-form iframe{{width:100%}}
.gp-hint{{background:var(--surface);border:1px dashed var(--orange);border-radius:8px;padding:12px 16px;margin:16px 0}}.gp-hint a{{font-weight:700}}
.g-cta{{margin-top:48px;background:var(--navy);color:var(--on-navy);border-radius:12px;padding:28px}}
.g-cta h2{{color:var(--on-navy);font-size:1.9rem;margin-bottom:8px}}
.g-cta p{{color:var(--on-navy-muted);margin:0 0 16px}}
.g-cta a.btn{{display:inline-block;background:var(--orange);color:#fff;text-decoration:none;font-weight:700;padding:11px 18px;border-radius:8px;margin:4px 8px 4px 0}}
.g-cta a.btn.ghost{{background:transparent;border:1px solid var(--on-navy-muted);color:var(--on-navy)}}
</style>
<!-- Privacy-friendly analytics by Plausible -->
<script async src="https://plausible.io/js/pa-BlTD1vB9gPIGbGxfx2cd7.js"></script>
<script>
  window.plausible=window.plausible||function(){{(plausible.q=plausible.q||[]).push(arguments)}},plausible.init=plausible.init||function(i){{plausible.o=i||{{}}}};
  plausible.init()
</script>
</head>
<body>
<header class="top">
  <div class="wrap subnav">
    <a class="logo" href="index.html"><svg class="logo-mark" aria-hidden="true" viewBox="0 0 64 64"><g transform="translate(0 -2)"><path d="M11.75 14 V47.5" stroke="currentColor" stroke-width="5.5" fill="none" stroke-linejoin="bevel"></path><path d="M13.5 16.75 H21 a6.75 6.75 0 0 1 0 13.5 H13.5" stroke="currentColor" stroke-width="5.5" fill="none" stroke-linejoin="bevel"></path><path d="M13.5 30.25 H22 a7.25 7.25 0 0 1 0 14.5 H13.5" stroke="currentColor" stroke-width="5.5" fill="none" stroke-linejoin="bevel"></path><path d="M37.75 47.5 V14 M53.25 14 V47.5" stroke="currentColor" stroke-width="5.5" fill="none" stroke-linejoin="bevel"></path><path d="M37.75 14 L45.5 37 L53.25 14" stroke="currentColor" stroke-width="5.5" fill="none" stroke-linejoin="bevel"></path></g><rect x="8" y="49" width="49" height="4.5" rx="1" fill="#E46F14"></rect></svg>Bestands-Manager<span>.com</span></a>
    <a class="back" href="index.html">Zur Startseite</a>
  </div>
</header>
<main class="wrap glossar">
<p class="eyebrow">Glossar</p>
<h1>Bestandsmanagement von A bis Z</h1>
<p class="g-lead">Die wichtigsten Begriffe rund um Lager, Bestand und Disposition – kurz und verständlich erklärt, mit Formeln zum Nachrechnen. Das Glossar wächst laufend.</p>
<p class="gp-hint"><b>Gratis:</b> Der Ladenhüter-Schnellcheck (Excel) zeigt in 15 Minuten, wie viel Geld in Ihren Ladenhütern steckt. <a href="#gratis">Zum Gratis-Paket</a></p>
<div class="g-tools">
  <input class="g-search" id="q" type="search" placeholder="Begriff suchen, z. B. Reichweite" aria-label="Glossar durchsuchen">
  <div class="g-chips" role="group" aria-label="Nach Thema filtern">
    <button type="button" data-cat="" aria-pressed="true">Alle</button>
    {''.join(f'<button type="button" data-cat="{c}" aria-pressed="false">{c}</button>' for c in cats)}
  </div>
  <nav class="g-az" aria-label="Alphabet">{''.join(f'<a href="#buchstabe-{l.lower()}">{l}</a>' for l in letters)}</nav>
</div>
{chr(10).join(body)}
<p class="g-empty" id="empty">Kein Begriff gefunden. Fehlt Ihnen etwas? Schreiben Sie an info@bestands-manager.com.</p>
{GRATIS}
<section class="g-cta">
  <h2>Wie viel Geld steckt in Ihrem Lager?</h2>
  <p>Wenden Sie die Begriffe direkt auf Ihre Zahlen an – kostenlos und ohne Anmeldung.</p>
  <a class="btn" href="rechner.html">Lagerkosten-Rechner</a><a class="btn ghost" href="index.html#check">Lager-Selbsttest</a>
</section>
<p class="small" style="margin-top:24px;color:var(--muted)">Stand: November 2026 · {len(T)} Begriffe · Alle Erklärungen sind eigene Texte von Bestands-Manager.com.</p>
</main>
<footer>
  <div class="wrap">
    <div><strong>Bestands-Manager.com</strong><br>Bernd Schäfer · Thomas-Mann-Straße 12 · 67574 Osthofen</div>
    <div><a href="https://www.linkedin.com/in/bernd-schaefer-bestandsmanager" target="_blank" rel="noopener">LinkedIn</a> · <a href="wissen/">Wissen</a> · <a href="glossar.html">Glossar</a> · <a href="impressum.html">Impressum</a> · <a href="datenschutz.html">Datenschutz</a> · <a href="nutzungsbedingungen.html">Nutzungsbedingungen</a></div>
  </div>
</footer>
<script>
(function(){{
  const q=document.getElementById('q'), terms=[...document.querySelectorAll('.g-term')], groups=[...document.querySelectorAll('.g-group')], btns=[...document.querySelectorAll('.g-chips button')], empty=document.getElementById('empty');
  let cat='';
  function apply(){{
    const s=q.value.trim().toLowerCase(); let n=0;
    terms.forEach(t=>{{const ok=(!cat||t.dataset.cat===cat)&&(!s||t.dataset.text.includes(s)); t.hidden=!ok; if(ok)n++;}});
    groups.forEach(g=>{{const vis=[...g.children].some(c=>!c.hidden); g.hidden=!vis; g.previousElementSibling.hidden=!vis;}});
    empty.style.display=n?'none':'block';
  }}
  q.addEventListener('input',apply);
  btns.forEach(b=>b.addEventListener('click',()=>{{cat=b.dataset.cat; btns.forEach(x=>x.setAttribute('aria-pressed',x===b)); apply();}}));
}})();
</script>
</body>
</html>
'''
import os
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','glossar.html'),'w',encoding='utf-8').write(page)
print(len(T),letters)
