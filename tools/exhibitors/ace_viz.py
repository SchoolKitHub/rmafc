# ACE Energy Group page (/ace-energy): richer visuals added on top of the generated page.
# Run from the end of gen.py (exec'd in its globals), after the main loop has written ace-energy.html.
# Uses only figures already on ACE's page (company-supplied); no BlackBird model outputs.
import re as _re

_P = os.path.join(OUT, 'ace-energy.html')
_A = open(_P).read()
_e = E

def _z(en, zh, tag='span', cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c} data-zh="{_e(zh)}">{_e(en)}</{tag}>'

# ---------- 1. How the portfolio fits together (sources → projects → products) ----------
_FLOW = [
  ('flng', ('Gas from NNPC, Chevron-operated and third-party fields', '来自NNPC、雪佛龙作业及第三方油气田的天然气'), ('550 MMscf/d · NNPC terms of reference', '5.5亿立方英尺/日 · NNPC任务书'),
   ('3 MTPA ACE FLNG', '300万吨/年ACE FLNG'), ('Offshore Escravos · 235 MW power barge', '埃斯克拉沃斯近海 · 235兆瓦发电驳船'),
   [('LNG', '液化天然气', '3 MTPA', '300万吨/年'), ('Condensate', '凝析油', '25,000 bopd', '2.5万桶/日'), ('LPG', '液化石油气', '700 t/day', '700吨/日'),
    ('Propane', '丙烷', '350 t/day', '350吨/日'), ('Power to grid', '送入电网', '~100 MW', '约100兆瓦')]),
  ('burutu', ('NNPC gas and equity crude', 'NNPC天然气及权益原油'), ('Terms of reference signed 22 July 2026', '任务书于2026年7月22日签署'),
   ('Burutu Integrated Energy Hub', '布鲁图综合能源枢纽'), ('~1,000 ha free-zone site beside Burutu Port', '布鲁图港旁约1,000公顷自由区场地'),
   [('Euro-V fuels', '欧五燃料', '100,000 bpd', '10万桶/日'), ('LNG', '液化天然气', '2 MTPA', '200万吨/年'), ('Methanol', '甲醇', '2 MTPA', '200万吨/年'),
    ('Power', '电力', '450–500 MW', '450–500兆瓦')]),
  ('ijora', ('Pipeline gas from the Lagos network', '拉各斯管网管道天然气'), ('Separate from the Escravos gas system', '独立于埃斯克拉沃斯供气系统'),
   ('500 MW Ijora Power Barge', '500兆瓦伊乔拉发电驳船'), ('Two 250 MW combined-cycle barges, Ijora Wharf', '两艘250兆瓦联合循环驳船，伊乔拉码头'),
   [('Electricity to Lagos', '向拉各斯供电', '500 MW', '500兆瓦'), ('Grid link', '并网', 'Ijora 132 kV', '伊乔拉132千伏')]),
  ('up', ('Niger Delta swamp and shallow-water fields', '尼日尔三角洲沼泽及浅水油田'), ('Developed with field partners', '与油田合作方共同开发'),
   ('Upstream oil, Phase 1', '上游原油一期'), ('Barge evacuation first, then an FPSO terminal', '先期驳船外输，后建FPSO终端'),
   [('Crude oil', '原油', '25,000 bopd plateau', '稳产2.5万桶/日')]),
]
def _flow_row(k, src, srcn, prj, prjn, outs):
    chips = ''.join(f'<li><b data-zh="{_e(z1)}">{_e(e1)}</b><span data-zh="{_e(z2)}">{_e(e2)}</span></li>' for e1, z1, e2, z2 in outs)
    return (f'<div class="frow {k}"><div class="fsrc">{_z(*src, tag="b")}{_z(*srcn, tag="small")}</div>'
            f'<div class="farr" aria-hidden="true"></div>'
            f'<div class="fprj">{_z(*prj, tag="b")}{_z(*prjn, tag="small")}</div>'
            f'<div class="farr" aria-hidden="true"></div>'
            f'<ul class="fout">{chips}</ul></div>')
FLOW = ('<div class="fhead"><span data-zh="原料">Feedstock</span><span></span><span data-zh="项目">Project</span><span></span><span data-zh="产品与市场">Products and markets</span></div>'
        + ''.join(_flow_row(*r) for r in _FLOW))

# ---------- 2. Delivery timeline (Gantt) ----------
_Y0, _Y1, _L, _R = 2023, 2033, 190, 980
def _gx(y): return _L + (y - _Y0) / (_Y1 - _Y0) * (_R - _L)
_lanes = [
  ('flng', ('3 MTPA ACE FLNG', 'ACE FLNG'), [(2023.1, 2024.95, 'dev', 'Licence; FEED award', '许可；FEED授标'),
       (2024.95, 2027.5, 'feed', 'FEED (Wison)', 'FEED（惠生）'), (2027.5, 2030.4, 'build', 'Fabrication and installation', '建造与安装'), (2030.4, 2033, 'ops', 'Operations', '运营')],
   [(2027.5, 'FID', '最终投资决定'), (2030.4, 'First gas Q2 2030', '2030年二季度首气')]),
  ('ijora', ('500 MW Ijora', '伊乔拉驳船'), [(2026.0, 2027.9, 'dev', 'Term sheets, FID Q4 2027', '条款书，2027年四季度FID'),
       (2027.9, 2029.9, 'build', 'Phase 1 build', '一期建设'), (2029.9, 2033, 'ops', '250 MW operating; Phase 2 build', '250兆瓦运营；二期建设')],
   [(2029.9, '250 MW', '250兆瓦'), (2032.9, '500 MW', '500兆瓦')]),
  ('burutu', ('Burutu hub', '布鲁图枢纽'), [(2026.55, 2033, 'dev', 'Pre-development; units follow in phases', '前期开发；各装置分期建设')],
   [(2026.55, 'NNPC terms of reference', 'NNPC任务书')]),
]
_g = [f'<line x1="{_gx(y):.0f}" x2="{_gx(y):.0f}" y1="18" y2="{40+len(_lanes)*64}" class="grid"/><text x="{_gx(y):.0f}" y="12" text-anchor="middle" class="yr">{y}</text>' for y in range(_Y0, _Y1 + 1)]
_ty = 2026 + 11.7/12
_g.append(f'<line x1="{_gx(_ty):.1f}" x2="{_gx(_ty):.1f}" y1="18" y2="{40+len(_lanes)*64}" class="now"/>'
          f'<text x="{_gx(_ty)+4:.1f}" y="{52+len(_lanes)*64}" class="nowt" data-zh="今天">Today</text>')
_bj = 2027 + 2.75/12
_g.append(f'<line x1="{_gx(_bj):.1f}" x2="{_gx(_bj):.1f}" y1="18" y2="{40+len(_lanes)*64}" class="bj"/>'
          f'<text x="{_gx(_bj)+4:.1f}" y="{66+len(_lanes)*64}" class="bjt" data-zh="北京峰会">Beijing summit</text>')
for i, (k, (le, lz), bars, ms) in enumerate(_lanes):
    y = 34 + i * 64
    _g.append(f'<text x="0" y="{y+20}" class="lane" data-zh="{_e(lz)}">{_e(le)}</text>')
    for a, b, cls, te, tz in bars:
        w = _gx(b) - _gx(a)
        _g.append(f'<rect x="{_gx(a):.1f}" y="{y+4}" width="{w:.1f}" height="24" rx="4" class="{k} {cls}"/>')
        if te and w > 70:
            _g.append(f'<text x="{_gx(a)+7:.1f}" y="{y+21}" class="bt {cls}" data-zh="{_e(tz)}">{_e(te)}</text>')
    for m, te, tz in ms:
        _g.append(f'<path d="M{_gx(m):.1f} {y+30} l6 8 l-12 0 z" class="ms"/><text x="{_gx(m):.1f}" y="{y+50}" text-anchor="middle" class="mlab" data-zh="{_e(tz)}">{_e(te)}</text>')
GANTT = (f'<svg viewBox="0 0 990 {76+len(_lanes)*64}" role="img" aria-label="Delivery timeline 2023 to 2033: FLNG first gas Q2 2030; Ijora 250 MW Q4 2029 and 500 MW Q4 2032; Burutu in pre-development">'
         + ''.join(_g) + '</svg>')

# ---------- 3. Readiness: where each project stands ----------
_READY = [
  ('flng', ('3 MTPA ACE FLNG', '300万吨/年ACE FLNG'), [('done', 'Licence to establish (2023)', '建设许可（2023年）'), ('done', 'NNPC MOU and terms of reference', 'NNPC谅解备忘录及任务书'),
     ('done', 'Afreximbank mandate', '非洲进出口银行委托书'), ('now', 'FEED, closes Q2 2027', 'FEED，2027年二季度完成'), ('next', 'Gas supply and offtake agreements', '供气及承购协议'),
     ('next', 'Final investment decision, 2027', '最终投资决定，2027年'), ('next', 'First gas, Q2 2030', '首气，2030年二季度')]),
  ('ijora', ('500 MW Ijora Power Barge', '500兆瓦伊乔拉发电驳船'), [('done', 'EPC partners: Wison and Siemens Energy', 'EPC合作伙伴：惠生及西门子能源'),
     ('now', 'Power purchase, gas and grid term sheets (Q2 2027)', '购电、供气及并网条款书（2027年二季度）'), ('next', 'Final investment decision, Q4 2027', '最终投资决定，2027年四季度'),
     ('next', '250 MW, Q4 2029', '250兆瓦，2029年四季度'), ('next', '500 MW, Q4 2032', '500兆瓦，2032年四季度')]),
  ('burutu', ('Burutu Integrated Energy Hub', '布鲁图综合能源枢纽'), [('done', 'NNPC feedstock terms of reference (Jul 2026)', 'NNPC原料任务书（2026年7月）'),
     ('now', 'Pre-development', '前期开发'), ('next', 'Feedstock agreements', '原料协议'), ('next', 'Phased final investment decisions', '分期最终投资决定')]),
  ('up', ('Upstream oil, Phase 1', '上游原油一期'), [('done', 'Evacuation and development plan prepared', '外输及开发方案已编制'),
     ('now', 'Field partner agreements and sanction', '油田合作协议及批准'), ('next', 'First oil by barge, 9–12 months after sanction', '批准后9–12个月经驳船首油'),
     ('next', '25,000 bopd within 24 months', '24个月内达到2.5万桶/日')]),
]
_lbl = {'done': ('Done', '已完成'), 'now': ('Now', '当前'), 'next': ('Next', '下一步')}
READY = ''.join(
    f'<div class="rrow {k}"><h4 data-zh="{_e(tz)}">{_e(te)}</h4><ol class="ksteps" style="grid-template-columns:repeat({len(st)},minmax(0,1fr))">'
    + ''.join(f'<li class="{s}"><span class="dot"></span><b data-zh="{_e(z)}">{_e(e)}</b><small data-zh="{_lbl[s][1]}">{_lbl[s][0]}</small></li>' for s, e, z in st)
    + '</ol></div>' for k, (te, tz), st in _READY)

# ---------- 4. Power capacity ----------
_PW = [('ijora', 'Ijora Power Barge', '伊乔拉发电驳船', 500, 500, '500 MW', '500兆瓦'),
       ('burutu', 'Burutu hub power', '布鲁图枢纽电厂', 450, 500, '450–500 MW', '450–500兆瓦'),
       ('flng', 'FLNG power barge', 'FLNG发电驳船', 235, 235, '235 MW (~100 MW to grid)', '235兆瓦（约100兆瓦入网）')]
_pb, _y = [], 8
for k, le, lz, lo, hi, ve, vz in _PW:
    w0, w1 = lo / 520 * 170, hi / 520 * 170
    _pb.append(f'<text x="0" y="{_y+17}" class="t" data-zh="{lz}">{le}</text>'
               f'<rect x="150" y="{_y}" width="{w0:.1f}" height="24" rx="4" class="{k}"/>'
               + (f'<rect x="{150+w0:.1f}" y="{_y}" width="{w1-w0:.1f}" height="24" class="{k}" opacity=".45"/>' if hi > lo else '')
               + f'<text x="{150+w1+8:.1f}" y="{_y+17}" class="d" data-zh="{vz}">{ve}</text>')
    _y += 40
POWER = f'<svg viewBox="0 0 470 {_y}" role="img" aria-label="Power capacity: Ijora 500 MW, Burutu 450 to 500 MW, FLNG barge 235 MW">' + ''.join(_pb) + '</svg>'

# ---------- 5. Partner ecosystem ----------
_PART = [(('Government and gas', '政府与天然气'), ['NNPC']), (('Finance', '融资'), ['Afreximbank']),
         (('FEED and EPC', 'FEED与EPC'), ['Wison New Energies']),
         (('Equipment', '设备'), ['Siemens Energy', 'Chart', 'Baker Hughes', 'NOV']),
         (('Wells and services', '油井与服务'), ['SLB', 'Halliburton']),
         (('Engineering and assurance', '工程与保证'), ['Worley', 'ILF', 'Bureau Veritas']),
         (('Methanol technology', '甲醇技术'), ['Air Liquide'])]
PART = ''.join(f'<div class="pgrp"><small data-zh="{_e(gz)}">{_e(ge)}</small><div>' + ''.join(f'<span class="pchip">{_e(n)}</span>' for n in names) + '</div></div>'
               for (ge, gz), names in _PART)

SEC_A = f'''<section class="ace-viz"><div class="wrap">
<span class="label mono" data-zh="组合全景">Portfolio at a glance</span>
<h2 data-zh="四大领域如何衔接">How the four focus areas fit together</h2>
<p class="kl" data-zh="每个项目都有各自的原料来源和市场。伊乔拉使用拉各斯管网天然气，与埃斯克拉沃斯供气系统相互独立。">Each project has its own feedstock and its own market. Ijora runs on Lagos pipeline gas, separate from the Escravos gas system.</p>
<div class="kcard reveal flow">{FLOW}</div>
</div></section>'''

SEC_B = f'''<section class="ace-viz"><div class="wrap">
<span class="label mono" data-zh="交付路径">Delivery path</span>
<h2 data-zh="从今天到投产">From today to first output</h2>
<div class="kcard reveal"><h3 data-zh="交付时间表，2023–2033年">Delivery timeline, 2023–2033</h3><div class="kscroll">{GANTT}</div>
<p class="small" data-zh="日期为企业目标。">Dates are company targets.</p></div>
<div class="kcard reveal"><h3 data-zh="各项目进展">Where each project stands</h3>{READY}</div>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="发电装机容量">Power capacity</h3>{POWER}<p class="small" data-zh="浅色部分为布鲁图电厂容量区间上限。">The lighter segment shows the top of Burutu's capacity range.</p></div>
<div class="kcard reveal"><h3 data-zh="合作伙伴生态">Partner ecosystem</h3><div class="parts">{PART}</div><p class="small" data-zh="据企业介绍。">As stated by the company.</p></div>
</div></div></section>'''

_CSS = '''
  .ace-viz .kl{max-width:760px;color:var(--muted);margin:0 0 22px}
  .kcard{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:20px 22px;margin:0 0 18px}
  .kcard h3{margin:0 0 14px;font-size:15px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
  .kcard svg{width:100%;height:auto;display:block;overflow:visible}
  .kcard svg text{font-family:inherit}
  .kscroll{overflow-x:auto}
  @media (max-width:820px){.kscroll svg{min-width:760px}.kscroll::after{content:'← scroll →';display:block;text-align:center;font-size:11px;color:var(--muted);margin-top:6px}}
  .kgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px;align-items:start}
  .kcard .yr{font-size:12px;fill:var(--muted)} .kcard .grid{stroke:var(--line);stroke-width:1}
  .kcard .lane{font-size:14px;font-weight:700;fill:var(--ink)} .kcard .t{font-size:13px;fill:var(--muted)} .kcard .d{font-size:13px;font-weight:700;fill:var(--ink)}
  .kcard .now{stroke:var(--red);stroke-width:2} .kcard .nowt{font-size:12px;font-weight:700;fill:var(--red)}
  .kcard .bj{stroke:#c99a3b;stroke-width:2;stroke-dasharray:4 3} .kcard .bjt{font-size:12px;font-weight:700;fill:#9a6a12}
  .kcard .ms{fill:var(--ink)} .kcard .mlab{font-size:11.5px;font-weight:700;fill:var(--ink)}
  .kcard .bt{font-size:12px;fill:#fff;font-weight:600} .kcard .bt.dev{fill:var(--ink)}
  .kcard rect.dev{opacity:.28} .kcard rect.feed{opacity:.6} .kcard rect.build{opacity:.85}
  .kcard rect.flng,.flow .flng .fprj{fill:#0d7a4f} .kcard rect.ijora{fill:#c98a2b} .kcard rect.burutu{fill:#5d7896} .kcard rect.up{fill:#0f1a2e}
  .flow .fhead,.flow .frow{display:grid;grid-template-columns:minmax(0,1.1fr) 28px minmax(0,1fr) 28px minmax(0,1.5fr);gap:6px;align-items:stretch}
  .flow .fhead{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
  .flow .frow{margin-bottom:10px}
  .flow .fsrc,.flow .fprj{border-radius:8px;padding:10px 12px;display:flex;flex-direction:column;gap:3px;justify-content:center}
  .flow .fsrc{background:var(--accent-soft)} .flow .fsrc b{font-size:13.5px;font-weight:600} .flow small{font-size:12px;color:var(--muted)}
  .flow .fprj{color:#fff} .flow .fprj b{font-size:15px} .flow .fprj small{color:rgba(255,255,255,.8)}
  .flow .flng .fprj{background:#0d7a4f} .flow .burutu .fprj{background:#5d7896} .flow .ijora .fprj{background:#c98a2b} .flow .up .fprj{background:#0f1a2e}
  .flow .farr{position:relative} .flow .farr::before{content:"";position:absolute;left:2px;right:8px;top:50%;height:2px;background:var(--muted)}
  .flow .farr::after{content:"";position:absolute;right:2px;top:calc(50% - 5px);border-left:8px solid var(--muted);border-top:6px solid transparent;border-bottom:6px solid transparent}
  .flow .fout{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px;align-content:center}
  .flow .fout li{border:1px solid var(--line);border-radius:6px;padding:6px 9px;display:flex;flex-direction:column;background:var(--bg)}
  .flow .fout b{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:600} .flow .fout span{font-size:14px;font-weight:700}
  @media (max-width:820px){.flow .fhead{display:none}.flow .frow{grid-template-columns:1fr;gap:4px;margin-bottom:18px}.flow .farr{height:18px}.flow .farr::before{left:50%;right:auto;top:0;bottom:6px;width:2px;height:auto}.flow .farr::after{left:calc(50% - 5px);right:auto;top:auto;bottom:0;border-left:6px solid transparent;border-right:6px solid transparent;border-top:8px solid var(--muted);border-bottom:0}}
  .rrow{margin:0 0 18px} .rrow h4{margin:0 0 8px;font-size:14px}
  .rrow.flng h4{color:#0d7a4f} .rrow.ijora h4{color:#9a6a12} .rrow.burutu h4{color:#5d7896}
  .ksteps{list-style:none;margin:0;padding:0;display:grid;gap:8px}
  .ksteps li{position:relative;padding-top:26px}
  .ksteps li::before{content:"";position:absolute;top:8px;left:0;right:-8px;height:3px;background:var(--line)}
  .ksteps li.done::before,.ksteps li.now::before{background:var(--accent)}
  .ksteps .dot{position:absolute;top:2px;left:0;width:15px;height:15px;border-radius:50%;background:var(--surface);border:3px solid var(--line);box-sizing:border-box}
  .ksteps .done .dot{background:var(--accent);border-color:var(--accent)} .ksteps .now .dot{border-color:#c99a3b;background:#f0cd86}
  .ksteps b{display:block;font-size:13px;line-height:1.3;font-weight:600}
  .ksteps small{display:block;margin-top:4px;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
  .ksteps .now small{color:#9a6a12;font-weight:700}
  @media (max-width:820px){.ksteps{grid-template-columns:1fr 1fr !important;row-gap:14px}.ksteps li::before{display:none}}
  .parts{display:flex;flex-direction:column;gap:10px}
  .pgrp small{display:block;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}
  .pchip{display:inline-block;margin:0 6px 6px 0;padding:6px 10px;border-radius:999px;background:var(--accent-soft);font-size:13.5px;font-weight:600}
</style>'''

# Insert the flow section before the focus cards, and the delivery section after them
_m = _re.search(r'<section><div class="wrap"><span class="label mono" data-zh="[^"]*">[^<]*</span><h2[^>]*>[^<]*</h2><div class="focus">', _A)
assert _m, 'focus section not found'
_A = _A[:_m.start()] + SEC_A + '\n' + _A[_m.start():]
_anchor = '<section>\n  <div class="wrap cols">'
assert _anchor in _A
_A = _A.replace(_anchor, SEC_B + '\n' + _anchor, 1)
_A = _A.replace('</style>', _CSS, 1)
open(_P, 'w').write(_A)
print('   ace-energy (visuals)', len(_A))
