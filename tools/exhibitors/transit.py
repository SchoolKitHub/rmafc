# Transit Oil Nigeria Ltd page (/transit-oil): registered 22 Dec 2026 (RMAFC26-5647).
# Built with the company page template plus a custom "where Kudo stands" visual section.
# Run from the end of gen.py (exec'd in its globals). Not part of the 15-company showcase.
import re as _re

T = dict(slug='transit-oil', name='Transit Oil Nigeria Limited', zh='Transit Oil尼日利亚有限公司',
  own_photos='images',
  kicker=('Upstream · Shallow-water marginal field', '上游 · 浅水边际油田'),
  lede=('An indigenous Nigerian oil company holding 100% of the Kudo field, a shallow-water marginal field carved out of OML 89, and seeking a joint-venture partner to develop it to about 6,000 barrels a day.',
        '一家尼日利亚本土石油公司，100%持有从OML 89区块划出的浅水边际油田Kudo，现寻求合资合作伙伴，将其开发至日产约6,000桶。'),
  facts=[('Asset', '资产', 'Kudo marginal field, carved out of OML 89', 'Kudo边际油田，划自OML 89区块'),
         ('Licence', '许可证', 'Petroleum Prospecting Licence (PPL) 240, sole risk', '石油勘探许可证（PPL）240，独立风险'),
         ('Interest', '权益', '100%, Transit Oil Nigeria Ltd', '100%，Transit Oil尼日利亚有限公司'),
         ('Licence area', '许可区面积', '19.58 km²', '19.58平方公里'),
         ('Terrain', '地形', 'Niger Delta continental shelf (shallow offshore)', '尼日尔三角洲大陆架（浅海）'),
         ('Licence term', '许可期限', 'Granted 28 June 2022; current term to 27 June 2028', '2022年6月28日授予；现行期限至2028年6月27日'),
         ('Project area', '项目区域', 'Warri LGA, Delta State', '三角洲州瓦里地方政府区'),
         ('Planned capacity', '规划产能', 'About 6,000 barrels a day', '约每日6,000桶'),
         ('Stage', '阶段', 'Feasibility study complete', '可行性研究已完成'),
         ('Capital sought', '融资规模', 'US$200 million', '2亿美元'),
         ('Head office', '总部', 'Maitama, Abuja', '阿布贾迈塔马')],
  about=[('Transit Oil Nigeria Limited is an indigenous company registered under the Companies and Allied Matters Act. It began in petroleum products trading, supply and marine and land logistics, and has moved into exploration and production with the Kudo field.',
          'Transit Oil尼日利亚有限公司是一家依据《公司及相关事务法》注册的尼日利亚本土企业，最初从事石油产品贸易、供应及海陆物流业务，现凭借Kudo油田进入勘探与生产领域。'),
         ('The Nigerian Upstream Petroleum Regulatory Commission (NUPRC) granted Transit Oil Petroleum Prospecting Licence 240 over the Kudo field on 28 June 2022, under the marginal field licensing round. The field covers 19.58 km² on the continental shelf and was carved out of OML 89. The NUPRC concession register lists Transit Oil as the 100% holder, with the current licence term running to 27 June 2028.',
          '2022年6月28日，尼日利亚上游石油监管委员会（NUPRC）通过边际油田许可证招标，向Transit Oil授予Kudo油田第240号石油勘探许可证。该油田位于大陆架，面积19.58平方公里，划自OML 89区块。NUPRC特许权登记册显示Transit Oil为100%持有人，现行许可期限至2028年6月27日。'),
         ('The company reports that its feasibility study for Kudo is complete. It plans production capacity of about 6,000 barrels a day and is seeking a joint-venture partner and US$200 million to take the field through development. The next regulatory steps are approval of a field development plan and conversion of the prospecting licence into a Petroleum Mining Lease.',
          '公司表示，Kudo油田可行性研究已经完成，规划产能约为每日6,000桶，正寻求合资合作伙伴及2亿美元资金，推进油田开发。下一步监管程序为油田开发方案审批，以及将勘探许可证转换为石油开采租约。')],
  seeking=[('A joint-venture partner to develop the Kudo field', 'Kudo油田开发的合资合作伙伴'),
           ('US$200 million in equity or development finance', '2亿美元股权投资或开发融资'),
           ('Offshore drilling and shallow-water facilities contractors', '海上钻井及浅水设施承包商'),
           ('Crude offtake and evacuation partners', '原油承购及外输合作伙伴')],
  docs=[],
  sources=[('NUPRC concession situation, 1 April 2026 (PPL 240)', 'https://www.nuprc.gov.ng/wp-content/uploads/2026/04/NUPRC-Concession-Situation-@-1st-April-2026-V.1.pdf'),
           ('Transit Oil Nigeria Ltd', 'https://www.transitoil.com.ng/')])

STATUS['participant'] = ('Registered participant', '注册参会企业')
ZHT.update({'US$200m': '2亿美元', 'PPL 240': 'PPL 240'})
TRANSIT_GATE = '58b05c5bc1a637939cbb7b9ba88c596af3b71ea009c0403031b979a64686d141'  # code 37876536
RICH['transit-oil'] = dict(gate=TRANSIT_GATE, status='participant', order=98,
  stats=[(dict(n=6000), 'Barrels a day, planned capacity', '规划日产能（桶）'),
         (dict(n=100, suf='%'), 'Interest in PPL 240', 'PPL 240权益'),
         (dict(n=19.58, dec=2, suf=' km²'), 'Licence area', '许可区面积'),
         (dict(t='US$200m'), 'Capital sought', '融资规模')],
  timeline=[('2022', 'NUPRC grants PPL 240 over the Kudo field to Transit Oil (28 June)', 'NUPRC向Transit Oil授予Kudo油田PPL 240（6月28日）'),
            ('2023', 'Transit Oil announces its move into exploration and production with Kudo', 'Transit Oil宣布凭借Kudo油田进入勘探与生产领域'),
            ('2025', 'First licence term ends; tenure now runs to 27 June 2028', '首个许可期届满；现行期限延至2028年6月27日'),
            ('2026', 'Feasibility study complete (company)', '可行性研究完成（企业提供）'),
            ('2027', 'Seeking a joint-venture partner at the Beijing summit', '在北京峰会寻求合资合作伙伴')],
  locs=[(5.30, 5.02, 'Kudo field, OML 89, shallow offshore (indicative location)', 'Kudo油田，OML 89，浅海（示意位置）'),
        (5.52, 5.75, 'Project area: Warri LGA, Delta State', '项目区域：三角洲州瓦里地方政府区')],
  card=('100% of the Kudo shallow-water field', '持有Kudo浅水油田100%权益'))
IMAGES['transit-oil'] = [('/assets/exhibitors/transit-shallow-water-platform.jpg', 'Shallow-water production platform', '浅水生产平台'),
                         ('/assets/exhibitors/transit-jackup-rigs.jpg', 'Jack-up drilling rigs', '自升式钻井平台'),
                         ('/assets/exhibitors/transit-tanker.jpg', 'Crude and products shipping', '原油及成品油运输')]
CHAIN['transit-oil'] = ['upstream']

# ---------- custom visual section: where Kudo stands ----------
def _x(d, x0=40, x1=860, d0=2022 + 5.9/12, d1=2028 + 5.9/12):
    return x0 + (d - d0) / (d1 - d0) * (x1 - x0)
_today, _beijing = 2026 + 11.7/12, 2027 + 2.75/12
_marks = [(2022 + 5.9/12, '28 Jun 2022', '2022年6月28日', 'PPL 240 granted', '授予PPL 240', 'top'),
          (2025 + 5.9/12, '27 Jun 2025', '2025年6月27日', 'First term ended; extended', '首期届满并延期', 'top'),
          (_today, 'Dec 2026', '2026年12月', 'Feasibility study complete', '可行性研究完成', 'bot'),
          (_beijing, 'Mar 2027', '2027年3月', 'Beijing summit', '北京峰会', 'top'),
          (2028 + 5.9/12, '27 Jun 2028', '2028年6月27日', 'Current term ends', '现行期限届满', 'bot')]
_clock = [f'<rect x="40" y="70" width="820" height="18" rx="9" class="trk"/>',
          f'<rect x="40" y="70" width="{_x(_today)-40:.1f}" height="18" rx="9" class="done"/>',
          f'<rect x="{_x(_today):.1f}" y="70" width="{860-_x(_today):.1f}" height="18" rx="9" class="left"/>']
for d, le, lz, te, tz, pos in _marks:
    x = _x(d); anchor = 'start' if x < 100 else ('end' if x > 800 else 'middle')
    ty, ly = (34, 52) if pos == 'top' else (118, 136)
    _clock.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{60 if pos=="top" else 66}" y2="{98 if pos=="bot" else 92}" class="tick"/>')
    _clock.append(f'<text x="{x:.1f}" y="{ty}" text-anchor="{anchor}" class="d" data-zh="{lz}">{le}</text>'
                  f'<text x="{x:.1f}" y="{ly}" text-anchor="{anchor}" class="t" data-zh="{tz}">{te}</text>')
_yrs = ''.join(f'<text x="{_x(y):.1f}" y="160" text-anchor="middle" class="yr">{y}</text>' for y in range(2023, 2029))
CLOCK = (f'<svg viewBox="0 0 900 170" role="img" aria-label="PPL 240 licence term, June 2022 to June 2028: about 75% elapsed by December 2026">'
         + ''.join(_clock) + _yrs + '</svg>')

_steps = [('done', 'Marginal field bid round', '边际油田招标'), ('done', 'PPL 240 granted (2022)', '授予PPL 240（2022年）'),
          ('done', 'Licence extended to 2028', '许可期延至2028年'), ('done', 'Feasibility study complete', '可行性研究完成'),
          ('now', 'Partner and finance', '合作伙伴与融资'), ('next', 'Field development plan approval', '油田开发方案审批'),
          ('next', 'Conversion to a mining lease (PML)', '转换为石油开采租约（PML）'), ('next', 'Development and first oil, ~6,000 bpd', '开发及首油，约6,000桶/日')]
STEPS = '<ol class="ksteps">' + ''.join(
    f'<li class="{s}"><span class="dot"></span><b data-zh="{E(z)}">{E(e)}</b><small data-zh="{"已完成" if s=="done" else ("当前阶段" if s=="now" else "下一步")}">{"Done" if s=="done" else ("Now" if s=="now" else "Next")}</small></li>'
    for s, e, z in _steps) + '</ol>'

# Area comparison: squares scaled by area (side ∝ √area)
_areas = [(('OML 89 lease', 'NNPC 60% / Chevron 40%'), ('OML 89租约', 'NNPC 60% / 雪佛龙 40%'), 303.76, 'base'),
          (('Obira field', 'PPL 239'), ('Obira油田', 'PPL 239'), 35.76, 'peer'),
          (('Kudo field', 'PPL 240, Transit Oil'), ('Kudo油田', 'PPL 240，Transit Oil'), 19.58, 'kudo')]
_s0 = 150 / (303.76 ** 0.5)
_sq, _x0 = [], 20
for le, lz, a, cl in _areas:
    s = _s0 * a ** 0.5
    _sq.append(f'<rect x="{_x0}" y="{170-s:.1f}" width="{s:.1f}" height="{s:.1f}" class="{cl}"/>'
               f'<text x="{_x0}" y="190" class="d" data-zh="{E(lz[0])}">{E(le[0])}</text>'
               f'<text x="{_x0}" y="207" class="t" data-zh="{E(lz[1])}">{E(le[1])}</text>'
               f'<text x="{_x0}" y="{170-s-8:.1f}" class="d">{a:g} km²</text>')
    _x0 += max(s, 150) + 30
AREA = f'<svg viewBox="0 0 {_x0:.0f} 215" role="img" aria-label="Licence areas: OML 89 303.76 square km, Obira 35.76, Kudo 19.58">' + ''.join(_sq) + '</svg>'

# Illustrative gross revenue at 6,000 bpd
_bars, _y = [], 20
for p in (55, 65, 80):
    rev = 6000 * 365 * p / 1e6
    w = rev / 180 * 230
    _bars.append(f'<text x="0" y="{_y+17}" class="t">US${p}/bbl</text><rect x="78" y="{_y}" width="{w:.1f}" height="24" rx="4" class="{"kudo" if p==65 else "peer"}"/>'
                 f'<text x="{78+w+8:.1f}" y="{_y+17}" class="d" data-zh="{rev/100:.2f}亿美元/年">US${rev:.0f}m a year</text>')
    _y += 40
REV = f'<svg viewBox="0 0 440 {_y+5}" role="img" aria-label="Illustrative gross revenue at 6,000 barrels a day: 120, 142 and 175 million US dollars a year at 55, 65 and 80 dollars a barrel">' + ''.join(_bars) + '</svg>'

KSEC = f'''<section class="kudo-viz"><div class="wrap">
<span class="label mono" data-zh="许可证与开发路径">Licence and development path</span>
<h2 data-zh="Kudo油田的进展">Where Kudo stands</h2>
<p class="kl" data-zh="PPL 240现行期限的约四分之三已过。在2028年6月期限届满前，需完成开发方案审批并转换为开采租约。">About three-quarters of the current PPL 240 term has passed. A field development plan and conversion to a mining lease need to come before the term ends in June 2028.</p>
<div class="kcard reveal"><h3 data-zh="许可期限">Licence clock</h3><div class="kscroll">{CLOCK}</div></div>
<div class="kcard reveal"><h3 data-zh="从许可证到首油">From licence to first oil</h3>{STEPS}</div>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="许可区面积对比">Licence area in context</h3>{AREA}<p class="small" data-zh="方块面积按比例绘制。来源：NUPRC特许权登记册。">Squares drawn to scale by area. Source: NUPRC concession register.</p></div>
<div class="kcard reveal"><h3 data-zh="示意性年毛收入（6,000桶/日）">Illustrative gross revenue at 6,000 bpd</h3>{REV}<p class="small" data-zh="按每日6,000桶、全年365天计算，未扣除特许权使用费、税费、运营成本及停产。仅为示意，并非企业预测。">6,000 barrels a day for 365 days, before royalty, tax, operating costs and downtime. Illustrative only; not a company forecast.</p></div>
</div></div></section>'''
KCSS = '''
  .kudo-viz .kl{max-width:760px;color:var(--muted);margin:0 0 22px}
  .kcard{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:20px 22px;margin:0 0 18px}
  .kcard h3{margin:0 0 12px;font-size:15px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
  .kcard svg{width:100%;height:auto;display:block;overflow:visible}
  .kcard svg text{font-family:inherit}
  .kcard .trk{fill:var(--line)} .kcard .done{fill:var(--accent)} .kcard .left{fill:#c99a3b;opacity:.35}
  .kcard .tick{stroke:var(--ink);stroke-width:1.2}
  .kcard .d{font-size:13px;font-weight:700;fill:var(--ink)} .kcard .t{font-size:12.5px;fill:var(--muted)} .kcard .yr{font-size:11.5px;fill:var(--muted)}
  .kcard .base{fill:var(--line)} .kcard .peer{fill:#8fa3b8} .kcard .kudo{fill:var(--accent)}
  .kscroll{overflow-x:auto}
  @media (max-width:820px){.kscroll svg{min-width:700px}.kscroll::after{content:'← scroll →';display:block;text-align:center;font-size:11px;color:var(--muted);margin-top:6px}}
  .kgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px}
  .ksteps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:8px;counter-reset:k}
  .ksteps li{position:relative;padding-top:26px}
  .ksteps li::before{content:"";position:absolute;top:8px;left:0;right:-8px;height:3px;background:var(--line)}
  .ksteps li.done::before,.ksteps li.now::before{background:var(--accent)}
  .ksteps .dot{position:absolute;top:2px;left:0;width:15px;height:15px;border-radius:50%;background:var(--surface);border:3px solid var(--line);box-sizing:border-box}
  .ksteps .done .dot{background:var(--accent);border-color:var(--accent)} .ksteps .now .dot{border-color:#c99a3b;background:#f0cd86}
  .ksteps b{display:block;font-size:13.5px;line-height:1.3;font-weight:600}
  .ksteps small{display:block;margin-top:4px;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
  .ksteps .now small{color:#9a6a12;font-weight:700}
  @media (max-width:820px){.ksteps{grid-template-columns:1fr 1fr;row-gap:16px}.ksteps li::before{display:none}}
</style>'''

out = page(T, 0)
out = _re.sub(r'<nav class="pager">.*?</nav>', '<nav class="pager"><a href="/exhibitors-showcase"><small class="mono" data-zh="← 企业展示">← Company showcase</small><span data-zh="全部参展企业">All companies</span></a>'
              '<a class="nx" href="/opportunities"><small class="mono" data-zh="投资机会 →">Opportunities →</small><span data-zh="全部投资机会">All investment opportunities</span></a></nav>', out, flags=_re.S)
out = _re.sub(r'<div class="crumbs mono">.*?</div>', '<div class="crumbs mono"><a href="/exhibitors-showcase" data-zh="← 企业展示">← Company showcase</a><span class="pos" data-zh="注册参会企业">Registered participant</span></div>', out, count=1, flags=_re.S)
out = out.replace('<span class="tag mono participant"', '<div style="display:inline-block;background:#fff;padding:10px 14px;border-radius:6px;margin:4px 0 16px"><img src="/assets/partners/transit-oil-logo.png" alt="Transit Oil Nigeria Limited logo" style="height:56px;width:auto;display:block"></div><br><span class="tag mono participant"', 1)
out = _re.sub(r'(<p class="illus"[^>]*data-zh=")[^"]*(">)[^<]*(</p>)', r'\1图片来自Transit Oil官方网站（transitoil.com.ng）。\2Images from the Transit Oil website (transitoil.com.ng).\3', out, count=1)
anchor = '<section>\n  <div class="wrap cols">'
assert anchor in out
out = out.replace(anchor, KSEC + '\n' + anchor, 1)
out = out.replace('</style>', KCSS, 1)
out = add_gate(out, T['slug'], TRANSIT_GATE)
open(os.path.join(OUT, T['slug'] + '.html'), 'w').write(out)
print('   transit-oil', len(out))
