# Exhibitors introduced by the Chinese counterpart (Dec 2026): Santacc Energy (/santacc-energy) and
# Dexin Steel Pipe (/dexin-steel-pipe). Company page template plus a custom visual section each.
# Run from the end of gen.py (exec'd in its globals). Not part of the 15-company showcase.
import re as _re

CN_CSS = '''
  .cnviz .kl{max-width:780px;color:var(--muted);margin:0 0 22px}
  .kcard{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:20px 22px;margin:0 0 18px}
  .kcard h3{margin:0 0 12px;font-size:15px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
  .kcard svg{width:100%;height:auto;display:block;overflow:visible}
  .kcard svg text{font-family:inherit}
  .kcard .d{font-size:13px;font-weight:700;fill:var(--ink)} .kcard .t{font-size:12.5px;fill:var(--muted)}
  .kcard .wt{font-size:12.5px;font-weight:700;fill:#fff}
  .kcard .base{fill:var(--line)} .kcard .peer{fill:#8fa3b8} .kcard .acc{fill:var(--accent)} .kcard .gold{fill:#c99a3b}
  .kcard .ln{stroke:var(--muted);stroke-width:1.4;fill:none} .kcard .lnd{stroke:var(--line);stroke-width:1;stroke-dasharray:4 4}
  .kcard .box{fill:var(--surface);stroke:var(--line);stroke-width:1.4} .kcard .boxon{fill:var(--accent)}
  .kscroll{overflow-x:auto}
  @media (max-width:820px){.kscroll svg{min-width:720px}.kscroll::after{content:'← scroll →';display:block;text-align:center;font-size:11px;color:var(--muted);margin-top:6px}}
  .kgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px}
  .ksteps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:8px}
  .ksteps li{position:relative;padding-top:26px}
  .ksteps li::before{content:"";position:absolute;top:8px;left:0;right:-8px;height:3px;background:var(--line)}
  .ksteps li.done::before,.ksteps li.now::before{background:var(--accent)}
  .ksteps .dot{position:absolute;top:2px;left:0;width:15px;height:15px;border-radius:50%;background:var(--surface);border:3px solid var(--line);box-sizing:border-box}
  .ksteps .done .dot{background:var(--accent);border-color:var(--accent)} .ksteps .now .dot{border-color:#c99a3b;background:#f0cd86}
  .ksteps b{display:block;font-size:13.5px;line-height:1.3;font-weight:600}
  .ksteps small{display:block;margin-top:4px;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
  .ksteps .now small{color:#9a6a12;font-weight:700}
  @media (max-width:820px){.ksteps{grid-template-columns:1fr 1fr;row-gap:16px}.ksteps li::before{display:none}}
  .ktab{width:100%;border-collapse:collapse;font-size:14px}
  .ktab th,.ktab td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}
  .ktab th{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:600}
  .ktab td:first-child{color:var(--muted);white-space:nowrap}
  .chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
  .chips span{border:1px solid var(--line);border-radius:999px;padding:5px 12px;font-size:13px}
</style>'''

def _steps(items):
    lab = {'done': ('Done', '已完成'), 'now': ('Now', '当前阶段'), 'next': ('Next', '下一步')}
    return f'<ol class="ksteps" style="--n:{len(items)}">' + ''.join(
        f'<li class="{s}"><span class="dot"></span><b data-zh="{E(z)}">{E(e)}</b><small data-zh="{lab[s][1]}">{lab[s][0]}</small></li>'
        for s, e, z in items) + '</ol>'

def _hbars(rows, vmax, unit_en, unit_zh, w=250, lab=150, fmt='{:,.0f}', zfmt=None):
    """rows: (label_en, label_zh, value, class)."""
    out, y = [], 6
    for le, lz, v, cl in rows:
        bw = v / vmax * w
        out.append(f'<text x="0" y="{y+16}" class="t" data-zh="{E(lz)}">{E(le)}</text>'
                   f'<rect x="{lab}" y="{y}" width="{bw:.1f}" height="22" rx="4" class="{cl}"/>'
                   f'<text x="{lab+bw+8:.1f}" y="{y+16}" class="d" data-zh="{(zfmt or fmt).format(v)}{unit_zh}">{fmt.format(v)}{unit_en}</text>')
        y += 34
    return f'<svg viewBox="0 0 {lab+w+120} {y}" role="img">' + ''.join(out) + '</svg>'

def _finish(T, logo, logo_h, caption_en, caption_zh, sec):
    out = page(T, 0)
    out = _re.sub(r'<nav class="pager">.*?</nav>', '<nav class="pager"><a href="/exhibitors-showcase"><small class="mono" data-zh="← 企业展示">← Company showcase</small><span data-zh="全部参展企业">All companies</span></a>'
                  '<a class="nx" href="/opportunities"><small class="mono" data-zh="投资机会 →">Opportunities →</small><span data-zh="全部投资机会">All investment opportunities</span></a></nav>', out, flags=_re.S)
    out = _re.sub(r'<div class="crumbs mono">.*?</div>', '<div class="crumbs mono"><a href="/exhibitors-showcase" data-zh="← 企业展示">← Company showcase</a><span class="pos" data-zh="参展企业">Exhibitor</span></div>', out, count=1, flags=_re.S)
    out = out.replace('<span class="tag mono exhibitor"', f'<div style="display:inline-block;background:#fff;padding:10px 14px;border-radius:6px;margin:4px 0 16px"><img src="{logo}" alt="{E(T["name"])} logo" style="height:{logo_h}px;width:auto;display:block"></div><br><span class="tag mono exhibitor"', 1)
    out = _re.sub(r'(<p class="illus"[^>]*data-zh=")[^"]*(">)[^<]*(</p>)', lambda m: m.group(1) + caption_zh + m.group(2) + caption_en + m.group(3), out, count=1)
    anchor = '<section>\n  <div class="wrap cols">'
    assert anchor in out
    out = out.replace(anchor, sec + '\n' + anchor, 1)
    out = out.replace('</style>', CN_CSS, 1)
    if T.get('_h2'):
        out = out.replace('<h2 data-zh="企业与项目">The company and its project</h2>', '<h2 data-zh="企业概况">The company</h2>', 1)
    out = add_gate(out, T['slug'], COMPANY_GATE)
    open(os.path.join(OUT, T['slug'] + '.html'), 'w').write(out)
    print('  ', T['slug'], len(out))

ZHT.update({'BSE 920158': '920158', '¥159.9m': '1.599亿元', '42,000 t': '4.2万吨', '500,000 t': '50万吨'})

# =====================================================================
# Santacc Energy
# =====================================================================
SA = dict(slug='santacc-energy', name='Santacc Energy Co., Ltd.', zh='长江三星能源科技股份有限公司',
  own_photos='images',
  kicker=('Equipment · Crude desalting, separation and process vessels', '装备 · 原油电脱盐、油气分离及工艺设备'),
  lede=('A Beijing Stock Exchange–listed equipment maker from Zhenjiang that built China\'s first domestically made electric desalter in 1988 and has since supplied more than 2,500 sets of desalting, dehydration and separation equipment to China\'s national oil companies and overseas refiners.',
        '一家来自江苏镇江、在北京证券交易所上市的装备制造企业。1988年研制出国内首台套国产化电脱盐装置，至今已向中国国家石油公司及海外炼油企业提供电脱盐、电脱水及油气分离等设备超过2,500套。'),
  facts=[('Listing', '上市', 'Beijing Stock Exchange, 920158 (长江能科)', '北京证券交易所，920158（长江能科）'),
         ('Founded', '成立', '1988', '1988年'),
         ('Head office', '总部', 'Zhenjiang, Jiangsu Province', '江苏省镇江市'),
         ('Core technology', '核心技术', 'High-voltage electrostatic oil–water separation (desalting and dehydration)', '高压静电油水分离（电脱盐、电脱水）'),
         ('Equipment supplied', '设备业绩', 'More than 2,500 sets', '超过2,500套'),
         ('Main customers', '主要客户', 'CNPC, Sinopec, CNOOC, Sinochem and overseas refiners', '中石油、中石化、中海油、中化及海外炼化企业'),
         ('Export markets', '出口市场', 'Europe, Southeast Asia, Middle East, North Africa and others', '欧洲、东南亚、中东、北非等'),
         ('Product range', '产品范围', 'Desalters, dehydrators, separator skids, heat exchangers, columns, wastewater, dosing and pump skids', '电脱盐、电脱水成套设备，分离器橇，换热器，塔器，污水处理橇，加药橇，泵橇'),
         ('Research', '研发', 'Academician workstation; Jiangsu provincial key R&D institution', '院士工作站；江苏省企业重点研发机构'),
         ('Website', '网站', 'santacc.com', 'santacc.com')],
  about=[('Santacc Energy (长江能科) makes equipment for the point where crude oil meets water and salt. Its core is high-voltage electrostatic separation: electric desalters at the front of a refinery and electric dehydrators and separator skids at oilfield surface facilities. The company completed China\'s first domestically made electric desalting unit in 1988 and holds a large share of the Chinese market.',
          '长江能科专注于原油与水、盐分离环节的装备制造，核心技术为高压静电分离：炼油厂前端的电脱盐装置，以及油气田地面设施的电脱水装置和分离器橇。公司于1988年完成国内首台套国产化电脱盐装置，在国内市场占有率很高。'),
         ('Its customers include CNPC, Sinopec, CNOOC and Sinochem, and it has supplied more than 2,500 sets of desalting, dehydration, separation, heat-exchange, column, wastewater, chemical-dosing and pump equipment. It exports to Europe, Southeast Asia, the Middle East and North Africa.',
          '公司客户包括中石油、中石化、中海油和中化，已提供电脱盐、电脱水、分离、换热、塔器、污水处理、加药及泵类设备超过2,500套，产品出口欧洲、东南亚、中东和北非。'),
         ('Santacc listed on the Beijing Stock Exchange in September 2025, issuing 30 million shares at ¥5.33 and raising ¥159.9 million before costs. Every refinery and most crude production sites need desalting and dehydration, which puts its equipment in demand from Nigeria\'s new and rehabilitated refineries, modular refineries and upstream processing facilities.',
          '公司于2025年9月在北京证券交易所上市，以每股5.33元发行3,000万股，募集资金总额1.599亿元。每座炼油厂及多数原油生产设施都需要脱盐脱水，因此尼日利亚新建及修复的炼油厂、模块化炼油厂和上游处理设施都对其设备有需求。')],
  seeking=[('Nigerian refiners and modular refinery developers', '尼日利亚炼油企业及模块化炼油厂开发商'),
           ('EPC contractors on refinery and flow-station projects', '炼油厂及集输站项目的EPC承包商'),
           ('Upstream operators upgrading surface processing', '升级地面处理设施的上游运营商'),
           ('Local fabrication and service partners', '本地制造及服务合作伙伴')],
  docs=[],
  sources=[('Santacc Energy', 'https://www.santacc.com/'),
           ('EMIS company profile', 'https://www.emis.cn/php/company-profile/CN/Santacc_Energy_Co_Ltd__长江三星能源科技股份有限公司__en_5415334.html'),
           ('CNPP brand profile', 'https://www.cnpp.cn/pinpai/1633834.html')])

RICH['santacc-energy'] = dict(status='exhibitor', order=97,
  stats=[(dict(n=1988), 'China\'s first domestically made electric desalter', '国内首台套国产化电脱盐装置'),
         (dict(n=2500, suf='+'), 'Equipment sets supplied', '已供设备（套）'),
         (dict(t='BSE 920158'), 'Listed September 2025', '北京证券交易所，2025年9月上市'),
         (dict(t='¥159.9m'), 'Raised at listing (gross)', '上市募资总额')],
  timeline=[('1988', 'Completes China\'s first domestically made electric desalting unit', '完成国内首台套国产化电脱盐装置'),
            ('2025', 'Lists on the Beijing Stock Exchange (24 September), raising ¥159.9 million', '在北京证券交易所上市（9月24日），募资1.599亿元'),
            ('2026', 'First-quarter revenue up 255% year on year (EMIS)', '一季度营业收入同比增长255%（EMIS）'),
            ('2027', 'Exhibiting at the Beijing summit', '参展北京峰会')],
  card=('Electric desalters and oil–water separation', '电脱盐及油水分离装备'))
IMAGES['santacc-energy'] = [('/assets/exhibitors/santacc-desalter-unit.jpg', 'Electric desalter installed at a refinery', '炼油厂内安装的电脱盐装置'),
                            ('/assets/exhibitors/santacc-desalter-train.jpg', 'Desalter train in operation', '运行中的电脱盐装置组'),
                            ('/assets/exhibitors/santacc-workshop.jpg', 'Machining at the Zhenjiang works', '镇江工厂机加工车间')]
CHAIN['santacc-energy'] = ['upstream', 'downstream']

# --- process flow: where Santacc equipment sits ---
_nodes = [(10, 'Wellhead', '井口', 'Crude, water, gas', '原油、水、伴生气', 0),
          (190, 'Separation & dehydration', '分离与脱水', 'Oilfield surface', '油气田地面', 1),
          (370, 'Pipeline & terminal', '管道与终端', 'Export or refinery', '外输或进厂', 0),
          (550, 'Electric desalter', '电脱盐', 'Refinery front end', '炼油厂前端', 1),
          (730, 'Distillation & units', '常减压及装置', 'Fuels and products', '燃料及产品', 0)]
_f = []
for i, (x, te, tz, se, sz, on) in enumerate(_nodes):
    _f.append(f'<rect x="{x}" y="30" width="160" height="66" rx="8" class="{"boxon" if on else "box"}"/>'
              f'<text x="{x+80}" y="58" text-anchor="middle" class="{"wt" if on else "d"}" data-zh="{tz}">{te}</text>'
              f'<text x="{x+80}" y="78" text-anchor="middle" class="{"wt" if on else "t"}" style="font-weight:400" data-zh="{sz}">{se}</text>')
    if i < len(_nodes) - 1:
        _f.append(f'<path d="M{x+162} 63 H{x+186}" class="ln"/><path d="M{x+181} 58 L{x+187} 63 L{x+181} 68" class="ln"/>')
_f.append('<text x="270" y="122" text-anchor="middle" class="t" data-zh="长江能科：电脱水器、分离器橇">Santacc: dehydrators, separator skids</text>'
          '<text x="630" y="122" text-anchor="middle" class="t" data-zh="长江能科：电脱盐成套设备">Santacc: electric desalting units</text>'
          '<text x="10" y="16" class="t" data-zh="蓝色为长江能科设备所在环节">Blue: where Santacc equipment sits</text>')
SA_FLOW = '<svg viewBox="0 0 900 132" role="img" aria-label="Crude path from wellhead to refinery; Santacc supplies separation and dehydration at the field and electric desalters at the refinery">' + ''.join(_f) + '</svg>'

SA_REF = _hbars([('Dangote, Lekki', '丹格特（莱基）', 650, 'acc'), ('Port Harcourt (two plants)', '哈科特港（两座）', 210, 'peer'),
                 ('Warri', '瓦里', 125, 'peer'), ('Kaduna', '卡杜纳', 110, 'peer')], 650, ' kb/d', ' 千桶/日', w=230, lab=170)
SA_IPO = _hbars([('Gross proceeds', '募资总额', 159.9, 'acc'), ('Net proceeds', '募资净额', 135.6, 'peer')], 160, '', '', w=200, lab=120, fmt='¥{:.1f}m', zfmt='{:.1f}百万元')

SA_SEC = f'''<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="设备与市场">Equipment and market</span>
<h2 data-zh="长江能科设备在油气链条中的位置">Where Santacc\'s equipment fits</h2>
<p class="kl" data-zh="原油在外输前要脱水，进入炼油装置前要脱盐。长江能科的设备覆盖这两个环节。">Crude is dehydrated before it is exported and desalted before it enters a refinery\'s distillation units. Santacc\'s equipment covers both steps.</p>
<div class="kcard reveal"><h3 data-zh="从井口到炼油厂">From wellhead to refinery</h3><div class="kscroll">{SA_FLOW}</div>
<div class="chips"><span data-zh="电脱盐成套设备">Electric desalting units</span><span data-zh="电脱水成套设备">Electric dehydration units</span><span data-zh="分离器橇">Separator skids</span><span data-zh="换热器">Heat exchangers</span><span data-zh="塔器">Columns</span><span data-zh="污水处理橇">Wastewater skids</span><span data-zh="加药橇">Chemical dosing skids</span><span data-zh="泵橇">Pump skids</span></div></div>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="尼日利亚主要炼油厂设计能力">Nigeria\'s main refineries, nameplate capacity</h3>{SA_REF}<p class="small" data-zh="设计能力，并非当前加工量。每座炼油厂均需在常减压装置前进行电脱盐。">Nameplate capacity, not current throughput. Every one desalts crude ahead of its distillation units.</p></div>
<div class="kcard reveal"><h3 data-zh="2025年9月北交所上市募资">Listing proceeds, September 2025</h3>{SA_IPO}<p class="small" data-zh="以每股5.33元发行3,000万股。">30 million shares issued at ¥5.33.</p></div>
</div></div></section>'''

# =====================================================================
# Dexin Steel Pipe
# =====================================================================
DX = dict(slug='dexin-steel-pipe', name='Dexin Steel Pipe (China) Co., Ltd.', zh='德新钢管（中国）有限公司',
  own_photos='images',
  kicker=('Manufacturing · Seamless and line pipe; plant under way in Lekki Free Zone', '制造 · 无缝钢管及管线管；莱基自贸区工厂建设中'),
  lede=('A Wuxi maker of large-diameter seamless steel pipe that has delivered 42,000 tonnes of high-strength line pipe to NNPC and broke ground in October 2026 on a 500,000-tonne-a-year pipe plant in the Lekki Free Zone, Lagos.',
        '一家来自无锡的大口径无缝钢管制造商，已向尼日利亚国家石油公司交付4.2万吨高强度管线管，并于2026年10月在拉各斯莱基自贸区为年产50万吨的钢管工厂奠基。'),
  facts=[('Group', '集团', 'Wuxi Special Steel (1995), Dexin Steel Pipe (2002), Dexin Pipeline (2022)', '无锡特钢（1995年）、德新钢管（2002年）、德新管道（2022年）'),
         ('Head office', '总部', 'Huishan Economic Development Zone, Wuxi, Jiangsu', '江苏无锡惠山经济开发区'),
         ('Production bases', '生产基地', 'Wuxi and Huai\'an (Xuyi), China; Lekki Free Zone, Nigeria (under construction)', '无锡、淮安（盱眙）；尼日利亚莱基自贸区（在建）'),
         ('Registered capital', '注册资本', 'US$31.88 million', '3,188万美元'),
         ('China capacity', '国内产能', '9 hot-expansion lines (100,000 t/yr, up to 1,250 mm); 7 cold-drawing lines (60,000 t/yr); about 150,000 t/yr toll-rolled', '9条中频热扩线（年产10万吨，直径至1,250毫米）；7条冷拔线（年产6万吨）；委托轧制约15万吨/年'),
         ('Nigeria track record', '尼日利亚业绩', 'API 5L PSL2 X65Q line pipe for NNPC: 42,000 t, 128 km delivered', '为NNPC供应API 5L PSL2 X65Q管线管：已交付4.2万吨、128公里'),
         ('Lekki company', '莱基公司', 'Dexin Steel Pipe Group (Lekki) FZE', '德新钢管集团（莱基）自贸区公司'),
         ('Lekki plan', '莱基规划', '500,000 t/yr of pipe on a 530,000 m² site', '年产50万吨钢管，占地53万平方米'),
         ('Qualified supplier to', '合格供应商', 'Sinopec, CNPC (Class A), CNOOC, China Coal, Sinochem, Huadian, Huaneng, CNNC', '中石化、中石油（A类）、中海油、中煤、中化、华电、华能、中核'),
         ('Recognition', '资质', 'National high-tech enterprise; "little giant" specialised enterprise; CNAS-accredited test centre (2026)', '国家高新技术企业；专精特新"小巨人"；检测中心通过CNAS认可（2026年）'),
         ('Website', '网站', 'dexintube.com', 'dexintube.com')],
  about=[('Dexin began as Wuxi Special Steel, a pipe trading house founded in 1995 by Chen Junde, which became one of Sinopec\'s alloy pipe distribution centres. Dexin Steel Pipe followed in 2002 and pioneered medium-frequency hot expansion in China, producing large-diameter, thin-walled seamless pipe that had previously been imported. It now makes pipe for petrochemicals, power, heat networks, gas cylinders, nuclear and energy storage, and reports more than a million tonnes supplied to over 3,000 customers in 32 countries.',
          '德新的前身是陈俊德于1995年创立的钢管贸易企业无锡特钢，后成为中石化合金钢管配送中心之一。德新钢管成立于2002年，在国内率先采用中频热扩工艺，生产此前依赖进口的大口径薄壁无缝钢管。目前产品用于石化、电力、热网、气瓶、核电和储能等领域，累计为32个国家和地区的3,000多家用户供应超过百万吨。'),
         ('Its first large Nigerian order was API 5L PSL2 X65Q line pipe, 711 mm in diameter with a 19.05 mm wall, for NNPC. The company reports 42,000 tonnes delivered, about 128 kilometres of pipe, and says the order kept its plants running near full capacity in the first half of 2026.',
          '德新在尼日利亚的首个大额订单是为尼日利亚国家石油公司供应的API 5L PSL2 X65Q管线管，规格711毫米×19.05毫米。公司表示已累计交付4.2万吨，总长约128公里，该订单使其2026年上半年基本保持满产。'),
         ('Dexin signed with the Lekki Free Zone in Beijing on 28 May 2026 and broke ground on 25 October 2026. The planned plant makes JCOE longitudinal line pipe, seamless pipe and spiral-welded pipe, with an internal and external coating line, for 500,000 tonnes a year in total. At the groundbreaking the company put phase one at US$50 million and its total plan at US$200 million, with a second plot reserved for partner companies.',
          '德新于2026年5月28日在北京与莱基自贸区签约，并于2026年10月25日奠基。规划工厂生产JCOE直缝管线管、无缝钢管和螺旋焊管，并配套内外防腐生产线，合计年产50万吨。奠基时公司表示一期投资5,000万美元，总规划投资2亿美元，另有一块土地预留给合作企业。')],
  seeking=[('Line pipe offtake from Nigerian gas and oil pipeline projects', '尼日利亚油气管道项目的管线管采购'),
           ('EPC contractors and pipeline operators', 'EPC承包商及管道运营商'),
           ('Partner manufacturers for the second Lekki plot', '莱基二期地块的合作制造企业'),
           ('Local-content and steel supply partners', '本地化成分及钢材供应合作伙伴')],
  docs=[],
  sources=[('Dexin: Lekki groundbreaking, 28 Oct 2026', 'http://www.dexintube.com/cn/newsdetails/49/288.html'),
           ('Dexin: Lekki Free Zone signing, 30 May 2026', 'http://www.dexintube.com/cn/newsdetails/49/284.html'),
           ('Dexin: NNPC visit and line pipe deliveries', 'http://www.dexintube.com/cn/newsdetails/49/285.html'),
           ('Dexin company history', 'http://www.dexintube.com/cn/history/35.html'),
           ('CNPP brand profile', 'https://www.cnpp.cn/pinpai/65281.html')])

RICH['dexin-steel-pipe'] = dict(status='exhibitor', order=96,
  stats=[(dict(t='42,000 t'), 'Line pipe delivered to NNPC', '已交付NNPC管线管'),
         (dict(n=128, suf=' km'), 'Length of that pipe', '管线总长'),
         (dict(t='500,000 t'), 'Planned Lekki capacity a year', '莱基规划年产能'),
         (dict(n=32), 'Countries supplied', '产品销往国家和地区')],
  timeline=[('1995', 'Wuxi Special Steel founded as a pipe trading house', '无锡特钢创立，从事钢管贸易'),
            ('2002', 'Dexin Steel Pipe founded; first hot-expansion line in 2003', '德新钢管创立；2003年首条中频热扩线投产'),
            ('2006', 'First exports: P22 and P91 pipe to Alstom, France', '首次出口：P22、P91热扩钢管交付法国阿尔斯通'),
            ('2022', 'Dexin Pipeline founded at the Huai\'an base', '德新管道在淮安基地成立'),
            ('2026', 'Line pipe for NNPC; Lekki signing (28 May) and groundbreaking (25 October)', '为NNPC供应管线管；莱基签约（5月28日）并奠基（10月25日）'),
            ('2027', 'Exhibiting at the Beijing summit', '参展北京峰会')],
  locs=[(6.45, 4.06, 'Dexin Steel Pipe Group (Lekki) FZE, Lekki Free Zone, Lagos State', '德新钢管集团（莱基）自贸区公司，拉各斯州莱基自贸区')],
  card=('Seamless and line pipe, plant under way in Lekki', '无缝及管线管，莱基工厂在建'))
IMAGES['dexin-steel-pipe'] = [('/assets/exhibitors/dexin-lekki-groundbreaking.jpg', 'Groundbreaking in the Lekki Free Zone, 25 October 2026', '莱基自贸区奠基仪式，2026年10月25日'),
                              ('/assets/exhibitors/dexin-seamless-pipe.jpg', 'Large-diameter seamless pipe, Wuxi', '大口径无缝钢管（无锡）'),
                              ('/assets/exhibitors/dexin-lekki-signing.jpg', 'Lekki Free Zone signing, Beijing, May 2026', '莱基自贸区签约仪式，北京，2026年5月')]
CHAIN['dexin-steel-pipe'] = ['gas', 'downstream', 'power']

# --- capacity: China today vs Lekki plan (stacked bars, kt/yr) ---
_cap = [(('China today', '国内现有'), [('Hot-expanded', '热扩无缝', 100, 'acc'), ('Cold-drawn', '冷拔', 60, 'peer'), ('Toll-rolled', '委托轧制', 150, 'base')]),
        (('Lekki plan', '莱基规划'), [('JCOE line pipe', 'JCOE直缝管线管', 200, 'acc'), ('Seamless', '无缝', 100, 'peer'), ('Spiral-welded', '螺旋焊管', 200, 'gold')])]
_c, _y, _sc = [], 14, 600 / 500
for (le, lz), parts in _cap:
    _c.append(f'<text x="0" y="{_y}" class="d" data-zh="{lz}">{le}</text>')
    x = 0
    for _i, (pe, pz, v, cl) in enumerate(parts):
        w = v * _sc
        _c.append(f'<rect x="{x:.1f}" y="{_y+8}" width="{w-2:.1f}" height="30" rx="3" class="{cl}"/>'
                  f'<text x="{x+8:.1f}" y="{_y+28}" class="{"wt" if cl != "base" else "d"}" data-zh="{v/10:g}万吨">{v}k t</text>'
                  f'<text x="{x:.1f}" y="{_y+56+(16 if _i % 2 else 0)}" class="t" data-zh="{pz}">{pe}</text>')
        x += w
    tot = sum(p[2] for p in parts)
    _c.append(f'<text x="{x+10:.1f}" y="{_y+28}" class="d" data-zh="合计{tot/10:g}万吨/年">{tot}k t/yr</text>')
    _y += 108
DX_CAP = f'<svg viewBox="0 0 760 {_y-22}" role="img" aria-label="Capacity: China today about 310 thousand tonnes a year; Lekki plan 500 thousand tonnes a year">' + ''.join(_c) + '</svg>'

# --- NNPC order: pipe cross-section to scale + length ---
_R = 140; _wall = 19.05 / 355.5 * _R
DX_PIPE = (f'<svg viewBox="0 0 640 300" role="img" aria-label="711 mm by 19.05 mm X65Q line pipe; 128 km delivered">'
           f'<circle cx="150" cy="150" r="{_R}" class="acc"/><circle cx="150" cy="150" r="{_R-_wall:.1f}" fill="var(--surface)"/>'
           f'<text x="150" y="146" text-anchor="middle" class="d" style="font-size:22px">711 mm</text>'
           f'<text x="150" y="170" text-anchor="middle" class="t" data-zh="壁厚19.05毫米（按比例）">19.05 mm wall, to scale</text>'
           f'<text x="330" y="70" class="t">API 5L PSL2</text><text x="330" y="100" class="d" style="font-size:26px">X65Q</text>'
           f'<text x="330" y="150" class="t" data-zh="已交付">Delivered</text><text x="330" y="182" class="d" style="font-size:26px" data-zh="4.2万吨">42,000 t</text>'
           f'<text x="330" y="232" class="t" data-zh="总长">Total length</text><text x="330" y="264" class="d" style="font-size:26px" data-zh="128公里">128 km</text></svg>')


_side = 170; _b = _side * (100000 / 530000) ** 0.5; _p = _side * (7140 / 530000) ** 0.5
DX_SITE = (f'<svg viewBox="0 0 400 190" role="img" aria-label="Lekki site 530,000 square metres with 100,000 square metres of buildings, drawn to scale; about 74 football pitches">'
           f'<rect x="4" y="10" width="{_side}" height="{_side}" rx="3" class="base"/>'
           f'<rect x="14" y="20" width="{_b:.1f}" height="{_b:.1f}" rx="3" class="acc"/>'
           f'<rect x="{4+_side-_p-10:.1f}" y="{10+_side-_p-10:.1f}" width="{_p:.1f}" height="{_p:.1f}" class="gold"/>'
           f'<text x="194" y="30" class="t" data-zh="园区占地">Site</text><text x="194" y="52" class="d" style="font-size:19px" data-zh="53万平方米">530,000 m²</text>'
           f'<text x="194" y="88" class="t" data-zh="厂房（绿色）">Buildings (green)</text><text x="194" y="110" class="d" style="font-size:19px" data-zh="10万平方米">100,000 m²</text>'
           f'<text x="194" y="146" class="t" data-zh="足球场数（金色为一个）">Football pitches (gold = 1)</text><text x="194" y="168" class="d" style="font-size:19px" data-zh="约74个">≈ 74</text></svg>')
DX_STEPS = _steps([('done', 'NNPC line pipe order delivered', '完成NNPC管线管订单'), ('done', 'Lekki Free Zone signing (May 2026)', '莱基自贸区签约（2026年5月）'),
                   ('done', 'Groundbreaking (Oct 2026)', '奠基（2026年10月）'), ('now', 'Phase 1 construction, US$50m', '一期建设，5,000万美元'),
                   ('next', 'Phase 1 production (company target: about a year)', '一期投产（公司目标约一年）'),
                   ('next', 'Second plot with partner companies', '二期地块引入合作企业'),
                   ('next', 'Stated ambition: hot rolling and steelmaking', '远期设想：热轧及炼钢')])

DX_TAB = ('<table class="ktab"><thead><tr><th></th><th data-zh="2026年5月签约">May 2026 signing</th><th data-zh="2026年10月奠基">Oct 2026 groundbreaking</th><th data-zh="2026年12月企业简介">Dec 2026 company profile</th></tr></thead><tbody>'
          + ''.join(f'<tr><td data-zh="{E(kz)}">{E(k)}</td>' + ''.join(f'<td data-zh="{E(z)}">{E(e)}</td>' for e, z in cells) + '</tr>' for k, kz, cells in [
              ('Investment', '投资', [('Not stated', '未提及'), ('US$50m, phase 1', '一期5,000万美元'), ('US$200m in total', '总投资2亿美元')]),
              ('Lines', '生产线', [('Spiral, JCOE, seamless, coating', '螺旋、JCOE、无缝、防腐'), ('200k t spiral, 200k t JCOE, 100k t seamless, coating', '螺旋20万吨、JCOE 20万吨、无缝10万吨、防腐'), ('Same, plus a bonded stock warehouse', '同上，另设保税现货仓库')]),
              ('Coating line', '防腐线', [('5 million m²/yr', '500万平方米/年'), ('3 million m²/yr', '300万平方米/年'), ('3 million m²/yr', '300万平方米/年')]),
              ('Schedule', '工期', [('Within two years', '两年内'), ('Within one year', '一年内'), ('In phases within 18 months', '18个月内分期')]),
              ('Later stages', '后续', [('600k t hot-rolled pipe and 2 Mt steelmaking', '60万吨热轧管及200万吨炼钢'), ('Second plot for partner companies', '二期地块供合作企业使用'), ('—', '—')])]) + '</tbody></table>')

DX_SEC = f'''<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="从无锡到莱基">From Wuxi to Lekki</span>
<h2 data-zh="德新在尼日利亚的布局">Dexin in Nigeria</h2>
<p class="kl" data-zh="德新通过NNPC管线管订单进入尼日利亚市场，随后决定在莱基自贸区建厂，在本地生产油气管道用管。">Dexin entered Nigeria through an NNPC line pipe order, then decided to build in the Lekki Free Zone and make oil and gas pipe locally.</p>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="NNPC管线管订单">NNPC line pipe order</h3>{DX_PIPE}<p class="small" data-zh="128公里约相当于拉各斯—伊巴丹高速公路全长。来源：德新钢管。">128 km is about the length of the Lagos–Ibadan Expressway. Source: Dexin.</p></div>
<div class="kcard reveal"><h3 data-zh="莱基园区规模（按比例）">Lekki site, to scale</h3>{DX_SITE}<p class="small" data-zh="标准足球场按105×68米计。来源：德新钢管企业简介。">Football pitch taken as 105 × 68 m. Source: Dexin company profile.</p></div>
</div>
<div class="kcard reveal"><h3 data-zh="年产能：国内现有与莱基规划">Annual capacity: China today and the Lekki plan</h3><div class="kscroll">{DX_CAP}</div><p class="small" data-zh="单位：千吨/年。莱基另配年产300万平方米的内外防腐线。来源：德新钢管。">Thousand tonnes a year. Lekki adds a coating line for 3 million m² a year. Source: Dexin.</p></div>
<div class="kcard reveal"><h3 data-zh="莱基项目进展">Lekki project path</h3>{DX_STEPS}</div>
<div class="kcard reveal"><h3 data-zh="公司对莱基项目的公开表述">How the company has described the Lekki plan</h3><div class="kscroll">{DX_TAB}</div><p class="small" data-zh="根据德新钢管官网新闻及企业简介整理。">From Dexin\'s own news releases and company profile.</p></div>
</div></section>'''

SA['_h2'] = True
_finish(SA, '/assets/partners/santacc-logo.png', 34, 'Images from the Santacc website (santacc.com).', '图片来自长江能科官方网站（santacc.com）。', SA_SEC)
_finish(DX, '/assets/partners/dexin-logo.png', 64, 'Images from the Dexin website (dexintube.com).', '图片来自德新钢管官方网站（dexintube.com）。', DX_SEC)

# =====================================================================
# Cangzhou Authentic Pipe-fitting (APFF), booth A13
# =====================================================================
AP = dict(slug='authentic-pipe-fitting', name='Cangzhou Authentic Pipe-fitting Manufacturing Co., Ltd.', zh='沧州傲森迪克管件制造有限公司',
  own_photos='images',
  kicker=('Manufacturing · Industrial pipe fittings', '制造 · 工业管件'),
  lede=('A pipe-fittings maker from Mengcun, Hebei, China\'s pipe-fittings capital, producing 10,000 tonnes a year of elbows, tees, reducers, bends and caps to ASTM, ANSI, JIS, DIN and GB standards for oil, gas, petrochemical and power projects.',
        '来自"中国管件之乡"河北孟村的工业管件制造商，年产弯头、三通、异径管、弯管和管帽1万吨，执行ASTM、ANSI、JIS、DIN及GB标准，服务油气、石化及电力项目。'),
  facts=[('Brand', '品牌', 'APFF', 'APFF'),
         ('Location', '地址', 'Mengcun, Cangzhou, Hebei Province, near Tianjin Port and Beijing', '河北省沧州市孟村，毗邻天津港与北京'),
         ('Products', '主要产品', 'Elbows, tees, reducers, bends and caps', '弯头、三通、异径管、弯管、管帽'),
         ('Capacity', '年产能', '10,000 tonnes a year', '1万吨/年'),
         ('Processes', '工艺', 'Pressing, medium-frequency hot pushing, heat treatment, machining', '压制、中频热推制、热处理、机加工'),
         ('Standards', '执行标准', 'ASTM, ANSI, JIS, DIN, GB', 'ASTM、ANSI、JIS、DIN、GB'),
         ('Testing', '检测', 'Direct-reading spectrometer; chemical analysis, non-destructive and mechanical testing', '直读光谱仪；化学成分分析、无损检测、物理性能测试'),
         ('Approvals', '资质', 'States it has passed ADNOC supplier prequalification for its product scope', '公司表示已通过ADNOC供应商预审'),
         ('Industries served', '应用行业', 'Petroleum, chemicals, power, shipping, construction, pharmaceuticals, paper', '石油、化工、电力、航运、建筑、制药、造纸'),
         ('Summit booth', '峰会展位', 'A13', 'A13')],
  about=[('Cangzhou Authentic Pipe-fitting makes the parts that join, turn and close a pipeline: elbows, tees, reducers, bends and caps. It is based in Mengcun, Hebei, the county known as China\'s pipe-fittings capital, close to Tianjin Port for export.',
          '沧州傲森迪克管件制造有限公司生产管道连接、转向和封堵所需的管件：弯头、三通、异径管、弯管和管帽。公司位于素有"中国管件之乡"之称的河北孟村，邻近天津港，便于出口。'),
         ('The company produces 10,000 tonnes a year using pressing, medium-frequency hot pushing, heat treatment and machining, and builds to ASTM, ANSI, JIS, DIN and GB standards. Its quality system covers chemical analysis with a direct-reading spectrometer, non-destructive testing and mechanical testing.',
          '公司年产能1万吨，工艺涵盖压制、中频热推制、热处理和机加工，可执行ASTM、ANSI、JIS、DIN及GB标准。质检体系包括直读光谱仪化学成分分析、无损检测和物理性能测试。'),
         ('The company states that it has passed ADNOC\'s supplier prequalification and is an approved supplier for its product scope. Its fittings are used in petroleum, chemical, power, shipping, construction, pharmaceutical and paper industries. In Nigeria it is looking for pipeline, refinery and gas-processing projects that need fittings to international standards.',
          '公司表示已通过ADNOC供应商预审，成为相关产品范围内的合格供应商。产品应用于石油、化工、电力、航运、建筑、制药和造纸等行业。在尼日利亚，公司希望参与需要国际标准管件的管道、炼油和天然气处理项目。')],
  seeking=[('Pipeline EPC contractors and operators', '管道EPC承包商及运营商'),
           ('Refinery and gas-processing projects', '炼油及天然气处理项目'),
           ('Nigerian distributors and stockists', '尼日利亚经销商及库存商'),
           ('Local-content partners', '本地化合作伙伴')],
  docs=[], sources=[])

RICH['authentic-pipe-fitting'] = dict(status='exhibitor', order=95,
  stats=[(dict(n=10000, suf=' t'), 'Fittings produced a year', '年产管件（吨）'),
         (dict(n=5), 'Product families', '产品系列'),
         (dict(n=5), 'International and national standards', '执行标准'),
         (dict(t='A13'), 'Summit booth', '峰会展位')],
  timeline=[], card=('Industrial pipe fittings to international standards', '国际标准工业管件'))
IMAGES['authentic-pipe-fitting'] = [('/assets/partners/apff-logo.png', 'APFF logo', 'APFF标识')]
CHAIN['authentic-pipe-fitting'] = ['gas', 'downstream']

# --- product families, drawn ---
def _fit(x, kind):
    g = f'<g transform="translate({x},0)" class="ln" style="stroke:var(--accent);stroke-width:14;fill:none;stroke-linecap:butt">'
    if kind == 'elbow':  g += '<path d="M20 120 V70 A40 40 0 0 1 60 30 H110"/>'
    if kind == 'tee':    g += '<path d="M10 80 H120"/><path d="M65 80 V25"/>'
    if kind == 'red':    g += '</g><g transform="translate(%d,0)" style="fill:var(--accent)"><path d="M10 58 H48 L88 70 H122 V90 H88 L48 102 H10 Z"/>' % x
    if kind == 'bend':   g += '<path d="M10 115 Q65 10 120 115"/>'
    if kind == 'cap':    g += '<path d="M15 80 H90"/><path d="M90 80 A22 22 0 0 0 112 80" style="stroke-width:30;stroke-linecap:round"/>'
    return g + '</g>'
_fams = [('elbow', 'Elbows', '弯头', 'Change direction, 45° or 90°', '改变走向'),
         ('tee', 'Tees', '三通', 'Branch a line', '分支'),
         ('red', 'Reducers', '异径管', 'Join two pipe sizes', '变径连接'),
         ('bend', 'Bends', '弯管', 'Long-radius turns, e.g. for pigging', '大半径转向'),
         ('cap', 'Caps', '管帽', 'Close a line end', '封堵管端')]
_p = []
for i, (k, en, zh, de, dz) in enumerate(_fams):
    x = i * 176
    _p.append(_fit(x + 18, k))
    _p.append(f'<text x="{x+83}" y="158" text-anchor="middle" class="d" data-zh="{zh}">{en}</text>'
              f'<text x="{x+83}" y="178" text-anchor="middle" class="t" data-zh="{dz}">{de}</text>')
AP_FAM = '<svg viewBox="0 0 880 190" role="img" aria-label="Five product families: elbows, tees, reducers, bends and caps">' + ''.join(_p) + '</svg>'

_flow = [('Pipe or plate in', '管材或板材进厂'), ('Pressing or hot pushing', '压制或中频热推制'), ('Heat treatment', '热处理'),
         ('Machining and bevelling', '机加工及坡口'), ('Spectrometer, NDT and mechanical tests', '光谱、无损及力学检测'),
         ('Marked, packed and shipped via Tianjin Port', '标识、包装，经天津港发运')]
AP_FLOW = f'<ol class="ksteps" style="--n:{len(_flow)}">' + ''.join(
    f'<li class="done"><span class="dot"></span><b data-zh="{z}">{e}</b><small data-zh="第{i}步">Step {i}</small></li>' for i, (e, z) in enumerate(_flow, 1)) + '</ol>'
_std = [('ASTM', 'Materials (US)', '材料标准（美国）'), ('ANSI / ASME', 'Dimensions and ratings (US)', '尺寸与压力等级（美国）'),
        ('JIS', 'Japan', '日本'), ('DIN', 'Germany', '德国'), ('GB', 'China', '中国')]
AP_STD = '<div class="chips">' + ''.join(f'<span data-zh="{a} · {z}">{a} · {e}</span>' for a, e, z in _std) + '</div>'

AP_USE = _hbars([('Pipelines', '输油输气管道', 100, 'acc'), ('Refineries', '炼油厂', 100, 'peer'),
                 ('Gas processing and LNG', '天然气处理及LNG', 100, 'peer'), ('Power plants', '电厂', 100, 'base')], 100, '', '', w=0, lab=0) if False else ''

AP_SEC = f'''<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="产品与工艺">Products and process</span>
<h2 data-zh="APFF生产的管件">What APFF makes</h2>
<p class="kl" data-zh="每条管道、炼油装置和天然气处理厂都需要管件来转向、分支、变径和封堵。">Every pipeline, refinery unit and gas plant needs fittings to turn, branch, change size and close off. These are APFF\'s five product families.</p>
<div class="kcard reveal"><h3 data-zh="五大产品系列">Five product families</h3><div class="kscroll">{AP_FAM}</div></div>
<div class="kcard reveal"><h3 data-zh="从原料到发运">From raw pipe to shipment</h3>{AP_FLOW}</div>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="执行标准">Standards it builds to</h3>{AP_STD}<p class="small" data-zh="公司表示已通过ADNOC供应商预审；秘书处正在核实相关证明。">The company states it has passed ADNOC supplier prequalification; the secretariat is checking the supporting documents.</p></div>
<div class="kcard reveal"><h3 data-zh="在尼日利亚的用途">Where it fits in Nigeria</h3><div class="chips"><span data-zh="输油输气管道">Oil and gas pipelines</span><span data-zh="炼油厂">Refineries</span><span data-zh="天然气处理及LNG">Gas processing and LNG</span><span data-zh="集输站">Flow stations</span><span data-zh="电厂">Power plants</span></div><p class="small" data-zh="年产能1万吨，可为大型项目批量供货。">10,000 tonnes a year is enough to supply large projects in volume.</p></div>
</div></div></section>'''

AP['_h2'] = True
_ap_out_slug = AP['slug']
_finish(AP, '/assets/partners/apff-logo.png', 56, '', '', AP_SEC)
_p = os.path.join(OUT, _ap_out_slug + '.html'); _s = open(_p).read()
_a = _s.find('<div class="gallery">'); _b = _s.find('\n  </div>\n</div>', _a)
assert _a > 0 and _b > _a and _b - _a < 2000, (_a, _b)
_s = _s[:_a] + _s[_b + len('\n  </div>\n</div>'):]
open(_p, 'w').write(_s)
