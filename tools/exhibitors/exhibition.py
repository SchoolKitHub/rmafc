# Exhibition floor and booth page (/exhibition). Executed from gen.py (shares its globals).
EX = 'exhibition'
head = TPL[:TPL.index('</style>')]
hdr = TPL[TPL.index('<body>'):TPL.index('<div class="hero">')]
foot = TPL[TPL.index('<footer>'):]

css = r"""
  .xhero{position:relative;overflow:hidden;background:#0b1526;color:#f2f4f1;padding:56px 0 48px}
  .xhero .bg{position:absolute;inset:0;background:url('/assets/exhibition/booth-render.jpg') center/cover;opacity:.35}
  .xhero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0b1526 35%,rgba(11,21,38,.5))}
  .xhero .wrap{position:relative;z-index:1}
  .xhero h1{font-size:clamp(36px,6vw,68px);max-width:16ch}
  .xhero p.lede{max-width:62ch;color:#d7dde7;font-size:19px;margin:18px 0 28px}
  .plan{background:#fff;border:1px solid var(--line);padding:12px;cursor:zoom-in}
  .plan img{display:block;width:100%;height:auto}
  .keys{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:18px}
  .key{display:flex;gap:12px;align-items:flex-start;background:var(--surface);border:1px solid var(--line);padding:14px 16px}
  .key i{flex:none;width:22px;height:22px;border:1px solid #333;margin-top:2px}
  .key b{display:block;font-size:16px;margin-bottom:3px}
  .key span{color:var(--muted);font-size:14.5px;line-height:1.45}
  .boothgrid{display:grid;grid-template-columns:1.25fr 1fr;gap:40px;align-items:start}
  .boothgrid figure{margin:0;cursor:zoom-in}
  .boothgrid figure img{display:block;width:100%;height:auto;border:1px solid var(--line)}
  .spec{list-style:none;margin:0;padding:0;border-top:2px solid var(--ink)}
  .spec li{display:grid;grid-template-columns:150px 1fr;gap:14px;padding:12px 0;border-bottom:1px solid var(--line);font-size:15.5px;line-height:1.45}
  .spec li b{font:500 11px 'IBM Plex Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);padding-top:3px}
  .rows{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
  .rows span{font:600 12px 'IBM Plex Mono',monospace;padding:6px 8px;border:1px solid #b8a800;background:#f1ea3a;color:#1a1306}
  .rows span.t{background:#3d8fcf;border-color:#2a6a9c;color:#fff}
  @media (max-width:860px){.keys{grid-template-columns:1fr}.boothgrid{grid-template-columns:1fr;gap:26px}.spec li{grid-template-columns:1fr;gap:2px}}
"""

A = [f'A{i:02d}' for i in range(1, 14)]
B = ['B01', 'B02', 'B03', 'B05', 'B06', 'B09', 'B10', 'B11', 'B12', 'B13']
T = [f'T{i:02d}' for i in range(1, 7)]
chips = ''.join(f'<span>{x}</span>' for x in A + B) + ''.join(f'<span class="t">{x}</span>' for x in T)
spec = [('Dimensions', '尺寸', '2 m wide × 2 m deep × 2.5 m high', '宽2米 × 深2米 × 高2.5米'),
        ('Information counter', '咨询前台', '2 m × 0.75 m high, with your company logo, and 2 chairs', '2米 × 高0.75米，带企业标志，含2把椅子'),
        ('Fascia board', '楣板', '2 m × 0.3 m, KT board, 3 pieces', '2米 × 0.3米，KT板，共3块'),
        ('Backdrop panel', '背板广告', '2 m × 2.5 m printed advertising panel, KT board', '2米 × 2.5米广告背板，KT板'),
        ('Structure', '结构材料', '40 mm square aluminium profiles', '40毫米方形铝型材'),
        ('Light and power', '电力照明', '2 spotlights and one 500 W / 220 V power socket', '2只射灯，1个500瓦/220伏电源插座')]
specli = ''.join(f'<li><b data-zh="{E(lz)}">{E(le)}</b><span data-zh="{E(vz)}">{E(ve)}</span></li>' for le, lz, ve, vz in spec)
subj = urllib.parse.quote('Booth enquiry')
body_mail = urllib.parse.quote('We would like to reserve a booth at the RMAFC Oil & Gas Investment Summit, China World Hotel, Beijing.\n\nCompany:\nContact name:\nPhone:\nPreferred booth (e.g. A05 or T02):\n')
mailto = f'mailto:{MAIL}?subject={subj}&amp;body={body_mail}'

body = f"""
<div class="xhero">
  <div class="bg"></div>
  <div class="wrap">
    <div class="gov"><img src="/assets/coat-of-arms.png" alt="Coat of Arms of Nigeria"><div><b data-zh="尼日利亚总统府">The Presidency</b><span data-zh="收入调动、分配与财政委员会">Revenue Mobilisation Allocation and Fiscal Commission</span></div></div>
    <span class="tag mono" data-zh="展览 · 北京中国大饭店">Exhibition · China World Hotel, Beijing</span>
    <h1 data-zh="展位与展览平面图">Booths and exhibition floor</h1>
    <p class="lede" data-zh="展位位于主会场外的登记长廊和茶歇区，所有参会代表进出会场都会经过。峰会时间：2027年2月至3月，北京中国大饭店。">Booths line the registration corridor and the tea-break gallery outside the main hall, where every delegate passes on the way in and out. Summit: February–March 2027, China World Hotel, Beijing.</p>
    <div class="present" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="{mailto}" data-zh="预订展位">Reserve a booth</a><a class="btn ghost" style="color:#f2f4f1" href="#floor" data-zh="查看平面图">See the floor plan</a></div>
  </div>
</div>
<div class="statsband"><div class="wrap">
  {stat_html(dict(n=len(A) + len(B)), 'Standard booths, 2 m × 2 m', '标准展位，2米 × 2米')}
  {stat_html(dict(n=len(T)), 'Large stands, 20 m²', '大型展位，20平方米')}
  {stat_html(dict(n=len(A) + len(B) + len(T)), 'Exhibition spaces in total', '展位总数')}
  {stat_html(dict(t='1'), 'Main conference hall alongside', '毗邻主会场')}
</div></div>

<section id="floor">
  <div class="wrap">
    <span class="label mono" data-zh="平面图">Floor plan</span>
    <h2 data-zh="展览平面图">Exhibition floor plan</h2>
    <div class="plan reveal" id="planfig"><img src="/assets/exhibition/floor-plan.jpg" alt="Floor plan of the exhibition area at China World Hotel, Beijing, with booths A01 to A13, B01 to B13 and T01 to T06" data-full="/assets/exhibition/floor-plan.png"></div>
    <div class="keys">
      <div class="key"><i style="background:#f1ea3a"></i><div><b data-zh="A、B排标准展位">Rows A and B: standard booths</b><span data-zh="位于主入口与登记台之间的长廊两侧，是代表进入会场的必经之路。">Both sides of the corridor between the main entrance, registration and the main hall: the route every delegate takes.</span></div></div>
      <div class="key"><i style="background:#3d8fcf"></i><div><b data-zh="T01–T06大型展位">T01–T06: large stands</b><span data-zh="20平方米，位于茶歇区旁，正对主会场入口。">20 m² each, in the tea-break gallery facing the main hall entrances.</span></div></div>
      <div class="key"><i style="background:#f08a24;border-radius:50%"></i><div><b data-zh="主会场与餐区">Main hall and dining</b><span data-zh="主舞台、会议座席及用餐区与展览区相连。">The stage, conference seating and dining area open directly onto the exhibition space.</span></div></div>
    </div>
    <div class="rows">{chips}</div>
    <p class="small" style="margin-top:12px" data-zh="平面图仅供参考，最终布局以场馆确认为准。">The plan is indicative; the final layout is subject to confirmation by the venue.</p>
  </div>
</section>

<section>
  <div class="wrap boothgrid">
    <figure class="reveal" id="boothfig"><img src="/assets/exhibition/booth-render.jpg" alt="Rendering of standard 2 m by 2 m exhibition booths with information counters and backdrop panels" data-full="/assets/exhibition/booth-render.jpg"><figcaption class="small" style="margin-top:8px" data-zh="标准展位效果图">Standard booth rendering</figcaption></figure>
    <div class="reveal"><span class="label mono" data-zh="展位配置">Booth specification</span><h2 data-zh="每个标准展位包括">Each standard booth includes</h2><ul class="spec">{specli}</ul>
      <p class="small" style="margin-top:14px" data-zh="展位方案及条款详见参展资料包，可向峰会秘书处索取。">Booth packages and terms are set out in the exhibitor pack, available from the summit secretariat.</p></div>
  </div>
</section>

<section style="border-bottom:0">
  <div class="wrap">
    <div class="cta">
      <div>
        <h2 data-zh="预订展位">Reserve your booth</h2>
        <p data-zh="展位按确认先后分配。请注明首选展位编号，秘书处将与您确认。">Booths are allocated in order of confirmation. Tell us your preferred booth number and the secretariat will confirm availability.</p>
      </div>
      <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="{mailto}" data-zh="预订展位">Reserve a booth</a><a class="btn ghost" href="/register?category=exhibitor&amp;utm_source=exhibition-page&amp;utm_medium=web" data-zh="注册参会">Register</a></div>
    </div>
  </div>
</section>
"""

extra_js = r"""
[['planfig','data-full'],['boothfig','data-full']].forEach(function(p){var f=document.getElementById(p[0]);if(!f)return;f.addEventListener('click',function(){
  var im=f.querySelector('img');var o=document.createElement('div');o.className='lb open';o.innerHTML='<button class="x" aria-label="Close">×</button><img alt=""><p></p>';
  o.querySelector('img').src=im.getAttribute('data-full');o.querySelector('img').style.background='#fff';o.querySelector('p').textContent=im.alt;document.body.appendChild(o);
  o.addEventListener('click',function(){o.remove();});});});
"""
xhead = (head.replace('{{NAME}} · {{STATUS_EN}} · RMAFC Oil &amp; Gas Investment Summit', 'Booths and exhibition floor · RMAFC Oil &amp; Gas Investment Summit')
         .replace('<meta name="robots" content="noindex, nofollow">', '<meta name="robots" content="index, follow">')
         .replace('{{NAME}}', 'Booths and exhibition floor')
         .replace('{{DESC}}', 'Exhibition booths at the RMAFC Oil &amp; Gas Investment Summit, China World Hotel, Beijing: floor plan, 23 standard 2 m × 2 m booths and 6 large 20 m² stands.')
         .replace('{{URL}}', f'{SITE}/{EX}').replace('{{OGIMG}}', SITE + '/assets/exhibition/booth-render.jpg')
         .replace('{{JSONLD}}', json.dumps({"@context": "https://schema.org", "@type": "WebPage", "name": "Booths and exhibition floor", "url": f"{SITE}/{EX}"})))
out = xhead + css + '</style>\n</head>\n' + hdr.replace('{{SLUG}}', EX) + body + foot.replace('{{SCRIPT}}', FX + extra_js).replace('{{SLUG}}', EX)
assert '{{' not in out, out[out.index('{{'):out.index('{{') + 40]
open(os.path.join(OUT, EX + '.html'), 'w').write(out)
print('exhibition', len(out))
