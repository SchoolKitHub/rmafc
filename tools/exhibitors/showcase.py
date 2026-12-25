# Overview page for the 15-company showcase. Executed from gen.py (shares its globals).
head = TPL[:TPL.index('</style>')]
hdr = TPL[TPL.index('<body>'):TPL.index('<div class="hero">')]
foot = TPL[TPL.index('<section class="consultants"'):]
n_ex = sum(1 for c in ALL if RICH[c['slug']]['status'] in ('exhibitor', 'sponsor'))
n_ft = sum(1 for c in ALL if RICH[c['slug']]['status'] == 'featured')

css = r"""
  .shero{position:relative;overflow:hidden;background:#0b1526;color:#f2f4f1;padding:64px 0 0}
  .shero video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.35}
  .shero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,21,38,.55),#0b1526 92%)}
  .shero .wrap{position:relative;z-index:1}
  .shero h1{font-size:clamp(36px,6vw,72px);max-width:18ch}
  .shero p.lede{max-width:66ch;color:#d7dde7;font-size:19px;margin:20px 0 34px}
  .counters{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid #2a3852;margin-top:20px}
  .counters .stat{padding:26px 22px 30px;border-left:1px solid #2a3852}
  .counters .stat:first-child{border-left:0;padding-left:0}
  .filters{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 26px}
  .chip{border:1px solid var(--line);background:var(--surface);color:var(--ink);font:500 12px 'IBM Plex Mono',monospace;letter-spacing:.08em;text-transform:uppercase;padding:9px 14px;cursor:pointer}
  .chip.on{background:var(--ink);color:var(--bg);border-color:var(--ink)}
  .chip .ct{opacity:.6;margin-left:6px}
  .cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}
  .card{display:flex;flex-direction:column;background:var(--surface);border:1px solid var(--line);text-decoration:none;color:var(--ink);transition:transform .25s ease,box-shadow .25s ease,border-color .25s}
  .card:hover{transform:translateY(-4px);box-shadow:0 14px 30px rgba(10,20,40,.14);border-color:var(--accent)}
  .card .im{position:relative;aspect-ratio:16/10;overflow:hidden;background:#162238}
  .card .im img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .6s ease}
  .card:hover .im img{transform:scale(1.06)}
  .card .no{position:absolute;left:0;top:0;background:#0b1526;color:#fff;font:600 13px 'IBM Plex Mono',monospace;padding:7px 10px}
  .card .badge{position:absolute;right:10px;top:10px;font:600 10px 'IBM Plex Mono',monospace;letter-spacing:.1em;text-transform:uppercase;padding:5px 8px}
  .badge.exhibitor{background:#0d7a4f;color:#fff}
  .badge.sponsor{background:#8a6a1c;color:#fff}
  .badge.featured{background:#c99a3b;color:#1a1306}
  .card .bd{padding:18px 18px 20px;display:flex;flex-direction:column;gap:6px;flex:1}
  .card h3{font-size:21px}
  .card .zh{color:var(--muted);font-size:14px}
  .card .k{color:var(--accent);margin-top:4px}
  .card .fig{font-size:15.5px;line-height:1.4;margin-top:6px}
  .card .go{margin-top:auto;padding-top:12px;font:600 12px 'IBM Plex Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--accent)}
  .card.hide{display:none}
  .mapgrid{display:grid;grid-template-columns:1.9fr 1fr;gap:40px;align-items:start}
  ol.legend{columns:2;column-gap:24px;list-style:none;padding:0;margin:0}
  ol.legend li{break-inside:avoid;display:flex;gap:10px;align-items:baseline;padding:5px 0;font-size:15px}
  ol.legend li a{color:var(--ink);text-decoration:none}
  ol.legend li a:hover{color:var(--accent)}
  ol.legend b{flex:none;width:22px;height:22px;border-radius:50%;background:var(--red);color:#fff;font:700 11px/22px 'IBM Plex Mono',monospace;text-align:center}
  ol.legend b.ft{background:#c99a3b;color:#1a1306}
  .map .pin.ft circle.p{fill:#c99a3b}
  .map .pin.ft circle.r{stroke:#c99a3b}
  .map .pin.ft text{fill:#1a1306}
  .matrix{width:100%;border-collapse:collapse;background:var(--surface);border:1px solid var(--line)}
  .matrix th,.matrix td{padding:11px 12px;border-bottom:1px solid var(--line);text-align:center;font-size:15px}
  .matrix th{font:500 11px 'IBM Plex Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);vertical-align:bottom}
  .matrix td:first-child,.matrix th:first-child{text-align:left}
  .matrix td:first-child a{color:var(--ink);text-decoration:none;font-weight:600}
  .matrix .dot{display:inline-block;width:14px;height:14px;border-radius:50%;background:var(--accent);transform:scale(0);transition:transform .4s cubic-bezier(.3,1.6,.5,1)}
  .matrix.in .dot{transform:scale(1)}
  .matrix .sm{font:500 10px 'IBM Plex Mono',monospace;letter-spacing:.08em;text-transform:uppercase;padding:3px 6px;margin-left:8px;vertical-align:middle}
  .matrix tr.sum td{font-family:Oswald,sans-serif;font-size:20px;color:var(--accent);border-bottom:0}
  .tablewrap{overflow-x:auto}
  .present{display:flex;gap:12px;flex-wrap:wrap}
  @media (max-width:860px){.counters{grid-template-columns:1fr 1fr}.counters .stat{border-left:0;border-top:1px solid #2a3852;padding:18px 0}.mapgrid{grid-template-columns:1fr}ol.legend{columns:1}}
"""

cards = ''
used = set()
for i, c in enumerate(ALL):
    R = RICH[c['slug']]; st = STATUS[R['status']]
    opts = [u for u, a, z in IMAGES[c['slug']]]
    im = next((u for u in opts if u not in used), opts[0]); used.add(im)
    cards += (f'<a class="card reveal" href="/{c["slug"]}" data-status="{R["status"]}" data-seg="{" ".join(CHAIN[c["slug"]])}">'
              f'<div class="im"><img src="{E(im)}" alt="" loading="lazy"><span class="no">{i+1:02d}</span>'
              f'<span class="badge {R["status"]}" data-zh="{st[1]}">{st[0]}</span></div>'
              f'<div class="bd"><h3>{E(c["name"])}</h3><div class="zh">{E(c["zh"])}</div>'
              f'<div class="k mono" data-zh="{E(c["kicker"][1])}">{E(c["kicker"][0])}</div>'
              f'<div class="fig" data-zh="{E(R["card"][1])}">{E(R["card"][0])}</div>'
              f'<span class="go" data-zh="查看详情 →">View profile →</span></div></a>')

def cnt(pred): return sum(1 for c in ALL if pred(c))
chips = (f'<button class="chip on" data-f="all" type="button"><span data-zh="全部">All</span><span class="ct">{len(ALL)}</span></button>'
         f'<button class="chip" data-f="status:exhibitor" type="button"><span data-zh="参展企业及赞助商">Exhibitors and sponsors</span><span class="ct">{n_ex}</span></button>'
         f'<button class="chip" data-f="status:featured" type="button"><span data-zh="重点投资机会">Featured opportunities</span><span class="ct">{n_ft}</span></button>')
for k, e, z in STAGES:
    chips += f'<button class="chip" data-f="seg:{k}" type="button"><span data-zh="{z}">{e}</span><span class="ct">{cnt(lambda c: k in CHAIN[c["slug"]])}</span></button>'

# all-pins map (first location of each company, numbered by showcase order)
pins = []
for i, c in enumerate(ALL):
    R = RICH[c['slug']]
    for la, lo, *_r in R.get('locs', []):
        if la > 7.8:  # outside the southern window (e.g. Abuja offices)
            continue
        pins.append((la, lo, i + 1, R['status']))
svg = map_svg([(la, lo, num) for la, lo, num, s in pins], 'Company locations in southern Nigeria', r=5.2,
              cls={num: 'ft' for la, lo, num, s in pins if s == 'featured'})
legend = ''.join(f'<li><b class="{"ft" if RICH[c["slug"]]["status"]=="featured" else ""}">{i+1}</b><a href="/{c["slug"]}">{E(c["name"])}</a></li>' for i, c in enumerate(ALL))

rows = ''
for i, c in enumerate(ALL):
    R = RICH[c['slug']]; st = STATUS[R['status']]
    rows += (f'<tr><td><a href="/{c["slug"]}">{E(c["name"])}</a><span class="sm badge {R["status"]}" data-zh="{st[1]}">{st[0]}</span></td>' +
             ''.join(f'<td>{"<span class=dot></span>" if k in CHAIN[c["slug"]] else ""}</td>' for k, e, z in STAGES) + '</tr>')
rows += '<tr class="sum"><td class="mono" style="font-size:11px;color:var(--muted);font-family:IBM Plex Mono,monospace" data-zh="企业数量">Companies</td>' + ''.join(f'<td>{cnt(lambda c: k in CHAIN[c["slug"]])}</td>' for k, e, z in STAGES) + '</tr>'
ths = ''.join(f'<th data-zh="{z}">{e}</th>' for k, e, z in STAGES)

first = ALL[0]['slug']
body = f"""
<div class="shero">
  <video autoplay muted loop playsinline poster="/assets/photo-hero-fpso.jpg"><source src="/assets/hero.mp4" type="video/mp4"></video>
  <div class="wrap">
    <div class="gov"><img src="/assets/coat-of-arms.png" alt="Coat of Arms of Nigeria"><div><b data-zh="尼日利亚总统府">The Presidency</b><span data-zh="收入调动、分配与财政委员会">Revenue Mobilisation Allocation and Fiscal Commission</span></div></div>
    <span class="tag mono" data-zh="企业展示 · 北京 2027">Company showcase · Beijing 2027</span>
    <h1 data-zh="尼日利亚油气：十五家企业">Nigerian oil and gas: fifteen companies</h1>
    <p class="lede" data-zh="参展企业及重点投资机会，覆盖上游、天然气与中游、炼化、电力和油田服务，面向2027年3月23日至24日在北京举行的RMAFC石油天然气投资峰会。">Exhibitors and featured investment opportunities across upstream, gas and midstream, refining, power and oilfield services, ahead of the RMAFC Oil &amp; Gas Investment Summit in Beijing on March 23–24, 2027.</p>
    <div class="present"><a class="btn" href="/{first}" data-zh="开始浏览 →">Start the walkthrough →</a><a class="btn ghost" style="color:#f2f4f1" href="#map" data-zh="查看地图">See the map</a></div>
    <div class="counters">
      {stat_html(dict(n=len(ALL)), 'Companies', '家企业')}
      {stat_html(dict(n=n_ex), 'Exhibitors and sponsors', '参展企业及赞助商')}
      {stat_html(dict(n=n_ft), 'Featured opportunities', '重点投资机会')}
      {stat_html(dict(n=len(STAGES)), 'Value-chain segments', '价值链环节')}
    </div>
  </div>
</div>

<section>
  <div class="wrap">
    <span class="label mono" data-zh="企业">Companies</span>
    <h2 data-zh="参展企业与重点投资机会">Exhibitors and featured opportunities</h2>
    <div class="filters">{chips}</div>
    <div class="cards">{cards}</div>
    <p class="note" data-zh="“参展企业”指已向峰会登记或确认参会的企业。“重点投资机会”根据公开资料编制，仅供演示之用，相关企业尚未确认参会。">“Exhibitor” means the company has registered with the summit or confirmed participation. “Featured opportunity” pages were prepared from public sources for presentation; those companies have not confirmed participation.</p>
  </div>
</section>

<section id="map">
  <div class="wrap mapgrid">
    <div class="reveal"><span class="label mono" data-zh="位置">Where</span><h2 data-zh="尼日利亚南部的项目与资产">Projects and assets in southern Nigeria</h2>
      <div class="map">{svg}</div>
      <p class="small" style="margin-top:10px" data-zh="位置为大致示意。红色：参展企业；金色：重点投资机会。">Approximate locations. Red: exhibitors; gold: featured opportunities.</p></div>
    <div class="reveal" style="padding-top:60px"><ol class="legend">{legend}</ol></div>
  </div>
</section>

<section style="border-bottom:0">
  <div class="wrap">
    <span class="label mono" data-zh="价值链">Value chain</span>
    <h2 data-zh="各企业在价值链中的位置">Where each company sits in the value chain</h2>
    <div class="tablewrap"><table class="matrix" id="matrix"><thead><tr><th data-zh="企业">Company</th>{ths}</tr></thead><tbody>{rows}</tbody></table></div>
    <p class="note" data-zh="本页信息仅供参考，不构成RMAFC对任何企业或项目的认可或背书。投资者应自行开展尽职调查。">Information on these pages is for information only and is not an endorsement of any company or project by RMAFC. Investors should carry out their own due diligence.</p>
  </div>
</section>
"""

extra_js = r"""
var chipsEl=document.querySelectorAll('.chip');
chipsEl.forEach(function(b){b.addEventListener('click',function(){
  chipsEl.forEach(function(x){x.classList.remove('on');});b.classList.add('on');
  var f=b.getAttribute('data-f'),k=f.split(':');
  document.querySelectorAll('.card').forEach(function(c){
    var show=f==='all'||(k[0]==='status'&&(c.getAttribute('data-status')===k[1]||(k[1]==='exhibitor'&&c.getAttribute('data-status')==='sponsor')))||(k[0]==='seg'&&(' '+c.getAttribute('data-seg')+' ').indexOf(' '+k[1]+' ')>-1);
    c.classList.toggle('hide',!show);if(show)c.classList.add('in');
  });
});});
var mx=document.getElementById('matrix');
if('IntersectionObserver' in window){var mo=new IntersectionObserver(function(es){if(es[0].isIntersecting){mx.classList.add('in');mo.disconnect();}},{threshold:.2});mo.observe(mx);}else mx.classList.add('in');
"""

shead = (head.replace('{{NAME}} · {{STATUS_EN}} · RMAFC Oil &amp; Gas Investment Summit', 'Company showcase · RMAFC Oil &amp; Gas Investment Summit')
         .replace('{{NAME}}', 'Company showcase').replace('{{DESC}}', 'Fifteen Nigerian oil and gas companies: exhibitors and featured investment opportunities for the RMAFC Oil &amp; Gas Investment Summit, Beijing, March 23–24, 2027.')
         .replace('{{URL}}', f'{SITE}/{SHOW}').replace('{{OGIMG}}', SITE + '/assets/og-summit-2027-mar.jpg')
         .replace('{{JSONLD}}', json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "name": "Company showcase", "url": f"{SITE}/{SHOW}"})))
out = shead + css + '</style>\n</head>\n' + hdr.replace('{{SLUG}}', SHOW) + body + foot.replace('{{SCRIPT}}', FX + extra_js).replace('{{SLUG}}', SHOW)
# Access-code overlay on the listing (code held only as a SHA-256 hash).
out = add_gate(out, SHOW, '9dcdcf238c14a50071b6d96691f75eac61a8a7882ee16443aba41b5916014c65')
assert '{{' not in out, out[out.index('{{'):out.index('{{') + 40]
open(os.path.join(OUT, SHOW + '.html'), 'w').write(out)
print('showcase', len(out))
