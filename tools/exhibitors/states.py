# State Principal Sponsor pages: Akwa Ibom (/akwa-ibom-state) and Abia (/abia-state), Dec 2026.
# Built like bauchi.py with the company template, plus a data section (CN_CSS / _hbars / _steps from cn_exhibitors.py).
# Run from the end of gen.py, after cn_exhibitors.py. Content is compiled from public records until each State supplies its own brief.
import re as _re

ZHT.update({'60.3m bbl': '6,032万桶', '211.9 bscf': '2,119亿立方英尺', '14,500 ha': '1.45万公顷',
            '3.41m bbl': '341万桶', '2,000 ha': '约2,000公顷', '10,000 bpd': '1万桶/日', '100+': '100+'})

# ---------------------------------------------------------------- shared map window: Abia + Akwa Ibom
def _state_map(fn, cities=None):
    global X0, Y0, X1, Y1, VB, CITIES
    saved = (X0, Y0, X1, Y1, VB, CITIES)
    X0, Y0 = proj(5.85, 6.6); X1, Y1 = proj(3.95, 8.7)
    VB = f'{X0:.1f} {Y0:.1f} {X1-X0:.1f} {Y1-Y0:.1f}'
    CITIES = [('Port Harcourt', '哈科特港', 4.82, 7.03), ('Owerri', '奥韦里', 5.48, 7.03), ('Eket', '埃凯特', 4.64, 7.92)]
    if cities: CITIES = cities
    _om = map_svg
    def _small(pins, label, r=6.5, cls=None):
        svg = _om(pins, label, 2.7, cls)
        css = ('<style>.map .city{font-size:2.6px}.map .sealbl{font-size:3px}.map .land{stroke-width:.45}.map .nb{stroke-width:.35}'
               '.map .pin circle.p{stroke-width:.6}.map .pin circle.r{stroke-width:.5}.map .cdot{r:.9}</style>')
        return svg.replace('>', '>' + css, 1)
    globals()['map_svg'] = _small
    try:
        return fn()
    finally:
        X0, Y0, X1, Y1, VB, CITIES = saved
        globals()['map_svg'] = _om

NUPRC_BARS = lambda hi: _hbars([('Delta', '三角洲州', 99.9, 'peer'), ('Akwa Ibom', '阿夸伊博姆州', 60.32, 'acc' if hi == 'ak' else 'peer'),
                                ('Abia', '阿比亚州', 3.41, 'acc' if hi == 'ab' else 'peer')], 100, 'm bbl', '百万桶', w=330, lab=110, fmt='{:,.2f}')

def _state_page(T, logo, logo_h, illus_en, illus_zh, sec, cities=None):
    out = _state_map(lambda: page(T, 0), cities)
    out = _re.sub(r'<nav class="pager">.*?</nav>', '<nav class="pager"><a href="/partners"><small class="mono" data-zh="← 合作机构">← Institutions</small><span data-zh="合作机构与峰会顾问">Partners and institutions</span></a>'
                  '<a class="all mono" href="/exhibitors-showcase" data-zh="企业展示">Company showcase</a>'
                  '<a class="nx" href="/opportunities"><small class="mono" data-zh="投资机会 →">Opportunities →</small><span data-zh="全部投资机会">All investment opportunities</span></a></nav>', out, flags=_re.S)
    out = _re.sub(r'<div class="crumbs mono">.*?</div>', '<div class="crumbs mono"><a href="/partners" data-zh="← 合作机构">← Institutions</a><span class="pos" data-zh="州政府">State government</span></div>', out, count=1, flags=_re.S)
    out = out.replace('<span class="tag mono state"', f'<div style="display:inline-block;background:#fff;padding:8px 10px;border-radius:6px;margin:4px 0 16px"><img src="{logo}" alt="{E(T["name"])} seal" style="height:{logo_h}px;width:auto;display:block"></div><br><span class="tag mono state"', 1)
    out = out.replace('<h2 data-zh="企业与项目">The company and its project</h2>', '<h2 data-zh="州政府与投资平台">The State and its platforms</h2>')
    out = out.replace('Information on this page was provided by the company and, where noted, drawn from public records.',
                      'Information on this page was compiled from public records and news reports, listed under the sources, and will be updated with the State Government\'s own brief.')
    out = out.replace('本页信息由企业提供，部分来自公开记录，', '本页信息根据公开记录和新闻报道编制（见来源列表），并将根据州政府提供的资料更新，')
    out = out.replace('not an endorsement of the company or its project by RMAFC', 'not an endorsement of the State or its projects by RMAFC')
    out = _re.sub(r'(<p class="illus"[^>]*data-zh=")[^"]*(">)[^<]*(</p>)', lambda m: m.group(1) + illus_zh + m.group(2) + illus_en + m.group(3), out, count=1)
    out = out.replace('"@type": "Organization"', '"@type": "GovernmentOrganization"')
    anchor = '<section>\n  <div class="wrap cols">'
    assert anchor in out
    out = out.replace(anchor, sec + '\n' + anchor, 1)
    out = out.replace('</style>', CN_CSS, 1)
    out = add_gate(out, T['slug'], COMPANY_GATE)
    open(os.path.join(OUT, T['slug'] + '.html'), 'w').write(out)
    print('   ' + T['slug'], len(out))

# =====================================================================
# Akwa Ibom
# =====================================================================
AK = dict(slug='akwa-ibom-state', name='Akwa Ibom State Government', zh='尼日利亚阿夸伊博姆州政府',
  kicker=('Ibom Deep Seaport · Ibom Industrial City · Liberty Free Zone · gas industry', '伊博姆深水港 · 伊博姆工业城 · 利伯蒂自由区 · 天然气工业'),
  lede=("Nigeria's second-largest oil-producing state and the shore base of its offshore industry. Akwa Ibom brings to Beijing a port and industry platform built around the Ibom Deep Seaport and Ibom Industrial City, the Liberty Oil and Gas Free Zone, and gas-based industry at Ikot Abasi and Eastern Obolo.",
        '尼日利亚第二大产油州，也是其海上油气产业的岸上基地。阿夸伊博姆州携以伊博姆深水港和伊博姆工业城为核心的港口与产业平台、利伯蒂油气自由区，以及伊科特阿巴西和东奥博洛的天然气化工产业赴京推介。'),
  facts=[('Government', '政府', 'Akwa Ibom State Government, South-South Nigeria (Niger Delta)', '尼日利亚南南地区（尼日尔三角洲）阿夸伊博姆州政府'),
         ('Governor', '州长', 'Pastor Umo Eno', 'Umo Eno牧师'),
         ('Oil and gas output', '油气产量', '60.32 million barrels of oil and 211.9 bscf of gas, November 2023 to September 2024; second among the states (NUPRC)', '2023年11月至2024年9月产油6,032万桶、产气2,119亿标准立方英尺，居各州第二（NUPRC）'),
         ('Offshore operator', '海上作业者', 'Seplat Energy Producing Nigeria Unlimited, formerly Mobil Producing Nigeria, including OML 104 (Yoho and Awawa fields)', 'Seplat Energy Producing Nigeria Unlimited（原美孚尼日利亚生产公司），包括OML 104区块（Yoho和Awawa油田）'),
         ('Flagship', '旗舰项目', 'Ibom Deep Seaport, inside the planned Ibom Industrial City of about 14,500 hectares', '伊博姆深水港，位于规划约1.45万公顷的伊博姆工业城内'),
         ('Free zone', '自由区', 'Liberty Oil and Gas Free Zone, regulated by the federal Oil and Gas Free Zones Authority (OGFZA)', '利伯蒂油气自由区，由联邦油气自由区管理局（OGFZA）监管'),
         ('Investment desk', '投资服务窗口', 'Akwa Ibom Investment Corporation (AKICORP); Ministry of Special Duties and Ibom Deep Seaport', '阿夸伊博姆投资公司（AKICORP）；特别事务与伊博姆深水港部')],
  about=[("Akwa Ibom produced 60.32 million barrels of oil and 211.9 billion standard cubic feet of gas between November 2023 and September 2024, second only to Delta State, according to NUPRC. Most of it comes from shallow-water fields offshore, operated since early 2025 by Seplat Energy after it acquired Mobil Producing Nigeria. The State is also a major recipient of the 13 percent derivation fund.",
          '据NUPRC数据，2023年11月至2024年9月阿夸伊博姆州产油6,032万桶、产气2,119亿标准立方英尺，仅次于三角洲州。其产量主要来自海上浅水油田，自2025年初起由收购美孚尼日利亚生产公司的Seplat Energy运营。该州也是13%资源来源地分成基金的主要受益州之一。'),
         ("Upstream licences are awarded federally, so the State does not offer oil blocks. What it brings to Beijing is the infrastructure and industry around the resource: a deep seaport with liquid-bulk terminals for crude oil and LNG, an industrial city and free zone next to it, and gas-based projects already in development by federal and private partners, including an LNG plant and an ammonia and fertiliser platform.",
          '上游许可证由联邦政府授予，因此州政府不出让油气区块。其赴京推介的是资源周边的基础设施与产业：设有原油和液化天然气液体散货码头的深水港、毗邻的工业城和自由区，以及联邦和私营合作方正在开发的天然气项目，包括一座液化天然气工厂和一个合成氨与化肥平台。'),
         ("Status varies by project and is shown on each card. Figures are taken from public records and news reports and have not yet been confirmed by the State Government for this page.",
          '各项目进展不一，详见各项目卡片。相关数据取自公开记录和新闻报道，尚未经州政府为本页确认。')],
  seeking=[('Port developers, EPC contractors and terminal operators for phase 1 of the Ibom Deep Seaport: dredging, breakwater and terminals, including liquid bulk for crude oil and LNG', '伊博姆深水港一期的港口开发商、EPC承包商及码头运营商：疏浚、防波堤及码头建设，包括原油和液化天然气液体散货码头'),
           ('Industrial tenants for Ibom Industrial City: petrochemicals, gas-based manufacturing, fabrication and logistics', '伊博姆工业城的入园企业：石化、天然气制造、装备制造及物流'),
           ('Lenders and equipment suppliers for gas projects in the Liberty Free Zone, including the 200 MMscf/d Ibom LNG plant', '利伯蒂自由区天然气项目的贷款方和设备供应商，包括日处理2亿立方英尺的伊博姆液化天然气项目'),
           ('EPC and supply partners for the NSIA and OCP ammonia and fertiliser platform at Ikot Abasi', '伊科特阿巴西NSIA与OCP合成氨及化肥平台的EPC和供应合作伙伴'),
           ('Oilfield service and marine logistics companies supporting offshore operators', '服务海上作业者的油田服务和海事物流企业')],
  docs=[],
  sources=[('NUPRC oil production by state, Nov 2023 to Sep 2024 (via Legit.ng)', 'https://www.legit.ng/business-economy/energy/1667969-delta-state-leads-oil-production-nigeria-100m-barrels-11-months-list-emerges'),
           ('Nairametrics: FG approves $2bn first phase of $4.6bn Ibom Deep Seaport', 'https://nairametrics.com/2020/12/20/fg-approves-2-billion-for-first-phase-of-4-6-billion-ibom-deep-seaport/'),
           ('BusinessDay: prospects for the take-off of Ibom Deep Seaport', 'https://businessday.ng/insight-2/article/prospects-for-the-take-off-of-ibom-deep-sea-port/'),
           ('The Guardian: Ibom Deep Seaport MoU with Interaf Group', 'https://guardian.ng/news/ibom-deep-seaport-project-advances-with-new-mou-in-uyo/'),
           ('The Guardian: Ibom LNG and Afreximbank', 'https://guardian.ng/?p=2963543'),
           ('NSIA: Multi-Purpose Industrial Platform project', 'https://nsia.com.ng/portfolio/multi-purpose-industrial-platform-project'),
           ('Akwa Ibom State Government: investment opportunities', 'https://akwaibomstate.gov.ng/investment/')])

RICH['akwa-ibom-state'] = dict(status='state', order=99,
  stats=[(dict(t='60.3m bbl'), 'Crude output, Nov 2023 to Sep 2024', '原油产量（2023年11月至2024年9月）'),
         (dict(t='211.9 bscf'), 'Gas output, same period', '天然气产量（同期）'),
         (dict(n=200, suf=' MMscfd'), 'Ibom LNG design throughput', '伊博姆液化天然气设计处理量'),
         (dict(t='14,500 ha'), 'Ibom Industrial City', '伊博姆工业城')],
  timeline=[('2020', 'Federal Executive Council approves phase 1 of the Ibom Deep Seaport, US$2.016bn of a US$4.6bn total (December)', '联邦执行委员会批准伊博姆深水港一期，投资20.16亿美元，总投资46亿美元（12月）'),
            ('2021', 'NSIA, OCP Africa and the State sign agreements for an ammonia and fertiliser platform (March)', 'NSIA、OCP非洲公司与州政府签署合成氨及化肥平台协议（3月）'),
            ('2025', 'Seplat Energy takes over Mobil Producing Nigeria\'s offshore assets', 'Seplat Energy接管美孚尼日利亚生产公司的海上资产'),
            ('2026', 'Seaport MoU with Interaf Group Consortium (January); feasibility report delivered (April); Yoho platform restarted (September)', '与Interaf集团财团签署深水港谅解备忘录（1月）；可行性研究报告交付（4月）；Yoho平台恢复生产（9月）'),
            ('2026', 'Presidential approval for the seaport announced; Afreximbank advisory for Ibom LNG; NSIA and OCP meet the Governor ahead of construction (November)', '总统宣布批准深水港；非洲进出口银行担任伊博姆液化天然气融资顾问；NSIA与OCP在开工前拜会州长（11月）'),
            ('Next', 'Preferred bidders for the seaport; financial close for Ibom LNG', '确定深水港优先投标人；伊博姆液化天然气实现融资关闭')],
  locs=[(4.66, 8.25, 'Ibaka, Mbo: Ibom Deep Seaport and Ibom Industrial City', '姆博县伊巴卡：伊博姆深水港及伊博姆工业城'),
        (4.55, 7.72, 'Eastern Obolo: Ibom LNG, in the Liberty Free Zone', '东奥博洛：伊博姆液化天然气，位于利伯蒂自由区'),
        (4.57, 7.56, 'Ikot Abasi: NSIA and OCP ammonia and fertiliser platform', '伊科特阿巴西：NSIA与OCP合成氨及化肥平台'),
        (4.56, 7.99, 'Ibeno: Qua Iboe crude oil export terminal', '伊贝诺：夸伊博原油出口码头'),
        (4.20, 7.85, 'Offshore: shallow-water fields including OML 104', '海上：包括OML 104在内的浅水油田'),
        (5.04, 7.92, 'Uyo: state capital and investment desk', '乌约：州首府及投资服务窗口')],
  focus_head=('Investment platforms', '投资平台', 'Four platforms Akwa Ibom brings to Beijing', '阿夸伊博姆州赴京推介的四大平台'),
  focus=[
    dict(place=('Ibaka, Mbo', '姆博县伊巴卡'), title=('Ibom Deep Seaport and Ibom Industrial City', '伊博姆深水港与伊博姆工业城'),
         desc=('A deep-water transshipment port for West and Central Africa, designed together with an industrial city and free zone.', '面向西非和中非的深水转运港，与工业城和自由区统一规划。'),
         rows=[('Design', '设计', 'Approach channel over 18 m deep, berths over 16 m, 7.5 km of quay', '进港航道水深逾18米，泊位水深逾16米，码头岸线7.5公里'),
               ('Terminals', '码头', 'Container, dry bulk and liquid bulk, including crude oil and LNG', '集装箱、干散货及液体散货，包括原油和液化天然气'),
               ('Cost', '投资', 'Phase 1 US$2.016bn of US$4.6bn; structured 60 percent private', '一期20.16亿美元，总投资46亿美元；私营资本占60%'),
               ('Partners', '合作方', 'MoU with Interaf Group Consortium (January 2026)', '与Interaf集团财团签署谅解备忘录（2026年1月）')],
         status=('Feasibility report delivered; presidential approval announced in November 2026; preferred bidders being identified', '可行性研究报告已交付；2026年11月总统宣布批准；正在确定优先投标人')),
    dict(place=('Eastern Obolo', '东奥博洛'), title=('Liberty Free Zone and Ibom LNG', '利伯蒂自由区与伊博姆液化天然气'),
         desc=('A federally regulated oil and gas free zone, home to a planned LNG plant for domestic supply and export.', '联邦监管的油气自由区，规划建设一座兼顾国内供应和出口的液化天然气工厂。'),
         rows=[('Regulator', '监管机构', 'Oil and Gas Free Zones Authority (OGFZA)', '油气自由区管理局（OGFZA）'),
               ('Ibom LNG', '伊博姆液化天然气', '200 MMscf/d, by Ibom LNG and Logistics Base Limited, with an establishment licence', '日处理2亿立方英尺，由Ibom LNG and Logistics Base Limited开发，已获建设许可'),
               ('Financing', '融资', 'Afreximbank financial adviser; target US$1.5bn', '非洲进出口银行担任融资顾问；目标15亿美元')],
         status=('Before financial close (November 2026)', '尚未实现融资关闭（2026年11月）')),
    dict(place=('Ikot Abasi', '伊科特阿巴西'), title=('Ammonia and fertiliser platform', '合成氨与化肥平台'),
         desc=('A joint venture of the Nigeria Sovereign Investment Authority and Morocco\'s OCP to turn Nigerian gas into ammonia and phosphate fertiliser.', '尼日利亚主权投资局与摩洛哥OCP集团的合资项目，将尼日利亚天然气转化为合成氨和磷肥。'),
         rows=[('Capacity', '产能', '1.5 million tonnes of ammonia a year, in two phases', '年产合成氨150万吨，分两期建设'),
               ('Investment', '投资', 'US$1.4bn for phase 1, on a 250-hectare site', '一期14亿美元，占地250公顷'),
               ('Gas', '气源', 'Supply assurance from NNPC', '由尼日利亚国家石油公司提供供气保障')],
         status=('NSIA and OCP met the Governor ahead of construction (November 2026)', 'NSIA与OCP在开工前拜会州长（2026年11月）')),
    dict(place=('Offshore and Ibeno', '海上及伊贝诺'), title=('Upstream and services base', '上游与服务基地'),
         desc=('The shore base for one of Nigeria\'s largest offshore producing areas, with the Qua Iboe export terminal at Ibeno.', '尼日利亚最大海上产区之一的岸上基地，伊贝诺设有夸伊博出口码头。'),
         rows=[('Operator', '作业者', 'Seplat Energy, with fields including Yoho and Awawa on OML 104', 'Seplat Energy，包括OML 104区块的Yoho和Awawa油田'),
               ('Opportunity', '机会', 'Oilfield services, fabrication, marine logistics and local content', '油田服务、装备制造、海事物流及本地化成分'),
               ('Licensing', '许可', 'Federal, through NUPRC', '联邦层面，由NUPRC负责')],
         status=('Producing', '在产'))])

IMAGES['akwa-ibom-state'] = [('/assets/exhibitors/akwa-ibom-lng-carrier.jpg', 'The NLNG carrier LNG Akwa Ibom (photo: Carlos Teixidor Cadenas, CC BY 4.0)', 'NLNG液化天然气运输船“LNG Akwa Ibom”号（图片：Carlos Teixidor Cadenas，CC BY 4.0）'),
                             ('/assets/exhibitors/akwa-ibom-ibom-air-hangar.jpg', 'Ibom Air aircraft in the hangar at Victor Attah International Airport, Uyo (photo: Utibe Noah Silas, CC BY-SA 4.0)', '乌约维克多·阿塔国际机场机库内的伊博姆航空客机（图片：Utibe Noah Silas，CC BY-SA 4.0）')]
CHAIN['akwa-ibom-state'] = ['upstream', 'gas', 'downstream', 'services']

_ak_steps = _steps([('done', 'Phase 1 approved, US$2.016bn (2020)', '一期获批，20.16亿美元（2020年）'), ('done', 'Consortium MoU (Jan 2026)', '财团谅解备忘录（2026年1月）'),
                    ('done', 'Feasibility report (Apr 2026)', '可行性研究报告（2026年4月）'), ('done', 'Presidential approval (Nov 2026)', '总统批准（2026年11月）'),
                    ('now', 'Preferred bidders', '确定优先投标人'), ('next', 'Dredging, breakwater, first terminals', '疏浚、防波堤及首批码头')])
_ak_cap = _hbars([('Ibom Deep Seaport, phase 1', '伊博姆深水港一期', 2016, 'acc'), ('Ibom LNG, financing target', '伊博姆液化天然气融资目标', 1500, 'peer'),
                  ('Ammonia and fertiliser, phase 1', '合成氨与化肥一期', 1400, 'peer')], 2100, '', '', w=300, lab=230, fmt='US${:,.0f}m', zfmt='{:,.0f}百万美元')
AK_SEC = f'''<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="数据">In numbers</span>
<h2 data-zh="阿夸伊博姆州的油气地位与项目规模">Akwa Ibom's output and the scale of its projects</h2>
<p class="kl" data-zh="阿夸伊博姆州产量居各州第二，三项旗舰项目合计约49亿美元。">Akwa Ibom is the second-largest producing state, and its three flagship projects add up to about US$4.9bn.</p>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="原油产量（按州），2023年11月至2024年9月">Crude output by state, Nov 2023 to Sep 2024</h3>{NUPRC_BARS('ak')}<p class="small" data-zh="百万桶。来源：NUPRC。阿比亚州为另一家州政府首席赞助商。">Million barrels. Source: NUPRC. Abia, also a State Principal Sponsor, shown for comparison.</p></div>
<div class="kcard reveal"><h3 data-zh="旗舰项目投资规模">Flagship projects, capital</h3>{_ak_cap}<p class="small" data-zh="深水港为已获批一期投资；液化天然气为融资目标；化肥为一期投资。">Seaport: approved phase 1 cost. LNG: financing target. Fertiliser: phase 1 investment.</p></div>
</div>
<div class="kcard reveal"><h3 data-zh="伊博姆深水港进展">Ibom Deep Seaport, where it stands</h3>{_ak_steps}</div>
</div></section>'''

_state_page(AK, '/assets/partners/akwa-ibom-logo.png', 96,
            'Photographs from Wikimedia Commons, credited in each caption. They will be replaced with the State\'s own images once supplied.',
            '照片来自维基共享资源，出处见各图说明；州政府提供实景照片后将予以替换。', AK_SEC)

# =====================================================================
# Abia
# =====================================================================
AB = dict(slug='abia-state', name='Abia State Government', zh='尼日利亚阿比亚州政府',
  kicker=('Owaza gas · Abia Industrial Innovation Park · modular refining · well re-entry', '奥瓦扎天然气 · 阿比亚工业创新园 · 模块化炼油 · 油井复产'),
  lede=("An oil and gas producing state in South-East Nigeria, between Port Harcourt and the manufacturing city of Aba. Abia brings to Beijing a gas-powered industrial park at Owaza, a 10,000 barrel-a-day modular refinery, gas utilisation projects and a programme to bring capped oil wells back into production.",
        '位于尼日利亚东南部的油气生产州，地处哈科特港与制造业城市阿巴之间。阿比亚州携奥瓦扎天然气动力工业园、日产1万桶的模块化炼油厂、天然气利用项目及封存油井复产计划赴京推介。'),
  facts=[('Government', '政府', 'Abia State Government, South-East Nigeria', '尼日利亚东南部阿比亚州政府'),
         ('Governor', '州长', 'Dr Alex Otti', 'Alex Otti博士'),
         ('Oil output', '原油产量', '3.41 million barrels, November 2023 to September 2024 (NUPRC)', '2023年11月至2024年9月产油341万桶（NUPRC）'),
         ('Producing area', '产区', 'Ukwa West and Ukwa East, around Owaza: the State\'s only oil-producing area', '奥瓦扎周边的乌克瓦西区和乌克瓦东区，为该州唯一产油区'),
         ('Flagship', '旗舰项目', 'Abia Industrial Innovation Park (AIIP), Owaza, about 2,000 hectares; estimated cost over US$1.3bn', '奥瓦扎阿比亚工业创新园（AIIP），约2,000公顷，估算投资逾13亿美元'),
         ('Refining', '炼油', '10,000 bpd modular refinery by H.I.S. Refinery and Petrochemical (HSI Energies), federally approved in March 2025', 'H.I.S.炼油石化公司（HSI Energies）日产1万桶模块化炼油厂，2025年3月获联邦批准'),
         ('Gas', '天然气', 'Proven commercial gas at Owaza; a 14.13 MMscf/d CNG mother station proposed', '奥瓦扎已探明商业性天然气；拟建日处理1,413万立方英尺的压缩天然气母站'),
         ('Investment desk', '投资服务窗口', 'Ministry of Petroleum and Mineral Resources; ASOPADEC for host communities', '石油与矿产资源部；东道社区事务由阿比亚州产油区发展委员会（ASOPADEC）负责')],
  about=[("Abia produced 3.41 million barrels of oil between November 2023 and September 2024, according to NUPRC, from fields in Ukwa West and Ukwa East. It is a small producer next to Akwa Ibom, but Owaza holds proven commercial gas reserves, and the State has said it has more than 100 capped oil wells it wants back in production.",
          '据NUPRC数据，2023年11月至2024年9月阿比亚州乌克瓦西区和乌克瓦东区油田产油341万桶。与阿夸伊博姆州相比产量较小，但奥瓦扎拥有已探明的商业性天然气储量，州政府表示境内有逾100口封存油井有待恢复生产。'),
         ("The State's plan is to process that oil and gas locally. It has acquired land at Owaza for the Abia Industrial Innovation Park, designed as a gas-powered industrial area for refining, petrochemicals, fertiliser and logistics, and is building the 11.1 km Obehie–Umudobia–Owaza road to reach it. Upstream licences remain federal, through NUPRC; the State's role is land, infrastructure, approvals and a minority stake through its own vehicle.",
          '州政府的规划是就地加工油气。已在奥瓦扎征地建设阿比亚工业创新园，定位为涵盖炼油、石化、化肥和物流的天然气动力工业区，并正修建11.1公里的奥贝希—乌穆多比亚—奥瓦扎公路通往园区。上游许可证仍由联邦NUPRC负责；州政府的职能是提供土地、基础设施、审批支持，并通过自有平台持有少数股权。'),
         ("Status varies by project and is shown on each card. Figures are taken from public records and news reports and have not yet been confirmed by the State Government for this page.",
          '各项目进展不一，详见各项目卡片。相关数据取自公开记录和新闻报道，尚未经州政府为本页确认。')],
  seeking=[('Tenants and EPC partners for the Abia Industrial Innovation Park: petrochemicals, fertiliser, gas processing and logistics', '阿比亚工业创新园的入园企业及EPC合作伙伴：石化、化肥、天然气处理及物流'),
           ('Technical and equity partners for the modular refinery, planned to grow from 10,000 to 30,000 bpd', '模块化炼油厂的技术和股权合作伙伴，规划由日产1万桶扩建至3万桶'),
           ('Gas developers and buyers for CNG, LPG and gas-to-power from Owaza gas', '利用奥瓦扎天然气开发压缩天然气、液化石油气及燃气发电的开发商和买家'),
           ('Investors for the 35 percent stake open in the State\'s well re-entry vehicle, subject to NUPRC approvals', '州油井复产平台中开放的35%股权的投资方，须经NUPRC批准'),
           ('Rig, workover and wellhead service companies for capped-well re-entry', '封存油井复产所需的钻机、修井及井口服务企业')],
  docs=[],
  sources=[('NUPRC oil production by state, Nov 2023 to Sep 2024 (via Legit.ng)', 'https://www.legit.ng/business-economy/energy/1667969-delta-state-leads-oil-production-nigeria-100m-barrels-11-months-list-emerges'),
           ('Vanguard: FG approves modular refinery for Abia', 'https://www.vanguardngr.com/2025/03/fg-approves-modular-refinery-for-abia-gov-otti/'),
           ('Premium Times: Abia govt set to boost oil production capacity', 'https://www.premiumtimesng.com/regional/ssouth-east/768549-abia-govt-set-to-boost-oil-production-capacity.html'),
           ('SweetCrude: NCDMB and Gov Otti meet over US$1.3bn oil and gas park', 'https://sweetcrudereports.com/ncdmb-gov-otti-meet-over-1-3bn-oil-gas-park/'),
           ('Gazette: Gov Otti backs US$13.1m CNG project', 'https://gazettengr.com/gov-otti-backs-establishment-of-13-1-million-cng-project-in-abia/'),
           ('Hallmark: construction of Abia modular refinery', 'https://hallmarknews.com/?p=129940')])

RICH['abia-state'] = dict(status='state', order=99,
  stats=[(dict(t='3.41m bbl'), 'Crude output, Nov 2023 to Sep 2024', '原油产量（2023年11月至2024年9月）'),
         (dict(t='2,000 ha'), 'Abia Industrial Innovation Park', '阿比亚工业创新园'),
         (dict(t='10,000 bpd'), 'Modular refinery, phase 1', '模块化炼油厂一期'),
         (dict(t='100+'), 'Capped oil wells to re-enter', '待复产封存油井')],
  timeline=[('2023', 'State announces the industrial park and a modular refinery for Ukwa West (July)', '州政府宣布在乌克瓦西区建设工业园和模块化炼油厂（7月）'),
            ('2024', 'Governor meets NCDMB on its participation in the US$1.3bn park (September)', '州长与NCDMB会面，商讨其参与13亿美元工业园（9月）'),
            ('2025', 'Well re-entry vehicle approved: 40% State, 25% PETAN, 35% open; land compensation paid (January)', '油井复产平台获批：州政府40%、PETAN 25%、35%对外开放；征地补偿完成（1月）'),
            ('2025', 'Federal approval for the HSI modular refinery inside the park; Owaza access road flagged off (March)', 'HSI模块化炼油厂获联邦批准落户园区；奥瓦扎进园公路开工（3月）'),
            ('2026', 'Earthoc Group proposes a 14.13 MMscf/d CNG mother station at Owaza (July); Governor pledges faster park construction (October)', 'Earthoc集团提议在奥瓦扎建设日处理1,413万立方英尺压缩天然气母站（7月）；州长承诺加快园区建设（10月）'),
            ('Next', 'Refinery construction in phases; tenants for the park; NUPRC and NNPC approvals for well re-entry', '炼油厂分期建设；园区招商；油井复产取得NUPRC和NNPC批准')],
  locs=[(4.97, 7.23, 'Owaza, Ukwa West: industrial park, modular refinery and CNG station', '乌克瓦西区奥瓦扎：工业园、模块化炼油厂及压缩天然气站'),
        (5.11, 7.37, 'Aba: commercial and manufacturing city', '阿巴：商业和制造业城市'),
        (5.53, 7.49, 'Umuahia: state capital', '乌穆阿希亚：州首府')],
  focus_head=('Investment platforms', '投资平台', 'Four platforms Abia brings to Beijing', '阿比亚州赴京推介的四大平台'),
  focus=[
    dict(place=('Owaza, Ukwa West', '乌克瓦西区奥瓦扎'), title=('Abia Industrial Innovation Park', '阿比亚工业创新园'),
         desc=('A gas-powered industrial area on the State\'s oil and gas acreage, within reach of Aba and Port Harcourt.', '位于州内油气产区的天然气动力工业区，邻近阿巴和哈科特港。'),
         rows=[('Size', '规模', 'About 2,000 hectares; land acquired and compensation paid', '约2,000公顷；已完成征地和补偿'),
               ('Uses', '定位', 'Refining, petrochemicals, fertiliser, energy, logistics and housing', '炼油、石化、化肥、能源、物流及住宅'),
               ('Cost', '投资', 'Estimated over US$1.3bn', '估算逾13亿美元'),
               ('Access', '交通', '11.1 km Obehie–Umudobia–Owaza road', '11.1公里奥贝希—乌穆多比亚—奥瓦扎公路')],
         status=('Site works under way; State pledged to accelerate construction (October 2026)', '场地工程进行中；州政府承诺加快建设（2026年10月）')),
    dict(place=('AIIP, Owaza', '奥瓦扎工业创新园'), title=('Modular refinery', '模块化炼油厂'),
         desc=('The park\'s first major industrial project, built by a private developer.', '园区首个重大产业项目，由私营开发商建设。'),
         rows=[('Capacity', '产能', '10,000 bpd, planned to grow to 30,000 bpd', '日产1万桶，规划扩至3万桶'),
               ('Developer', '开发商', 'H.I.S. Refinery and Petrochemical Company (HSI Energies)', 'H.I.S.炼油石化公司（HSI Energies）'),
               ('Jobs', '就业', 'About 1,000 direct', '直接就业约1,000人')],
         status=('Federally approved March 2025; construction in phases', '2025年3月获联邦批准；分期建设')),
    dict(place=('Owaza', '奥瓦扎'), title=('Gas utilisation', '天然气利用'),
         desc=('Owaza has proven commercial gas, with exploration and production by several companies.', '奥瓦扎已探明商业性天然气，多家公司正在开展勘探和生产。'),
         rows=[('Project', '项目', 'CNG mother station, 14.13 MMscf/d, US$13.1m, by Earthoc Group', 'Earthoc集团压缩天然气母站，日处理1,413万立方英尺，投资1,310万美元'),
               ('Structure', '模式', 'Public-private partnership, about 5 hectares inside the park', '公私合营，园区内约5公顷用地'),
               ('Further uses', '其他用途', 'LPG, gas-to-power, fertiliser feedstock', '液化石油气、燃气发电、化肥原料')],
         status=('Proposed (July 2026)', '已提出（2026年7月）')),
    dict(place=('Ukwa West and Ukwa East', '乌克瓦西区及东区'), title=('Capped-well re-entry', '封存油井复产'),
         desc=('A State vehicle to bring capped wells back into production with private partners.', '由州政府平台联合私营伙伴推动封存油井恢复生产。'),
         rows=[('Wells', '油井', 'More than 100 capped wells, according to the State', '据州政府，逾100口封存油井'),
               ('Ownership', '股权', '40% State, 25% PETAN, 35% open to investors', '州政府40%、PETAN 25%、35%对外开放'),
               ('Approvals', '审批', 'NUPRC and NNPC', 'NUPRC及尼日利亚国家石油公司')],
         status=('State engaging NNPC and NUPRC', '州政府正与尼日利亚国家石油公司和NUPRC对接'))])

IMAGES['abia-state'] = [('/assets/exhibitors/abia-aba-aerial.jpg', 'Aba, the State\'s commercial and manufacturing city, from the air (photo: Casattv, CC BY-SA 4.0)', '阿比亚州商业和制造业城市阿巴鸟瞰（图片：Casattv，CC BY-SA 4.0）'),
                        ('/assets/exhibitors/abia-ariaria-market.jpg', 'Ariaria Market, Aba (photo: VenturesAfricaNG, CC BY-SA 3.0)', '阿巴阿里亚里亚市场（图片：VenturesAfricaNG，CC BY-SA 3.0）')]
CHAIN['abia-state'] = ['upstream', 'gas', 'downstream']

_ab_own = ('<div role="img" aria-label="Well re-entry vehicle: 40% State, 25% PETAN, 35% open to investors" style="display:flex;height:44px;border-radius:6px;overflow:hidden;font-size:12.5px;font-weight:700;color:#fff;white-space:nowrap">'
           '<div style="flex:40;background:var(--accent);display:flex;align-items:center;padding:0 8px" data-zh="州政府 40%">State 40%</div>'
           '<div style="flex:25;background:#8fa3b8;display:flex;align-items:center;padding:0 8px">PETAN 25%</div>'
           '<div style="flex:35;background:#c99a3b;display:flex;align-items:center;padding:0 8px" data-zh="开放 35%">Open 35%</div></div>'
           '<p class="small" style="margin-top:10px" data-zh="州政府、PETAN集团及开放给其他投资方的股权比例（2025年1月州执行委员会批准）。">State, PETAN group, and the share open to other investors, as approved by the State Executive Council in January 2025.</p>')
_ab_ref = _hbars([('Phase 1', '一期', 10000, 'acc'), ('Planned expansion', '规划扩建', 30000, 'peer')], 30000, ' bpd', '桶/日', w=330, lab=130, fmt='{:,.0f}')
_ab_steps = _steps([('done', 'Park and refinery announced (2023)', '宣布建设园区和炼油厂（2023年）'), ('done', 'Land compensation paid (Jan 2025)', '征地补偿完成（2025年1月）'),
                    ('done', 'Refinery approved (Mar 2025)', '炼油厂获批（2025年3月）'), ('now', 'Site works and access road', '场地工程及进园公路'),
                    ('next', 'Refinery and first tenants', '炼油厂及首批入园企业')])
AB_SEC = f'''<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="数据">In numbers</span>
<h2 data-zh="阿比亚州：小产量，大加工规划">Abia: modest output, a processing plan</h2>
<p class="kl" data-zh="阿比亚州原油产量远低于主要产油州，因此其战略重点是就地加工油气，并恢复封存油井生产。">Abia produces far less than the large producing states, so its strategy is to process its oil and gas locally and bring capped wells back on stream.</p>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="原油产量（按州），2023年11月至2024年9月">Crude output by state, Nov 2023 to Sep 2024</h3>{NUPRC_BARS('ab')}<p class="small" data-zh="百万桶。来源：NUPRC。阿夸伊博姆州为另一家州政府首席赞助商。">Million barrels. Source: NUPRC. Akwa Ibom, also a State Principal Sponsor, shown for comparison.</p></div>
<div class="kcard reveal"><h3 data-zh="模块化炼油厂产能">Modular refinery capacity</h3>{_ab_ref}<p class="small" data-zh="扩建计划见公开报道，尚未确定时间表。">Expansion as reported; no timetable set.</p></div>
</div>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="油井复产平台">Well re-entry vehicle</h3>{_ab_own}</div>
<div class="kcard reveal"><h3 data-zh="工业创新园进展">Industrial park, where it stands</h3>{_ab_steps}</div>
</div>
</div></section>'''

_state_page(AB, '/assets/partners/abia-logo.png', 96,
            'Photographs from Wikimedia Commons, credited in each caption. They will be replaced with the State\'s own images once supplied.',
            '照片来自维基共享资源，出处见各图说明；州政府提供实景照片后将予以替换。', AB_SEC,
            cities=[('Owerri', '奥韦里', 5.48, 7.03), ('Uyo', '乌约', 5.04, 7.92), ('Eket', '埃凯特', 4.64, 7.92)])
