# Government-partner pages for NUPRC, NMDPRA, NCDMB and OGFZA (Dec 2026), built like /nipc.
# Exec'd at the end of gen.py after nipc.py (reuses _bars, _cols, _stack, _steps, NIPC_CSS, CN_CSS, GATE_*,
# add_gate, COMPANY_GATE). Behind the company access code (21897662), noindex, not in the sitemap.
# Every figure is from a public source listed on the page; the participant matrices are the secretariat's assessment.
import re as _re

GOV_CSS = '''
  .gact{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}
  .gact a{display:flex;flex-direction:column;gap:8px;background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:10px;padding:16px 18px;text-decoration:none;color:var(--ink);transition:transform .2s}
  .gact a:hover{transform:translateY(-2px)}
  .gact .mono{font-size:10.5px;letter-spacing:.14em;color:var(--accent);text-transform:uppercase}
  .gact b{font-size:16px;line-height:1.35;font-family:Oswald,sans-serif;font-weight:500}
  .gact small{font-size:14px;color:var(--muted);line-height:1.5}
  .gcmp{width:100%;border-collapse:collapse;font-size:14.5px;min-width:620px}
  .gcmp th,.gcmp td{padding:12px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top;line-height:1.45}
  .gcmp thead th{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
  .gcmp td.y{color:var(--accent);font-weight:600}
  .gtimely{display:inline-block;background:var(--accent);color:#fff;font-size:11px;letter-spacing:.12em;padding:4px 10px;border-radius:4px;margin-bottom:10px}
</style>'''

_DOTS = {3: 'full', 2: 'half', 1: 'low', 0: 'none'}

def _gmatrix(serv, part):
    return ('<div class="kscroll"><table class="nmx"><thead><tr><th></th>' +
            ''.join(f'<th data-zh="{E(z)}">{E(e)}</th>' for e, z in serv) + '</tr></thead><tbody>' +
            ''.join(f'<tr><th data-zh="{E(pz)}">{E(pe)}</th>' + ''.join(f'<td><span class="dot {_DOTS[v]}"></span></td>' for v in vals) + '</tr>'
                    for pe, pz, vals in part) +
            '</tbody></table></div><p class="small nmxk"><span class="dot full"></span><span data-zh="核心">Core</span>'
            '<span class="dot half"></span><span data-zh="有用">Useful</span><span class="dot low"></span><span data-zh="偶尔">Occasional</span>'
            '<span class="dot none"></span><span data-zh="一般不适用">Rarely applies</span></p>')

def _groles(roles):
    return '<div class="nroles">' + ''.join(
        f'<article class="kcard reveal"><span class="mono rn" data-zh="{i:02d} · {E(kz)}">{i:02d} · {E(k)}</span><h3 data-zh="{E(tz)}">{E(t)}</h3><p data-zh="{E(bz)}">{E(b)}</p></article>'
        for i, (k, kz, t, tz, b, bz) in enumerate(roles, 1)) + '</div>'

def _gjourney(steps, lead_en, lead_zh):
    n = len(steps)
    return (f'<ol class="njour" style="grid-template-columns:repeat({n},minmax(0,1fr))">' + ''.join(
        f'<li class="{"on" if on else ""} reveal"><span class="n mono">{i:02d}</span><b data-zh="{E(tz)}">{E(t)}</b><small data-zh="{E(wz)}">{E(w)}</small>'
        + (f'<em class="mono" data-zh="{E(lead_zh)}">{E(lead_en)}</em>' if on else '') + '</li>'
        for i, (t, tz, w, wz, on) in enumerate(steps, 1)) + '</ol>')

def _gtl(items):
    return '<ol class="tl">' + ''.join(f'<li><span class="y" data-zh="{E(yz)}">{E(y)}</span><span class="t" data-zh="{E(z)}">{E(e)}</span></li>' for y, yz, e, z in items) + '</ol>'

def _ggal(items, link):
    return '<div class="ngal">' + ''.join(
        f'<figure class="reveal"><a href="{E(link)}" target="_blank" rel="noopener"><img src="{E(u)}" alt="{E(c)}" loading="lazy" referrerpolicy="no-referrer" onerror="this.closest(\'figure\').remove()"></a>'
        f'<figcaption><span class="mono" data-zh="{E(dz)}">{E(d)}</span><span data-zh="{E(cz)}">{E(c)}</span></figcaption></figure>'
        for u, d, dz, c, cz in items) + '</div>'

def _gact(items, link):
    return '<div class="gact">' + ''.join(
        f'<a class="reveal" href="{E(link)}" target="_blank" rel="noopener"><span class="mono" data-zh="{E(dz)}">{E(d)}</span><b data-zh="{E(tz)}">{E(t)}</b><small data-zh="{E(bz)}">{E(b)}</small></a>'
        for d, dz, t, tz, b, bz in items) + '</div>'

def _gcmp(head, rows):
    return ('<div class="kscroll"><table class="gcmp"><thead><tr>' + ''.join(f'<th data-zh="{E(z)}">{E(e)}</th>' for e, z in head) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join(f'<td class="{"y" if j == 1 else ""}" data-zh="{E(z)}">{E(e)}</td>' for j, (e, z) in enumerate(r)) + '</tr>' for r in rows) +
            '</tbody></table></div>')

def _gsrc(src):
    return '<ol class="nsrc">' + ''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a></li>' for t, u in src) + '</ol>'

def _gfacts(f):
    return '<dl class="facts">' + ''.join(f'<div class="fact"><dt data-zh="{E(lz)}">{E(le)}</dt><dd data-zh="{E(vz)}">{v}</dd></div>' for le, lz, v, vz in f) + '</dl>'

def _gcard(h, hz, svg, note, notez, wide=False):
    return f'<div class="kcard reveal"><h3 data-zh="{E(hz)}">{E(h)}</h3>{"<div class=kscroll>" + svg + "</div>" if wide else svg}<p class="small" data-zh="{E(notez)}">{E(note)}</p></div>'

def _sec(label, labelz, h2, h2z, inner, alt=False, intro=None):
    i = f'<p class="kl" style="max-width:780px;color:var(--muted);margin:0 0 22px" data-zh="{E(intro[1])}">{E(intro[0])}</p>' if intro else ''
    return (f'<section{" class=cnviz" if alt else ""}><div class="wrap"><span class="label mono" data-zh="{E(labelz)}">{E(label)}</span>'
            f'<h2 data-zh="{E(h2z)}">{E(h2)}</h2>{i}{inner}</div></section>\n')

def _build_gov(P):
    shell = open(os.path.join(OUT, 'akwa-ibom-state.html')).read()
    shell = shell.replace(GATE_HEAD.replace('%(slug)s', 'akwa-ibom-state'), '', 1)
    shell = shell.replace(GATE_BODY.replace('%(slug)s', 'akwa-ibom-state').replace('%(hash)s', COMPANY_GATE), '', 1)
    assert 'id="gate"' not in shell
    slug, name, abbr = P['slug'], P['name'], P['abbr']
    url = SITE + '/' + slug
    head_end = shell.index('</head>')
    head = shell[:head_end]
    head = _re.sub(r'<title>.*?</title>', f'<title>{E(name)} ({abbr}) · Government partner · RMAFC Oil &amp; Gas Investment Summit</title>', head, flags=_re.S)
    head = _re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(P["desc"])}">', head)
    head = _re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', head)
    head = _re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{E(P["og"])}">', head)
    head = _re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{E(P["desc"])}">', head)
    head = _re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', head)
    head = _re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{SITE}{P["hero"]}">', head)
    head = _re.sub(r'"@type": "GovernmentOrganization", "name": "[^"]*", "description": "[^"]*", "url": "[^"]*"',
                   f'"@type": "GovernmentOrganization", "name": "{name}", "description": "{E(P["desc"])}", "url": "{url}"', head)
    head = head.replace('</style>', CN_CSS.replace('</style>', '') + NIPC_CSS.replace('</style>', '') + GOV_CSS, 1)
    body = shell[head_end:]
    a = body.index('<div class="hero">'); b = body.index('<section class="consultants"')
    meet = (f'<a class="btn js-meet" href="mailto:{MAIL}?subject=Introduction%20request%3A%20{abbr}" data-co="{E(name)}" '
            f'data-co-zh="{E(P["zh"])}" data-kind="meeting" data-zh="申请对接{E(P["zhshort"])}">Request an introduction</a>')
    stat = lambda t, zt, le, lz: f'<div class="stat"><div class="v" data-t="{E(t)}" data-zt="{E(zt)}">&nbsp;</div><div class="l" data-zh="{E(lz)}">{E(le)}</div></div>'
    fallback = (f"this.replaceWith(Object.assign(document.createElement('b'),{{textContent:'{abbr}',"
                "style:'display:block;background:#0b5d3b;color:#fff;font:600 22px Oswald,sans-serif;letter-spacing:.06em;padding:10px 14px'}))")
    logo = (f'<img src="{E(P["logo"])}" alt="{E(name)} logo" style="height:56px;width:auto;display:block" referrerpolicy="no-referrer" onerror="{fallback}">'
            if P.get('logo') else f'<b style="display:block;background:#0b5d3b;color:#fff;font:600 22px Oswald,sans-serif;letter-spacing:.06em;padding:10px 14px">{abbr}</b>')
    syn = ''.join(f'<p class="nsyn" data-zh="{E(z)}">{E(e)}</p>' for e, z in P['syn'])
    mid = f'''<div class="hero">
  <div class="bg" style="background-image:url('{P["hero"]}')"></div>
  <div class="wrap">
    <div class="crumbs mono"><a href="/partners" data-zh="← 合作机构">← Institutions</a><span class="pos" data-zh="政府合作伙伴">Government partner</span></div>
    <div class="gov"><img src="/assets/coat-of-arms.png" alt="Coat of Arms of Nigeria"><div><b data-zh="尼日利亚总统府">The Presidency</b><span data-zh="收入调动、分配与财政委员会">Revenue Mobilisation Allocation and Fiscal Commission</span></div></div>
    <div style="display:inline-block;background:#fff;padding:10px 14px;border-radius:6px;margin:4px 0 16px">{logo}</div><br>
    <span class="tag mono state" data-zh="{E(P["tag"][1])}">{E(P["tag"][0])}</span>
    <h1>{E(name)}</h1>
    <div class="zhname">{E(P["zh"])}</div>
    <p class="lede" data-zh="{E(P["lede"][1])}">{E(P["lede"][0])}</p>
    <div class="actions">{meet}<a class="btn ghost" href="/register?category=investor&amp;utm_source={slug}-page&amp;utm_medium=web&amp;utm_campaign={slug}" data-zh="注册参加北京峰会">Register for Beijing</a></div>
  </div>
</div>

<div class="statsband"><div class="wrap">{''.join(stat(*s) for s in P['stats'])}</div></div>

<section><div class="wrap">
<span class="label mono" data-zh="综述">Synthesis</span>
<h2 data-zh="{E(P["synh"][1])}">{E(P["synh"][0])}</h2>
{syn}
{_groles(P["roles"])}
</div></section>
{P["body"]}
<section><div class="wrap">
<span class="label mono" data-zh="使用方式">Who uses what</span>
<h2 data-zh="各类峰会参与方如何利用{E(P["zhshort"])}">How each group of summit participants uses {abbr}</h2>
<p class="kl" style="max-width:780px;color:var(--muted);margin:0 0 22px" data-zh="峰会秘书处根据{E(P["zhshort"])}的法定职能和服务所作的评估。">The summit secretariat's assessment, based on {abbr}'s statutory functions and services.</p>
<div class="kcard">{_gmatrix(*P["matrix"])}</div>
</div></section>

<section class="cnviz"><div class="wrap where">
<div class="reveal"><span class="label mono" data-zh="与中国的合作">With China</span><h2 data-zh="{E(P["chinah"][1])}">{E(P["chinah"][0])}</h2>{_gtl(P["china"])}</div>
<div class="reveal"><span class="label mono" data-zh="机构概况">At a glance</span><h2 data-zh="机构概况">{E(P["glance"])}</h2>{_gfacts(P["facts"])}</div>
</div></section>

<section style="border-bottom:0"><div class="wrap">
<div class="cta reveal"><div><h2 data-zh="通过峰会对接{E(P["zhshort"])}">Meet {abbr} through the summit</h2><p data-zh="峰会秘书处负责为参会方转达与{E(P["zhshort"])}的对接请求。2027年3月23日至24日，北京中国大饭店。">The summit secretariat passes introduction requests to {abbr} for summit participants. March 23–24, 2027, China World Hotel, Beijing.</p></div>{meet}</div>
<h3 class="mono" style="font-size:12px;letter-spacing:.14em;color:var(--muted);margin:34px 0 12px" data-zh="来源">SOURCES</h3>
{_gsrc(P["sources"])}
<nav class="pager"><a href="/partners"><small class="mono" data-zh="← 合作机构">← Institutions</small><span data-zh="合作机构与峰会顾问">Partners and institutions</span></a><a class="all mono" href="/exhibitors-showcase" data-zh="企业展示">Company showcase</a><a class="nx" href="/opportunities"><small class="mono" data-zh="投资机会 →">Opportunities →</small><span data-zh="全部投资机会">All investment opportunities</span></a></nav>
<p class="note" data-zh="本页由峰会秘书处根据公开来源编制，并非{E(P["zhshort"])}官方出版物。相关要求、费用及资格以{E(P["zhshort"])}公布为准。投资者应自行开展尽职调查。">This page was compiled by the summit secretariat from the public sources listed above. It is not an official {abbr} publication; {abbr}'s own published requirements, fees and eligibility rules apply. Investors should carry out their own due diligence.</p>
</div></section>

'''
    body = body[:a] + mid + body[b:]
    out = head + body
    out = out.replace("'akwa-ibom-state'", f"'{slug}'").replace('utm_campaign=akwa-ibom-state', f'utm_campaign={slug}')
    out = add_gate(out, slug, COMPANY_GATE)
    open(os.path.join(OUT, slug + '.html'), 'w').write(out)
    print('   ', slug, len(out))

exec(open(os.path.join(HERE, 'govdata.py')).read())
for _P in GOV_PAGES:
    _build_gov(_P)
