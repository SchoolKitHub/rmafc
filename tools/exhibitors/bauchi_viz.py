# Bauchi State page: data section on its investable projects (Dec 2026).
# Exec'd from gen.py after govpages.py (needs _bars, _cols, _steps, _gmatrix, _gtl, CN_CSS, NIPC_CSS, GOV_CSS) and
# before official_links.py. Inserts a section into the bauchi-state.html written by bauchi.py.
# Figures: Bauchi State's own submission (participants/bauchi PDF) and public sources listed in BA_SOURCES.
# The gas-budget chart and the distances are the secretariat's own calculations; assumptions are printed on the page.
import math as _m

def _km(a, b):
    la1, lo1, la2, lo2 = map(_m.radians, (*a, *b))
    h = _m.sin((la2 - la1) / 2) ** 2 + _m.cos(la1) * _m.cos(la2) * _m.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * _m.asin(_m.sqrt(h))

_P = dict(lagos=(6.45, 3.39), ph=(4.82, 7.03), kolmani=(10.04, 10.73), bauchi=(10.31, 9.84), kano=(12.00, 8.52))
_d_lag, _d_ph, _d_kol = _km(_P['lagos'], _P['bauchi']), _km(_P['ph'], _P['bauchi']), _km(_P['kolmani'], _P['bauchi'])
_d_ajk = _km(_P['kolmani'], _P['kano'])

# ---------------- readiness ladder (abstraction of every investable project)
_STAGES = [('Potential identified', '已识别潜力'), ('Designated or MoU', '已划定或已签备忘录'), ('Under way', '推进中'), ('Operating', '运营中')]
_OWN = {'F': ('Federal', '联邦', '#8fa3b8'), 'S': ('State', '州', 'var(--accent)'), 'P': ('Private or partner', '私营或合作方', '#c99a3b')}
_PROJ = [
    ('Kolmani upstream, OPLs 809 and 810', '科尔马尼上游，OPL 809及810', 'F', 2, 'Wells KR-2 to KR-4 drilled; rigs demobilised July 2025; restart expected', 'KR-2至KR-4井已钻；2025年7月钻机撤离；预计复工'),
    ('Kolmani Industrial Hub and land bank', '科尔马尼工业园区与土地储备', 'S', 1, 'Designated Industrial/Free Trade Zone; C of O processing; tax reliefs', '已划定工业/自由贸易区；办理土地使用证；税收减免'),
    ('Modular refining, 10,000–30,000 b/d trains', '模块化炼油，单列1万至3万桶/日', 'P', 0, 'Up to a 120,000 b/d regional masterplan', '区域规划最高12万桶/日'),
    ('Gas processing, LPG and CNG', '天然气处理、液化石油气与压缩天然气', 'P', 0, 'NGLs, LPG bottling, CNG for the Presidential CNG Initiative', '天然气凝液、液化石油气灌装、服务总统压缩天然气计划'),
    ('Urea, ammonia and NPK fertiliser', '尿素、合成氨与NPK化肥', 'P', 0, 'Lean gas feedstock; NNPC phase 1 plan: 2,500 t a day', '以贫气为原料；国家石油公司一期规划日产2,500吨'),
    ('Gas-fired power, up to 300 MW', '燃气发电，最高300兆瓦', 'P', 0, '50–100 MW phases; captive power plus North-East grid', '分50至100兆瓦分期；自用并向东北部电网供电'),
    ('Alkaleri–Jigawa–Kano (AJK) pipeline', '阿尔卡莱里—吉加瓦—卡诺（AJK）管道', 'F', 0, 'Corridor defined by the State; no developer or funding', '州政府已确定走廊；尚无开发商或资金'),
    ('Frontier acreage and seismic surveys', '前沿区块与地震勘探', 'F', 0, 'Unallocated Gongola Arm and Chad Basin acreage; state SPV', '贡戈拉凹陷及乍得盆地未分配区块；州特殊目的公司'),
    ('Oil and Gas Academy, Alkaleri (OGAABS)', '阿尔卡莱里油气学院', 'S', 3, 'Training mid-level technicians; seeks lab and training partners', '培养中级技术人员；寻求实验室和培训合作伙伴'),
    ('Solid minerals (beyond oil and gas)', '固体矿产（油气以外）', 'S', 1, '60+ minerals; Shandong Minsheng Group joint venture MoU', '60余种矿产；与山东民生集团签署合资备忘录'),
    ('Special Agro-Industrial Processing Zone', '特别农工加工区', 'S', 1, 'About US$200m, backed by the Islamic Development Bank and partners', '约2亿美元，由伊斯兰开发银行等支持'),
]

def _ladder():
    lab, colw, rh, top = 330, 150, 44, 46
    W = lab + colw * 4 + 10
    H = top + rh * len(_PROJ) + 10
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" style="min-width:820px">']
    for j, (e, z) in enumerate(_STAGES):
        x = lab + colw * j + colw / 2
        o.append(f'<text x="{x:.0f}" y="18" text-anchor="middle" class="t" style="font-weight:600" data-zh="{E(z)}">{E(e)}</text>')
        o.append(f'<line x1="{x:.0f}" y1="30" x2="{x:.0f}" y2="{H-6}" class="lnd" style="stroke-dasharray:2 4"/>')
    for i, (e, z, own, st, ne, nz) in enumerate(_PROJ):
        y = top + i * rh
        col = _OWN[own][2]
        if i % 2 == 0:
            o.append(f'<rect x="0" y="{y-4}" width="{W}" height="{rh}" fill="var(--line)" opacity=".25"/>')
        o.append(f'<text x="6" y="{y+13}" class="t" style="font-weight:600" data-zh="{E(z)}">{E(e)}</text>')
        o.append(f'<text x="6" y="{y+30}" class="d" style="font-size:11px;opacity:.75" data-zh="{E(nz)}">{E(ne)}</text>')
        x0, x1 = lab + colw / 2, lab + colw * st + colw / 2
        o.append(f'<line x1="{x0:.0f}" y1="{y+17}" x2="{x1:.0f}" y2="{y+17}" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity=".55"/>')
        o.append(f'<circle cx="{x1:.0f}" cy="{y+17}" r="9" fill="{col}"/>')
    o.append('</svg>')
    leg = ''.join(f'<span style="display:inline-flex;align-items:center;gap:6px;margin-right:16px"><i style="width:12px;height:12px;border-radius:50%;background:{c};display:inline-block"></i><span data-zh="{E(z)}">{E(e)}</span></span>'
                  for e, z, c in _OWN.values())
    return '<div class="kscroll">' + ''.join(o) + f'</div><p class="small" style="margin-top:10px">{leg}</p>'

# ---------------- capacity and gas charts
_ba_ref = _bars([('One modular train, low end', '单列模块化装置（下限）', 10, 'peer', '10,000 b/d', '1万桶/日'),
                 ('One modular train, high end', '单列模块化装置（上限）', 30, 'peer', '30,000 b/d', '3万桶/日'),
                 ('Regional masterplan', '区域总体规划', 120, 'acc', '120,000 b/d', '12万桶/日')], 120, w=260, lab=220)
_ba_pow = _cols([('Phase 1', '一期', 100, '100 MW', '100兆瓦'), ('Phase 2', '二期', 200, '200 MW', '200兆瓦'), ('Phase 3', '三期', 300, '300 MW', '300兆瓦')],
                300, W=420, H=210, hi={2})
# gas budget: heat rate 9,000 Btu/kWh at full load; 20 MMBtu per tonne of urea; 1,030 Btu/scf
_mm_pow = 300 * 1000 * 24 * 9000 / 1030 / 1e6          # MMscf/d
_mm_fert = 2500 * 20e6 / 1030 / 1e6                      # MMscf/d
_yrs = lambda mm: 500e3 / mm / 365                       # 500 bscf = 500,000 MMscf
_ba_gasd = _bars([('300 MW power plant', '300兆瓦电厂', _mm_pow, 'acc', f'≈{_mm_pow:.0f} MMscf/d', f'约{_mm_pow:.0f}百万立方英尺/日'),
                  ('Fertiliser, 2,500 t a day of urea', '化肥（日产尿素2,500吨）', _mm_fert, 'gold', f'≈{_mm_fert:.0f} MMscf/d', f'约{_mm_fert:.0f}百万立方英尺/日'),
                  ('Both together', '两者合计', _mm_pow + _mm_fert, 'peer', f'≈{_mm_pow + _mm_fert:.0f} MMscf/d', f'约{_mm_pow + _mm_fert:.0f}百万立方英尺/日')],
                 _mm_pow + _mm_fert, w=250, lab=230)
_ba_gasy = _bars([('Power only', '仅电厂', _yrs(_mm_pow), 'acc', f'≈{_yrs(_mm_pow):.0f} years', f'约{_yrs(_mm_pow):.0f}年'),
                  ('Fertiliser only', '仅化肥', _yrs(_mm_fert), 'gold', f'≈{_yrs(_mm_fert):.0f} years', f'约{_yrs(_mm_fert):.0f}年'),
                  ('Both together', '两者合计', _yrs(_mm_pow + _mm_fert), 'peer', f'≈{_yrs(_mm_pow + _mm_fert):.0f} years', f'约{_yrs(_mm_pow + _mm_fert):.0f}年')],
                 _yrs(_mm_fert), w=250, lab=150)
_ba_dist = _bars([('Lagos to Bauchi', '拉各斯至鲍奇', _d_lag, 'peer', f'≈{_d_lag:,.0f} km', f'约{_d_lag:,.0f}公里'),
                  ('Port Harcourt to Bauchi', '哈科特港至鲍奇', _d_ph, 'peer', f'≈{_d_ph:,.0f} km', f'约{_d_ph:,.0f}公里'),
                  ('Kolmani to Bauchi', '科尔马尼至鲍奇', _d_kol, 'acc', f'≈{_d_kol:,.0f} km', f'约{_d_kol:,.0f}公里')], _d_lag, w=300, lab=190)
_ba_kol = _steps([('done', 'Discovery at Kolmani River-2, 13,701 ft (2019)', '科尔马尼河2号井发现油气，井深13,701英尺（2019年）'),
                  ('done', 'Presidential flag-off; US$3bn attracted (Nov 2022)', '总统主持启动；吸引投资30亿美元（2022年11月）'),
                  ('done', 'Key federal licences approved', '关键联邦许可获批'),
                  ('done', 'Rigs demobilised (Jul 2025)', '钻机撤离（2025年7月）'),
                  ('done', 'RMAFC oversight visit recommends restart (Aug 2026)', 'RMAFC实地监督，建议复工（2026年8月）'),
                  ('now', 'Drilling expected to resume (Dec 2026)', '预计恢复钻探（2026年12月）')])

_ba_match = _gmatrix(
    [('Modular refining', '模块化炼油'), ('Gas, LPG and CNG', '天然气、液化石油气与压缩天然气'), ('Fertiliser', '化肥'),
     ('Gas-fired power', '燃气发电'), ('Seismic and acreage', '地震勘探与区块'), ('Academy and labs', '学院与实验室')],
    [('Chinese refining and EPC companies', '中国炼化与工程总承包企业', [3, 2, 2, 2, 0, 1]),
     ('Chinese gas, LPG and CNG equipment makers', '中国天然气、液化石油气与压缩天然气设备制造商', [1, 3, 1, 1, 0, 1]),
     ('Chinese fertiliser and chemical companies', '中国化肥与化工企业', [0, 2, 3, 1, 0, 1]),
     ('Power developers and turbine suppliers', '电力开发商与燃机供应商', [0, 2, 1, 3, 0, 1]),
     ('Geophysical and drilling service companies', '物探与钻井服务企业', [0, 0, 0, 0, 3, 2]),
     ('Training, laboratory and equipment suppliers', '培训、实验室与设备供应商', [1, 1, 1, 1, 1, 3])])

_ba_china = _gtl([
    ('2023', '2023年', 'Bauchi State and Shandong Province formalise a sister state-province relationship in Jinan, with an MoU on trade, investment, industrial capacity and green energy.', '鲍奇州与山东省在济南正式缔结友好省州关系，并签署贸易、投资、产业能力和绿色能源合作备忘录。'),
    ('2023', '2023年', 'A strategic cooperation framework with Shandong Minsheng Group, later a joint venture MoU on minerals and agriculture under the Belt and Road Initiative.', '与山东民生集团签署战略合作框架协议，此后在“一带一路”倡议下签署矿产与农业合资备忘录。'),
    ('Aug 2025', '2025年8月', 'Framework agreement with the China Global Promotion Cooperation Research Centre; its chairman, Li Zhensheng, appointed economic adviser to the State.', '与中国全球促进合作研究中心签署框架协议，该中心主任Li Zhensheng受聘为州政府经济顾问。'),
    ('2025', '2025年', 'Shandong gives Bauchi an outstanding partnership award at its International Friendship Cities Cooperation and Exchange Week.', '山东省在国际友城合作交流周上授予鲍奇州杰出合作伙伴奖。'),
    ('Mar 2027', '2027年3月', 'Bauchi comes to Beijing as a State Principal Sponsor of the summit.', '鲍奇州作为州政府首席赞助商出席北京峰会。')])

BA_SOURCES = [
    ('Bauchi State oil and gas potentials (State submission, Dec 2026)', '/participants/bauchi/bauchi-state-oil-and-gas-potentials.pdf'),
    ('Kolmani: fresh December deadline, RMAFC visit, Leadership (Nov 2026)', 'https://leadership.ng/kolmani-oil-fresh-december-deadline-raises-hopes-doubts/'),
    ('Kolmani phase 1: 300 MW power, 2,500 t/d fertiliser, JPT', 'https://jpt.spe.org/nnpc-begins-drilling-at-kolmani'),
    ('Kolmani flag-off and US$3bn, Nairametrics (Nov 2022)', 'https://nairametrics.com/2022/11/22/president-buhari-inaugurates-kolmani-development-project-to-explore-crude-oil-in-northern-nigeria/'),
    ('Kolmani licences approved, bne IntelliNews', 'https://www.intellinews.com/nigerian-president-approves-key-licences-for-kolmani-oil-project-in-northern-states-381903/'),
    ('NNPC to resume Kolmani drilling, Nairametrics (May 2025)', 'https://nairametrics.com/2025/05/12/crude-oil-drilling-set-to-resume-in-northern-nigeria-nnpc-says'),
    ('Discovery at 13,701 ft, BusinessDay', 'https://businessday.ng/?p=974982'),
    ('Bauchi and Shandong MoU, Leadership', 'https://leadership.ng/bauchi-chinese-province-sign-mou-to-promote-investment'),
    ('Bauchi and Shandong Minsheng Group MoU, Tribune', 'https://tribuneonlineng.com/bauchi-govt-signs-mou-with-chinese-firm-to-advance-belt-and-road-initiative'),
    ('Cooperation pact with China, AllAfrica (Aug 2025)', 'https://allafrica.com/stories/202508180644.html'),
    ('Shandong partnership award, NAN', 'https://nannews.ng/bauchi-state-receives-chinas-outstanding-partnership-award/'),
    ('Investment summit: 47 MoUs, Bauchi State Government', 'https://home.bauchistate.gov.ng/sagagi-bauchi-summit-records-over-5bn-investment-deal-47-mous-signed/'),
    ('60+ solid minerals, Daily Trust', 'https://dailytrust.com/bauchi-has-over-60-solid-minerals-untapped-investment-opportunities-gov-mohammed'),
    ('US$200m agro-industrial zone, Gazette (Mar 2026)', 'https://gazettengr.com/bauchi-governor-targets-200-million-agro-industrial-investment/'),
    ('AKK first gas to Abuja, Nairametrics (Dec 2026)', 'https://nairametrics.com/2026/12/16/nnpc-injects-first-gas-into-ajaokuta-kaduna-kano-pipeline-delivers-gas-to-abuja/'),
    ('Bauchi State: area and population, Wikipedia', 'https://en.wikipedia.org/wiki/Bauchi_State')]

_card = lambda h, hz, svg, n, nz: f'<div class="kcard reveal"><h3 data-zh="{E(hz)}">{E(h)}</h3>{svg}<p class="small" data-zh="{E(nz)}">{E(n)}</p></div>'

BA_SEC = f'''<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="投资项目一览">Investable projects at a glance</span>
<h2 data-zh="鲍奇州的投资项目：现状与推进程度">Bauchi's investable projects, and how far each has got</h2>
<p class="kl" data-zh="围绕科尔马尼的油气项目，以及州政府在油气以外推介的两个平台。科尔马尼上游及AJK管道属联邦或私营范畴，州政府的角色是提供土地、激励、安保和协调。">The oil and gas projects around Kolmani, plus two platforms the State promotes beyond oil and gas. Kolmani upstream and the AJK pipeline are federal or private matters; the State's role is land, incentives, security and coordination.</p>
<div class="kcard">{_ladder()}<p class="small" data-zh="峰会秘书处根据鲍奇州提交材料及公开报道所作的归纳。">The summit secretariat's summary of the State's submission and public reports.</p></div>
<div class="nkpi" style="margin-top:18px"><div><b data-zh="10亿+桶">1bn+ bbl</b><span data-zh="科尔马尼估算原油">estimated crude at Kolmani</span></div><div><b data-zh="5,000亿">500 bscf</b><span data-zh="科尔马尼估算天然气（约141.6亿立方米）">estimated gas at Kolmani (about 14.16 bcm)</span></div><div><b>45,893 km²</b><span data-zh="州面积，居全国第5">land area, 5th of 36 states</span></div><div><b data-zh="47份">47</b><span data-zh="2025年州投资峰会签署的备忘录">MoUs signed at the State's 2025 investment summit</span></div></div>
</div></section>

<section><div class="wrap">
<span class="label mono" data-zh="科尔马尼工业园区">Kolmani Industrial Hub</span>
<h2 data-zh="四大产业的规模">The size of the four anchor industries</h2>
<p class="kl" style="max-width:780px;color:var(--muted);margin:0 0 22px" data-zh="规模取自鲍奇州提交材料；化肥产能取自国家石油公司2022年公布的科尔马尼一期规划。">Capacities from the State's submission; fertiliser output from NNPC's 2022 plan for Kolmani phase 1.</p>
<div class="kgrid">{_card('Refining: modular trains to a regional masterplan', '炼油：从模块化装置到区域规划', _ba_ref, 'Products: petrol, diesel, kerosene and aviation fuel, and LPG for the northern market.', '产品：汽油、柴油、煤油及航空燃料、液化石油气，供应北部市场。')}
{_card('Power: built in phases up to 300 MW', '电力：分期建设至300兆瓦', _ba_pow, 'Illustrative 100 MW phases; the State allows 50–100 MW steps. Captive power for the hub, surplus to the North-East grid.', '以每期100兆瓦示意；州政府允许50至100兆瓦分期。园区自用，富余电量并入东北部电网。')}</div>
<div class="kgrid">{_card('Gas each plant would need', '各工厂所需天然气', _ba_gasd, 'Secretariat estimate at full load: 9,000 Btu/kWh for power, 20 MMBtu per tonne of urea, 1,030 Btu per scf.', '峰会秘书处按满负荷估算：发电热耗9,000英热单位/千瓦时，每吨尿素20百万英热单位，每标准立方英尺1,030英热单位。')}
{_card('How long 500 bscf would last', '5,000亿立方英尺可用多久', _ba_gasy, 'Secretariat estimate on the stated reserves alone, before any new discoveries or gas from Kolmani appraisal.', '峰会秘书处仅按已公布储量估算，未计入新发现或科尔马尼评价井天然气。')}</div>
</div></section>

<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="区位优势">Location</span>
<h2 data-zh="北方燃料就近生产">Fuel for the North, made in the North</h2>
<p class="kl" data-zh="尼日利亚北部的燃料目前主要从拉各斯和哈科特港长途运来。科尔马尼距鲍奇市直线距离约100公里，AJK走廊可连接卡诺及刚向阿布贾供气的AKK输气管道。">Northern Nigeria's fuel is trucked up from Lagos and Port Harcourt. Kolmani is about 100 km from Bauchi city in a straight line, and the AJK corridor would connect it to Kano and the AKK gas pipeline, which delivered first gas to Abuja on 14 December 2026.</p>
<div class="kgrid">{_card('Distance to Bauchi city', '至鲍奇市距离', _ba_dist, f'Straight-line distances calculated by the secretariat; road distances are longer. Kolmani to Kano, the AJK corridor, is about {_d_ajk:,.0f} km in a straight line.', f'峰会秘书处计算的直线距离，公路距离更长。科尔马尼至卡诺（AJK走廊）直线距离约{_d_ajk:,.0f}公里。')}
<div class="kcard reveal"><h3 data-zh="科尔马尼：真实进展">Kolmani: where it really stands</h3>{_ba_kol}<p class="small" style="margin-top:14px" data-zh="钻机于2025年7月撤离；RMAFC于2026年8月实地监督后建议向总统报告并恢复勘探。KR-2至KR-4井需更大钻机重新进入。">Rigs were demobilised in July 2025. After its August 2026 oversight visit, RMAFC said it would recommend to the President that equipment be remobilised. Re-entry into wells KR-2 to KR-4 needs a bigger rig.</p></div></div>
</div></section>

<section><div class="wrap">
<span class="label mono" data-zh="合作匹配">Partner fit</span>
<h2 data-zh="哪类合作伙伴适合哪个项目">Which partner fits which project</h2>
<p class="kl" style="max-width:780px;color:var(--muted);margin:0 0 22px" data-zh="峰会秘书处的评估。合作通过州一站式投资服务窗口，以备忘录或技术合作方式开展。">The summit secretariat's assessment. Engagement is through the State's One-Stop Investment Desk, by MoU or technical partnership.</p>
<div class="kcard">{_ba_match}</div>
</div></section>

<section class="cnviz"><div class="wrap where">
<div class="reveal"><span class="label mono" data-zh="与中国的合作">With China</span><h2 data-zh="鲍奇州与中国">Bauchi and China</h2>{_ba_china}</div>
<div class="reveal"><span class="label mono" data-zh="数据来源">Sources for this section</span><h2 data-zh="来源">Sources</h2><ol class="nsrc" style="columns:1">{''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a></li>' for t, u in BA_SOURCES)}</ol></div>
</div></section>
'''

def _bauchi_viz():
    p = os.path.join(OUT, 'bauchi-state.html')
    out = open(p).read()
    anchor = '<section>\n  <div class="wrap cols">'
    assert anchor in out and 'Investable projects at a glance' not in out
    out = out.replace(anchor, BA_SEC + '\n' + anchor, 1)
    out = out.replace('</style>', CN_CSS.replace('</style>', '') + NIPC_CSS.replace('</style>', '') + GOV_CSS, 1)
    open(p, 'w').write(out)
    print('   bauchi-state data section', len(out))

_bauchi_viz()
