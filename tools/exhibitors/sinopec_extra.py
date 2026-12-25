# Sinopec Service Nigeria (sponsor, Dec 2026): logo, "projects in focus" and data section, access gate.
# Runs from the end of gen.py after cn_exhibitors.py (uses CN_CSS, _hbars, _steps).
_p = os.path.join(OUT, 'sinopec.html'); _s = open(_p).read()
_t = '<span class="tag mono sponsor"'
assert _s.count(_t) == 1, 'tag'
_s = _s.replace(_t, '<div style="display:inline-block;background:#fff;padding:8px 12px;border-radius:6px;margin:4px 0 16px"><img src="/assets/partners/sinopec-logo.png" alt="Sinopec" style="height:72px;width:auto;display:block"></div><br>' + _t, 1)
_foot = _hbars([('Offices', '设有机构', 34, 'peer'), ('Completed projects', '已完成项目', 46, 'acc')], 50, ' countries', '个国家', w=320, lab=150, fmt='{:,.0f}')
_afr = _hbars([('Projects, 2021–2025', '项目（2021–2025年）', 33, 'acc'), ('African countries', '非洲国家', 16, 'peer')], 40, '', '', w=320, lab=150, fmt='{:,.0f}')
_eng = _steps([('done', 'Contacted the summit secretariat (Dec 2026)', '与峰会秘书处取得联系（2026年12月）'), ('done', 'Call with the secretariat (Dec 2026)', '与秘书处通话（2026年12月）'),
               ('now', 'Projects in Nigeria to be confirmed', '待确认尼日利亚项目'), ('next', 'B2B meetings in Beijing (Mar 2027)', '北京峰会企业对接（2027年3月）')])
_sec = f'''<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="赴京重点">Focus for Beijing</span>
<h2 data-zh="聚焦尼日利亚的具体项目">Specific projects in Nigeria</h2>
<p class="kl" data-zh="中国石化已告知峰会秘书处，将借北京峰会聚焦其在尼日利亚的具体项目。项目经公司确认后将在此公布，届时附范围、地点及所需的中国供应商与分包商。">Sinopec has told the summit secretariat it will use Beijing to focus on specific projects in Nigeria. They will be listed here once the company confirms them, with scope, location and the Chinese suppliers and subcontractors each one needs.</p>
<div class="kcard reveal" style="border-style:dashed"><h3 data-zh="项目清单">Project list</h3><p style="margin:0;color:var(--muted)" data-zh="待中国石化确认。">To be confirmed by Sinopec.</p></div>
<div class="kcard reveal"><h3 data-zh="对接进展">Where the engagement stands</h3>{_eng}</div>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="中国石化石油工程服务全球布局">Sinopec Service worldwide</h3>{_foot}<p class="small" data-zh="设有机构的国家逾34个；已完成项目的国家46个。">Offices in more than 34 countries; projects completed in 46.</p></div>
<div class="kcard reveal"><h3 data-zh="中国石化在非洲，2021–2025年">Sinopec in Africa, 2021–2025</h3>{_afr}<p class="small" data-zh="另：纳税及社会责任投入逾40亿美元；2025年创造当地直接就业1.6万个。来源：中国石化在非洲可持续发展报告。">Plus over US$4bn in taxes and social investment, and 16,000 direct local jobs in 2025. Source: Sinopec in Africa Sustainability Report.</p></div>
</div>
</div></section>'''
_a = '<section>\n  <div class="wrap cols">'
assert _a in _s
_s = _s.replace(_a, _sec + '\n' + _a, 1)
_s = _s.replace('</style>', '.tag.sponsor{border-color:#c99a3b;color:#f0cd86}\n' + CN_CSS, 1)
_s = add_gate(_s, 'sinopec', COMPANY_GATE)
open(_p, 'w').write(_s)
print('   sinopec (sponsor page)', len(_s))
