import re, json, os, shutil, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from refs import REFS
SRC = os.path.join(os.path.dirname(__file__), '..', 'src', 'source.html')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..')
h = open(SRC).read()

ROUTES = {
 'structure':'methode','usage':'utiliser','couleur':'couleur','typo':'typographie','espace':'espacement',
 'forme':'rayon-ombre','motion':'motion','icones':'icones','boutons':'composants/bouton','chips':'composants/chip-stat',
 'nav':'composants/nav-pill','cartes':'composants/cartes','hero':'patterns/hero','etapes':'patterns/road-steps',
 'echelle':'patterns/echelle','bento':'patterns/bento','carwipe':'patterns/car-wipe','muse':'patterns/titres-images','planner':'patterns/planner',
 'generateur':'outils/generateur','copywriter':'outils/copywriter','exports':'outils/exports','strategie':'strategie',
 'voix':'voix','logo':'logo','photo':'photo','ab':'suivi/ab','ouvert':'suivi/a-confirmer'}
url = lambda i: '/' + ROUTES[i]

# --- cut pieces
first = h.index('<section class="s"')
wrap_open = h.index('<div class="wrap">')
head_shell = h[:wrap_open]            # head, top, side, main, hero
home_intro = h[wrap_open:first]       # wrap open + intro + need tiles
end = h.rindex('</section>') + len('</section>')
tail = h[end:]                        # </div></main> toast, search, script
secs = re.findall(r'<section class="s" id="([^"]+)">(.*?)</section>', h[first:end], flags=re.S)
order = [s[0] for s in secs]
body = dict(secs)

# sidebar info
side = re.search(r'<nav>(.*?)</nav>', h, flags=re.S).group(1)
groups = re.findall(r'<div class="grp"><span class="mono">(.*?)</span>(.*?)</div>', side, flags=re.S)
info = {}
for g, links in groups:
    for hid, num, name in re.findall(r'href="#([^"]+)"><span>(\d+)</span>(.*?)</a>', links):
        info[hid] = dict(g=g, num=num, name=name)

def slug(t):
    t = unicodedata.normalize('NFD', re.sub(r'<[^>]+>', '', t)).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:40]

def strip(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).replace('&nbsp;', ' ').replace('&amp;', '&').strip()

# add h3 ids + build search index
IDX = [{'t': 'Accueil', 's': '00 · Accueil', 'u': '/'}]
for sid in order:
    b = body[sid]; used = set()
    def addid(m):
        if 'id=' in m.group(1): return m.group(0)
        s = slug(m.group(2)) or 'x'
        while s in used: s += '-2'
        used.add(s)
        return f'<h3 id="{s}"{m.group(1)}>{m.group(2)}</h3>'
    b = re.sub(r'<h3([^>]*)>(.*?)</h3>', addid, b, flags=re.S)
    body[sid] = b
    lab = f"{info[sid]['num']} · {strip(info[sid]['name'])}"
    h2 = re.search(r'<h2>(.*?)</h2>', b, flags=re.S)
    IDX.append({'t': strip(info[sid]['name']) + ' — ' + strip(h2.group(1)) if h2 else strip(info[sid]['name']), 's': lab, 'u': url(sid)})
    for hid, t in re.findall(r'<h3 id="([^"]+)"[^>]*>(.*?)</h3>', b, flags=re.S):
        IDX.append({'t': strip(t), 's': lab, 'u': url(sid) + '#' + hid})
    for t in re.findall(r'class="tspec".*?<code>(.*?)</code>', b, flags=re.S):
        IDX.append({'t': 'Type · ' + strip(t), 's': lab, 'u': url(sid)})
for c in ['Piste', 'Asphalte', 'Rouge départ', 'Glow', 'Bleu permis', 'Gris texte', 'Rouge texte']:
    IDX.append({'t': 'Couleur · ' + c, 's': '03 · Couleur', 'u': '/couleur'})
for sid, cards in REFS.items():
    for c in cards:
        IDX.append({'t': 'Référence · ' + c[0], 's': f"{info[sid]['num']} · {strip(info[sid]['name'])}", 'u': url(sid) + '#refs'})

# reference cards
def refblock(sid):
    if sid not in REFS: return ''
    out = '<div class="refs" id="refs"><div class="refh"><span class="mono">Références</span><p>Ce qu\'on a regardé, ce qu\'on en a pris, et pourquoi.</p></div>'
    for brand, imgs, fait, prend, why, srcs in REFS[sid]:
        shots = ''.join(f'<img src="/img/ref/{i}.jpg" alt="{brand}" loading="lazy" class="{"m" if (i.startswith("IMG_") or i.endswith("-m") or i.startswith("abnb")) else "d"}">' for i in imgs)
        out += (f'<figure class="ref"><div class="rshots">{shots}</div><figcaption><b class="rb">{brand}</b>'
                f'<dl><dt>Ce qu\'ils font</dt><dd>{fait}</dd><dt>Ce qu\'on prend</dt><dd>{prend}</dd><dt>Pourquoi</dt><dd>{why}</dd></dl>'
                f'<small>{srcs}</small></figcaption></figure>')
    return out + '</div>'

def place_refs(sid, b):
    r = refblock(sid)
    if not r: return b
    lv = re.search(r'<div class="live">.*?</iframe></div>', b, flags=re.S)
    if lv: return b[:lv.end()] + r + b[lv.end():]
    m = re.search(r'</h2>\s*(<p[^>]*>.*?</p>)?', b, flags=re.S)
    return b[:m.end()] + r + b[m.end():]

# path rewrite for nested pages
def abs_paths(t):
    t = re.sub(r'''(["'(])(img|assets|exports)/''', r'\1/\2/', t)
    t = t.replace('`exports/', '`/exports/')
    return t

def fix_links(t):
    def rep(m):
        i = m.group(1)
        if i == 'start': return 'href="/"'
        if i in ROUTES: return f'href="{url(i)}"'
        return m.group(0)
    return re.sub(r'href="#([^"]+)"', rep, t)

CSS = '''
.crumb{font:500 13px 'Inter Tight';color:var(--mut);margin:0 0 18px;display:flex;gap:8px;flex-wrap:wrap}
.crumb a{color:var(--mut);text-decoration:none}.crumb a:hover{color:var(--ink)}
.page .wrap{padding-top:28px}.page section.s{padding-top:8px;margin-top:0;border-top:0}
.pn{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:64px 0 24px}
.pn a{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:4px;min-width:0}
.pn a small{font:500 13px 'Inter Tight';color:var(--mut)}
.pn a b{font:600 16px 'Inter Tight';overflow:hidden;text-overflow:ellipsis}
.pn a.nx{text-align:right;grid-column:2}.pn a:hover{border-color:var(--ink)}
.refs{margin:28px 0 8px;display:grid;gap:14px}
.refh .mono{display:block;font:600 18px 'Inter Tight';letter-spacing:0;text-transform:none;color:var(--ink)}.refh p{color:var(--mut);font-size:14px;margin-top:4px}
.ref{margin:0;background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;display:grid}
.rshots{display:flex;gap:8px;overflow-x:auto;padding:12px;background:#ECEAE5;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch}
.rshots img{height:300px;width:auto;max-width:none;flex:0 0 auto;border-radius:12px;box-shadow:0 2px 10px rgba(0,0,0,.08);scroll-snap-align:start;background:#fff}
.rshots img.d{height:200px;align-self:center}
.ref figcaption{padding:16px 18px 18px}
.rb{font:700 17px 'Inter Tight';display:block;margin-bottom:8px}
.ref dl{display:grid;gap:2px;margin:0}
.ref dt{font:600 13px 'Inter Tight';color:var(--mut);margin-top:10px}
.ref dt:nth-of-type(2){color:#C42A10}
.ref dd{margin:0;font-size:15px;line-height:1.5}
.ref small{display:block;margin-top:12px;font:500 11px 'JetBrains Mono';color:var(--mut)}
@media(min-width:1100px){.ref{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr)}.rshots{align-items:center;padding:16px}.rshots img{height:340px}.rshots img.d{height:220px}}
.ov{display:grid;gap:28px;margin-top:40px}
.ovg>.mono{display:block;margin-bottom:10px;font:600 14px 'Inter Tight';letter-spacing:0;text-transform:none;color:var(--mut)}
.ovc{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}
.ovc a{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:4px}
.ovc a:hover{border-color:var(--ink)}
.ovc a small{font:500 12px 'JetBrains Mono';color:var(--mut)}
.ovc a b{font:600 16px 'Inter Tight'}.ovc a span{font-size:13.5px;color:var(--mut);line-height:1.4}
'''

def shell(title, active, label, is_home):
    s = head_shell
    s = s.replace('</style>', CSS + '</style>', 1)
    s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', s, count=1, flags=re.S)
    if not is_home:
        s = re.sub(r'<div class="hwrap" id="start">.*?</svg>\s*</div>', '', s, count=1, flags=re.S)
        s = s.replace('<body', '<body class="page"', 1)
    s = s.replace('<div class="cur" id="cur">Accueil</div>', f'<div class="cur" id="cur">{label}</div>')
    s = fix_links(s)
    if active:
        s = s.replace(f'class="l" href="{active}"', f'class="l on" aria-current="page" href="{active}"')
    return abs_paths(s)

def script(label):
    t = tail
    t = t.replace('<script>', '<script>\nconst $$=document.getElementById.bind(document),$=i=>$$(i)||document.createElement("div");\nconst IDX=' + json.dumps(IDX, ensure_ascii=False) + ';\n', 1)
    js_start = t.index('<script>')
    js = t[js_start:]
    js = js.replace('document.getElementById(', '$(')
    js = js.replace('const $$=$.bind(document)', 'const $$=document.getElementById.bind(document)')
    js = js.replace('(function(){const p=[];', 'if(document.querySelector(".hero"))(function(){const p=[];', 1)
    gi, mi = js.index('// generator'), js.index('// motion demo')
    js = js[:gi] + 'if($$("gcv")){' + js[gi:mi] + '}\n' + js[mi:]
    js = re.sub(r"const links=\[\.\.\.side\.querySelectorAll\('a\.l'\)\],io=.*?\n", '', js)
    js = js.replace("document.querySelectorAll('section.s,#start').forEach(s=>io.observe(s));", '')
    js = js.replace("let n='Accueil';", f"let n={json.dumps(label)};")
    js = re.sub(r"const IDX=\[\];secs\.forEach.*?\n", '', js)
    js = js.replace("function go(i){const r=res[i];if(!r)return;closeS();r.el.scrollIntoView({block:'start'});const d=r.el.closest('details');if(d)d.open=true}",
        "function go(i){const r=res[i];if(!r)return;closeS();const [p,a]=r.u.split('#');if(p===location.pathname.replace(/\\/$/,'')||(p==='/'&&location.pathname==='/')){if(a){const e=$$(a);if(e){e.scrollIntoView({block:'start'});const d=e.closest('details');if(d)d.open=true}}else scrollTo(0,0)}else location.href=r.u}")
    js = js.replace("res=IDX.filter(i=>(i.t+' '+i.s)", "res=IDX.filter(i=>(i.t+' '+i.s)")
    return abs_paths(t[:js_start] + js)

def pn(i):
    o = ''
    if i > 0:
        p = order[i-1]; o += f'<a class="pv" href="{url(p)}"><small>← {info[p]["num"]} · Précédent</small><b>{info[p]["name"]}</b></a>'
    else:
        o += '<a class="pv" href="/"><small>← Accueil</small><b>Vue d\'ensemble</b></a>'
    if i < len(order)-1:
        n = order[i+1]; o += f'<a class="nx" href="{url(n)}"><small>{info[n]["num"]} · Suivant →</small><b>{info[n]["name"]}</b></a>'
    return f'<nav class="pn" aria-label="Pages">{o}</nav>'

if os.path.exists(OUT):
    for f in os.listdir(OUT):
        p = os.path.join(OUT, f)
        if f.endswith('.html') or f in ('composants', 'patterns', 'outils', 'suivi'):
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(OUT, exist_ok=True)

# home
ov = '<div class="ov">'
for g, links in groups:
    ids = re.findall(r'href="#([^"]+)"', links)
    ids = [i for i in ids if i in ROUTES]
    if not ids: continue
    ov += f'<div class="ovg"><span class="mono">{g}</span><div class="ovc">'
    for i in ids:
        h2 = strip(re.search(r'<h2>(.*?)</h2>', body[i], flags=re.S).group(1))
        ov += f'<a href="{url(i)}"><small>{info[i]["num"]}</small><b>{info[i]["name"]}</b><span>{h2}</span></a>'
    ov += '</div></div>'
ov += '</div>'
home = shell('Accéléré · Brand Hub & design system', '/', 'Accueil', True) + abs_paths(fix_links(home_intro)) + ov + script('Accueil')
open(os.path.join(OUT, 'index.html'), 'w').write(home)

for i, sid in enumerate(order):
    nm = strip(info[sid]['name']); lab = f"{info[sid]['num']} · {nm}"
    b = place_refs(sid, body[sid])
    crumb = f'<div class="crumb"><a href="/">Accueil</a><span>/</span><span>{info[sid]["g"]}</span></div>'
    page = shell(f'{nm} · Accéléré Brand Hub', url(sid), lab, False) + '<div class="wrap">' + crumb + f'<section class="s" id="{sid}">' + abs_paths(fix_links(b)) + '</section>' + pn(i) + script(lab)
    path = os.path.join(OUT, ROUTES[sid] + '.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(page)
print('pages', len(order) + 1, 'idx', len(IDX))
