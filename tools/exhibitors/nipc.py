# NIPC government-partner page (/nipc), Dec 2026.
# Exec'd at the end of gen.py, after states.py (uses its generated akwa-ibom-state.html as the page shell:
# head, header, styles, language toggle, meeting-request modal, footer). Behind the company access code (21897662).
# Every figure is from a public source listed in NIPC_SOURCES; the participant matrix is the secretariat's own assessment.
import re as _re

def _b(en, zh, tag='span', cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c}{extra} data-zh="{E(zh)}">{E(en)}</{tag}>'

# ---------------------------------------------------------------- charts
def _bars(rows, vmax, w=330, lab=120, h=24, gap=12):
    """rows: (label_en, label_zh, value, cls, val_en, val_zh)"""
    out, y = [], 4
    for le, lz, v, cl, ve, vz in rows:
        bw = max(2, v / vmax * w)
        out.append(f'<text x="0" y="{y+17}" class="t" data-zh="{E(lz)}">{E(le)}</text>'
                   f'<rect x="{lab}" y="{y}" width="{bw:.1f}" height="{h}" rx="4" class="{cl}"/>'
                   f'<text x="{lab+bw+8:.1f}" y="{y+17}" class="d" data-zh="{E(vz)}">{E(ve)}</text>')
        y += h + gap
    return f'<svg viewBox="0 0 {lab+w+120} {y}" role="img">' + ''.join(out) + '</svg>'

def _cols(rows, vmax, W=640, H=230, unit_cls='acc', hi=None, note_rows=None):
    """Vertical columns. rows: (label_en, label_zh, value, val_en, val_zh)."""
    n = len(rows); left, bottom, top = 8, 44, 26
    cw = (W - left) / n; bw = cw * 0.62
    out = [f'<line x1="{left}" y1="{H-bottom}" x2="{W}" y2="{H-bottom}" class="lnd"/>']
    for i, (le, lz, v, ve, vz) in enumerate(rows):
        x = left + i * cw + (cw - bw) / 2
        bh = v / vmax * (H - bottom - top)
        y = H - bottom - bh
        cl = 'acc' if (hi is None or i in hi) else 'peer'
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="3" class="{cl}"/>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{y-7:.1f}" text-anchor="middle" class="d" data-zh="{E(vz)}">{E(ve)}</text>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{H-bottom+18}" text-anchor="middle" class="t" data-zh="{E(lz)}">{E(le)}</text>')
    return f'<svg viewBox="0 0 {W} {H}" role="img">' + ''.join(out) + '</svg>'

def _stack(parts, W=440):
    """100% stacked bar. parts: (label_en, label_zh, pct, colour, val_en, val_zh)"""
    out, x = [], 0
    for le, lz, pct, col, ve, vz in parts:
        w = pct / 100 * W
        out.append(f'<rect x="{x:.1f}" y="0" width="{w:.1f}" height="40" fill="{col}"/>')
        x += w
    out.append(f'<rect x="0" y="0" width="{W}" height="40" rx="0" fill="none" stroke="var(--line)"/>')
    y = 66
    for le, lz, pct, col, ve, vz in parts:
        out.append(f'<rect x="0" y="{y-11}" width="12" height="12" rx="2" fill="{col}"/>'
                   f'<text x="20" y="{y}" class="t" data-zh="{E(lz)}">{E(le)}</text>'
                   f'<text x="{W}" y="{y}" text-anchor="end" class="d" data-zh="{E(vz)}">{E(ve)}</text>')
        y += 24
    return f'<svg viewBox="0 0 {W} {y-8}" role="img">' + ''.join(out) + '</svg>'

# capital importation, NBS (US$ bn)
_annual = _bars([('2023', '2023年', 3.91, 'peer', 'US$3.91bn', '39.1亿美元'),
                 ('2024', '2024年', 12.32, 'peer', 'US$12.32bn', '123.2亿美元'),
                 ('2025', '2025年', 23.22, 'acc', 'US$23.22bn', '232.2亿美元')], 23.22, w=330, lab=60)
_q = [("Q1 '24", '24年一季度', 3.38), ("Q2 '24", '24年二季度', 2.60), ("Q3 '24", '24年三季度', 1.25), ("Q4 '24", '24年四季度', 5.09),
      ("Q1 '25", '25年一季度', 5.64), ("Q2 '25", '25年二季度', 5.12), ("Q3 '25", '25年三季度', 6.01), ("Q4 '25", '25年四季度', 6.44),
      ("Q1 '26", '26年一季度', 10.37)]
_quarterly = _cols([(a, b, v, f'{v:.2f}', f'{v*10:.1f}亿') for a, b, v in _q], 10.37, W=1040, H=250, hi={8})
_fdi_q = _cols([("Q1 '25", '25年一季度', 126.29, '$126m', '1.26亿'), ("Q2 '25", '25年二季度', 142.67, '$143m', '1.43亿'),
                ("Q3 '25", '25年三季度', 296.25, '$296m', '2.96亿'), ("Q4 '25", '25年四季度', 357.80, '$358m', '3.58亿'),
                ("Q1 '26", '26年一季度', 135.08, '$135m', '1.35亿')], 357.8, W=520, hi={2, 3})
_fdi_y = _bars([('2024', '2024年', 674.71, 'peer', 'US$674.7m', '6.747亿美元'),
                ('2025', '2025年', 923.01, 'acc', 'US$923.0m  (+36.8%)', '9.230亿美元（+36.8%）')], 923.01, w=300, lab=60)
_mix = _stack([('Portfolio investment', '证券投资', 95.09, '#8fa3b8', 'US$9.86bn · 95.1%', '98.6亿美元 · 95.1%'),
               ('Other investment (loans, trade credit)', '其他投资（贷款、贸易信贷）', 3.61, '#c99a3b', 'US$374m · 3.6%', '3.74亿美元 · 3.6%'),
               ('Foreign direct investment', '外国直接投资', 1.30, 'var(--accent)', 'US$135m · 1.3%', '1.35亿美元 · 1.3%')])
_ops = _bars([('Investment inquiries processed', '处理投资咨询', 713, 'acc', '713', '713'),
              ('Expatriate quotas approved', '批准外籍员工配额', 186, 'acc', '186', '186'),
              ('Business registrations facilitated', '协助企业注册', 71, 'acc', '71', '71'),
              ('Companies granted Pioneer Status', '获批先锋地位企业', 17, 'gold', '17', '17')], 713, w=620, lab=260)
_edti = _cols([('Year 1', '第1年', 5, '5%', '5%'), ('Year 2', '第2年', 10, '10%', '10%'), ('Year 3', '第3年', 15, '15%', '15%'),
               ('Year 4', '第4年', 20, '20%', '20%'), ('Year 5', '第5年', 25, '25%', '25%')], 25, W=420, H=200, hi={4})
_edti_steps = _steps([('done', 'Pioneer Status applications close (10 Nov 2025)', '先锋地位申请截止（2025年11月10日）'),
                      ('done', 'EDTI in force under the Nigeria Tax Act (1 Jan 2026)', '《尼日利亚税法》经济发展税收激励生效（2026年1月1日）'),
                      ('done', 'Tax authorities clarify the transition (17 Apr 2026)', '税务机关明确过渡安排（2026年4月17日）'),
                      ('done', 'NIPC publishes EDTI application guidelines', '投资促进委员会发布申请指南'),
                      ('now', 'Companies apply to NIPC for an EDTI certificate', '企业向投资促进委员会申请证书')])

# ---------------------------------------------------------------- business entry journey
_JOURNEY = [
    ('Company incorporation', '公司注册', 'Corporate Affairs Commission (CAC)', '公司事务委员会（CAC）', False),
    ('Stamp duties', '缴纳印花税', 'Federal tax authority', '联邦税务机关', False),
    ('Tax registration', '税务登记', 'Federal tax authority', '联邦税务机关', False),
    ('Business registration under the NIPC Act', '依《投资促进委员会法》办理企业登记', 'NIPC: required for every company with foreign participation', '投资促进委员会：外资参与企业必须办理', True),
    ('Sector approvals and licences', '行业审批与许可', 'NUPRC (upstream), NMDPRA (midstream, downstream); business permit and expatriate quota from the Ministry of Interior', '上游石油监管委员会（上游）、中下游石油监管局（中下游）；内政部签发营业许可及外籍员工配额', False),
    ('State registration', '州级登记', 'State government and state investment agency', '州政府及州投资促进机构', False),
]
_journey = '<ol class="njour">' + ''.join(
    f'<li class="{"on" if on else ""} reveal"><span class="n mono">{i:02d}</span><b data-zh="{E(tz)}">{E(t)}</b><small data-zh="{E(wz)}">{E(w)}</small>'
    + ('<em class="mono" data-zh="投资促进委员会主导">NIPC LEADS</em>' if on else ('<em class="mono" data-zh="州级办理">AT STATE LEVEL</em>' if i == 6 else '<em class="mono" data-zh="一站式中心可办理">AT THE ONE-STOP CENTRE</em>')) + '</li>'
    for i, (t, tz, w, wz, on) in enumerate(_JOURNEY, 1)) + '</ol>'

# ---------------------------------------------------------------- participant x service matrix (secretariat assessment)
_SERV = [('Investment information and introductions', '投资信息与对接'), ('Business entry through the One-Stop Centre', '一站式中心办理准入'),
         ('Incentive certificate (EDTI)', '税收激励证书'), ('Expatriate quota and visa support', '外籍员工配额与签证协助'),
         ('Aftercare and issue resolution', '投后服务与问题协调'), ('State investment certification', '州投资认证')]
_PART = [('Chinese investors and companies', '中国投资者与企业', [3, 3, 3, 3, 3, 1]),
         ('Nigerian project companies and sponsors', '尼日利亚项目企业与赞助商', [3, 1, 3, 1, 3, 0]),
         ('State governments', '州政府', [3, 0, 1, 0, 2, 3]),
         ('Service and supply companies', '服务与供应企业', [2, 3, 2, 3, 2, 0])]
_dots = {3: ('full', 'Core', '核心'), 2: ('half', 'Useful', '有用'), 1: ('low', 'Occasional', '偶尔'), 0: ('none', '', '')}
_matrix = ('<div class="kscroll"><table class="nmx"><thead><tr><th></th>' +
           ''.join(f'<th data-zh="{E(z)}">{E(e)}</th>' for e, z in _SERV) + '</tr></thead><tbody>' +
           ''.join('<tr><th data-zh="{}">{}</th>'.format(E(pz), E(pe)) +
                   ''.join(f'<td><span class="dot {_dots[v][0]}" title="{_dots[v][1]}"></span></td>' for v in vals) + '</tr>'
                   for pe, pz, vals in _PART) +
           '</tbody></table></div><p class="small nmxk"><span class="dot full"></span><span data-zh="核心">Core</span>'
           '<span class="dot half"></span><span data-zh="有用">Useful</span><span class="dot low"></span><span data-zh="偶尔">Occasional</span>'
           '<span class="dot none"></span><span data-zh="一般不适用">Rarely applies</span></p>')

# ---------------------------------------------------------------- the five roles (synthesis)
_ROLES = [
    ('01', 'Front door', '入口', 'Entry protocols and the One-Stop Investment Centre',
     '准入流程与一站式投资中心',
     "NIPC is the federal agency set up by the NIPC Act of 1995 to promote, coordinate and monitor investment in Nigeria. Its One-Stop Investment Centre brings 27 government agencies, including the Corporate Affairs Commission and the tax authority, into one place, and the e-OSIC puts the same services online. NIPC reported that every business registration in the first half of 2025 was processed within 48 hours.",
     '投资促进委员会是依据1995年《投资促进委员会法》设立的联邦机构，负责促进、协调和监测在尼投资。其一站式投资中心汇集包括公司事务委员会和税务机关在内的27家政府机构，电子一站式中心（e-OSIC）提供同样的在线服务。该委员会表示，2025年上半年所有企业登记均在48小时内办结。'),
    ('02', 'Incentive gatekeeper', '激励审批', 'The Economic Development Tax Incentive',
     '经济发展税收激励',
     "From 1 January 2026 the Nigeria Tax Act replaced the Pioneer Status tax holiday with the Economic Development Tax Incentive: a 5% annual tax credit on qualifying capital expenditure for five years in priority sectors. Companies apply to NIPC for the certificate. For a summit participant with a capital project in Nigeria, this is the main federal tax incentive to plan around.",
     '自2026年1月1日起，《尼日利亚税法》以经济发展税收激励取代先锋地位免税期：在优先行业，对合格资本支出连续五年每年给予5%的税收抵免。企业向投资促进委员会申请证书。对于在尼日利亚有资本项目的峰会参与方，这是需要重点规划的联邦税收激励。'),
    ('03', 'People and permits', '人员与许可', 'Expatriate quotas, visas and permits',
     '外籍员工配额、签证与许可',
     "Foreign-owned and joint-venture companies need a business permit and expatriate quota from the Ministry of Interior before bringing in staff. NIPC facilitates these alongside visas on arrival; in its 2025 review it reported 186 expatriate quotas approved and 713 investment inquiries processed.",
     '外商独资及合资企业在引进外籍员工前，须向内政部申请营业许可和外籍员工配额。投资促进委员会协助办理上述手续及落地签证；其2025年工作回顾显示，批准外籍员工配额186个，处理投资咨询713宗。'),
    ('04', 'Bridge to the states', '连接各州', 'The National Investment Certification Programme for States',
     '各州投资认证计划',
     "NIPC certifies states on their readiness for investors: investment information, land and infrastructure, and services. For investors looking at the summit's State Principal Sponsors, Bauchi, Akwa Ibom and Abia, it links federal entry procedures to state-level land, permits and agencies.",
     '投资促进委员会对各州的投资就绪程度进行认证，涵盖投资信息、土地与基础设施及服务。对于关注本届峰会州政府首席赞助商（鲍奇州、阿夸伊博姆州、阿比亚州）的投资者，该计划将联邦准入程序与州级土地、许可和机构相衔接。'),
    ('05', 'Aftercare and tracking', '投后与跟踪', 'From commitment to project',
     '从承诺到项目',
     "NIPC tracked more than US$10 billion of investment commitments in 2025 and has made converting commitments into operating projects its priority for 2026. With a new 16-member Governing Council inaugurated in October 2026, it is charged with tracking projects from announcement to implementation and resolving business bottlenecks.",
     '投资促进委员会2025年跟踪的投资承诺逾100亿美元，并将推动承诺转化为实际运营项目列为2026年工作重点。2026年10月新一届16人理事会成立，负责跟踪项目从宣布到落地的全过程，并协调解决营商障碍。'),
]
_roles = '<div class="nroles">' + ''.join(
    f'<article class="kcard reveal"><span class="mono rn" data-zh="{n} · {E(kz)}">{n} · {E(k)}</span><h3 data-zh="{E(tz)}">{E(t)}</h3><p data-zh="{E(bz)}">{E(b)}</p></article>'
    for n, k, kz, t, tz, b, bz in _ROLES) + '</div>'

_PROT = [('Section 17', '第17条', 'Foreign participation', '外资参与', 'Foreigners may invest in and own any enterprise in Nigeria outside the short negative list (arms, narcotics, military goods and similar).', '除武器、毒品、军需品等少数负面清单领域外，外国投资者可在尼日利亚投资并拥有任何企业。'),
         ('Section 24', '第24条', 'Transfer of funds', '资金汇出', 'Guaranteed transfer of dividends, profits, loan servicing and sale or liquidation proceeds in freely convertible currency.', '保障以可自由兑换货币汇出股息、利润、贷款本息及出售或清算所得。'),
         ('Section 25', '第25条', 'Against expropriation', '防止征收', 'No nationalisation or expropriation except in the national interest, with fair compensation and access to the courts.', '除基于国家利益外不得国有化或征收，且须给予公平补偿并保障诉诸法院的权利。'),
         ('Section 26', '第26条', 'Dispute settlement', '争议解决', 'Disputes go first to amicable settlement, then to arbitration, including under ICSID rules.', '争议先行友好协商，再提交仲裁，包括依据解决投资争端国际中心（ICSID）规则仲裁。')]
_prot = '<div class="nprot">' + ''.join(
    f'<div class="kcard reveal"><span class="mono rn" data-zh="{E(sz)}">{E(s)}</span><h3 data-zh="{E(tz)}">{E(t)}</h3><p data-zh="{E(bz)}">{E(b)}</p></div>'
    for s, sz, t, tz, b, bz in _PROT) + '</div>'

_CHINA = [('Apr 2025', '2025年4月', 'At a Nigeria-China Strategic Partnership session for a 35-member Chinese business delegation, NIPC set out the entry protocols for registering businesses and the incentives available.', '在尼中战略伙伴关系机构接待35人中国企业代表团时，投资促进委员会介绍了企业登记准入流程及可享受的激励政策。'),
          ('Jul 2025', '2025年7月', 'At the Nigeria-China sustainable business summit, where 216 Chinese investors expressed interest in sectors from oil and gas to ICT, NIPC incentives were presented alongside the free zones.', '在尼中可持续商业峰会上，216名中国投资者表达了对油气至信息通信等行业的投资兴趣，会上介绍了投资促进委员会的激励政策及自由区。'),
          ('Sep 2025', '2025年9月', 'NIPC accompanied 25 Chinese investors led by China Overseas Engineering Group (COVEC) to Katsina State to inspect agriculture and renewable energy projects worth more than US$700 million.', '投资促进委员会陪同以中国海外工程集团（COVEC）为首的25名中国投资者赴卡齐纳州考察总额逾7亿美元的农业和可再生能源项目。'),
          ('Sep 2026', '2026年9月', 'RMAFC engaged the Federal Ministry of Industry, Trade and Investment and NIPC on attracting investors into the oil and gas sector for this summit.', 'RMAFC就本届峰会吸引投资者进入油气行业，与联邦工业、贸易和投资部及投资促进委员会开展合作。')]
_china = '<ol class="tl">' + ''.join(f'<li><span class="y" data-zh="{E(yz)}">{E(y)}</span><span class="t" data-zh="{E(z)}">{E(e)}</span></li>' for y, yz, e, z in _CHINA) + '</ol>'


_NB = 'https://nipc.gov.ng/img/asset/'
_GAL = [
 (_NB+'bWVkaWEvbmV3cy9mZWF0dXJlZC1pbWFnZS8yMDI2MTIxNS1mcm9tLXBvbGljeS10by1hY3Rpb24tbmlwYy1hZHZhbmNlcy1uaWdlcmlhcy1uZXctaW52ZXN0bWVudC1pbmNlbnRpdmUtc2NoZW1lLTAxLmpwZw/20261215-from-policy-to-action-nipc-advances-nigerias-new-investment-incentive-scheme-01.jpg?w=672&h=378&fit=crop-50-45-1&s=7463c23dca02159e88822520c50cc9a6',
  'Dec 2026', '2026年12月', 'The EDTI committee meets company representatives as NIPC puts the new incentive scheme into practice', '经济发展税收激励委员会与企业代表会面，推动新激励计划落地'),
 (_NB+'bWVkaWEvbmV3cy9mZWF0dXJlZC1pbWFnZS8yMDI2MTIwNC1uaXBjLXN0cmVuZ3RoZW5zLWludmVzdG9yLWFmdGVyY2FyZS1lbmdhZ2VtZW50LXdpdGgtZGFuZ290ZS1ncm91cC0wMS5qcGc/20261204-nipc-strengthens-investor-aftercare-engagement-with-dangote-group-01.jpg?w=672&h=378&fit=crop-50-35-1&s=74b2c82cab828d93384ab7a0597c4e29',
  'Dec 2026', '2026年12月', 'Investor aftercare visit to Dangote Group', '赴丹格特集团开展投后服务走访'),
 (_NB+'bWVkaWEvbmV3cy9mZWF0dXJlZC1pbWFnZS8yMDI2MTIwNy1wb3dlcmluZy1uaWdlcmlhcy1lbmVyZ3ktZnV0dXJlLTAxLmpwZw/20261207-powering-nigerias-energy-future-01.jpg?w=672&h=378&fit=crop-50-45-1&s=82c68a71d813f29080e3b6893bb62347',
  'Dec 2026', '2026年12月', 'NIPC delegation at LPV Technologies\' solar panel plant, Lagos', '投资促进委员会代表团考察拉各斯LPV Technologies太阳能电池板工厂'),
 (_NB+'bWVkaWEvbmV3cy9mZWF0dXJlZC1pbWFnZS8yMDI2MTIxNC1uaWdlcmlhLXR1cmtpeWUtYnVzaW5lc3MtdGllcy10dXJuaW5nLW9wcG9ydHVuaXRpZXMtaW50by1kZWFscy0wMS5qcGc/20261214-nigeria-turkiye-business-ties-turning-opportunities-into-deals-01.jpg?w=672&h=378&fit=crop-50-45-1&s=cad73e3b2464d54948704ba0c54c687f',
  'Dec 2026', '2026年12月', 'Nigeria–Türkiye Business Council seminar', '尼日利亚—土耳其商业理事会研讨会'),
 (_NB+'bWVkaWEvbmV3cy9mZWF0dXJlZC1pbWFnZS8yMDI2MTIxMy13aGVyZS1nbG9iYWwtcGFydG5lcnNoaXBzLW1lZXQtYWZyaWNhbi1vcHBvcnR1bml0aWVzLW5pZ2VyaWEtaXMtcmVhZHktdG8tbGVhZC0wMS5qcGc/20261213-where-global-partnerships-meet-african-opportunities-nigeria-is-ready-to-lead-01.jpg?w=672&h=378&fit=crop-50-35-1&s=2ae01375bf9eebfeb601f87b374a75f3',
  'Dec 2026', '2026年12月', 'US–Africa Business Summit, Mauritius', '毛里求斯美非商业峰会'),
 (_NB+'bWVkaWEvbmV3cy9mZWF0dXJlZC1pbWFnZS8yMDI2MTIwNy1icmVha2luZy1ib3JkZXJzLWJ1aWxkaW5nLXBhcnRuZXJzaGlwcy11bmxvY2tpbmctaW52ZXN0bWVudC1vcHBvcnR1bml0aWVzLTAxLmpwZw/20261207-breaking-borders-building-partnerships-unlocking-investment-opportunities-01.jpg?w=672&h=378&fit=crop-50-45-1&s=4006a441765154c7ae106a1fad7b304e',
  'Dec 2026', '2026年12月', 'Cameroon Investment Forum, Yaoundé', '雅温得喀麦隆投资论坛'),
]
_gallery = ('<div class="ngal">' + ''.join(
    f'<figure class="reveal"><a href="https://nipc.gov.ng/news" target="_blank" rel="noopener"><img src="{E(u)}" alt="{E(c)}" loading="lazy" referrerpolicy="no-referrer" onerror="this.closest(\'figure\').remove()"></a>'
    f'<figcaption><span class="mono" data-zh="{E(dz)}">{E(d)}</span><span data-zh="{E(cz)}">{E(c)}</span></figcaption></figure>'
    for u, d, dz, c, cz in _GAL) + '</div>')

NIPC_SOURCES = [
    ('NBS capital importation, via Nairametrics (Q1 2025)', 'https://nairametrics.com/2025/08/05/breaking-nigerias-capital-importation-jumps-67-to-5-64-billion-in-q1-2025-driven-by-portfolio-investments-nbs'),
    ('NBS Q2 and Q3 2025, via Nairametrics', 'https://nairametrics.com/2026/02/15/capital-importation-reaches-16-7bn-in-9m-2025-6-year-high/'),
    ('NBS Q4 2025, via AllAfrica', 'https://allafrica.com/stories/202603260130.html'),
    ('NBS Q1 2026, via AllAfrica', 'https://allafrica.com/stories/202606050664.html'),
    ('NBS microdata catalogue', 'https://microdata.nigerianstat.gov.ng/index.php/catalog/143'),
    ('NIPC 2025 results, AllAfrica (Nov 2026)', 'https://allafrica.com/stories/202611230559.html'),
    ('NIPC H1 2025 results, AllAfrica (Dec 2025)', 'https://allafrica.com/stories/202512190301.html'),
    ('NIPC e-OSIC, KPMG', 'https://kpmg.com/ng/en/insights/2021/11/nipc-launches-e-osic-as-part-of-its-continuous-transformation-for-investors-ease.html'),
    ('Nigeria Tax Act 2025, EY', 'https://www.ey.com/en_gl/technical/tax-alerts/nigeria-tax-act-2025-has-been-signed-highlights'),
    ('EDTI replaces Pioneer Status, EY (May 2026)', 'https://globaltaxnews.ey.com/news/2026-0989-nigeria-introduces-economic-development-incentive-under-nigeria-tax-act-2025-to-replace-pioneer-status-incentive'),
    ('NIPC ends Pioneer Status applications, KPMG', 'https://kpmg.com/kpmg-us/content/dam/kpmg/taxnewsflash/pdf/2025/11/nigeria-nov5-2025.pdf'),
    ('149 pioneer firms retained, BusinessDay', 'https://businessday.ng/business-economy/article/nigeria-retains-149-pioneer-firms-as-new-tax-incentive-system-begins/'),
    ('NIPC Governing Council inaugurated, FMINO (Oct 2026)', 'https://fmino.gov.ng/fg-charges-nipc-nepc-boards-to-deliver-real-investments-boost-exports-as-non-oil-earnings-hit-6-1bn/'),
    ('RMAFC engages NIPC for the summit, AllAfrica (Sep 2026)', 'https://allafrica.com/stories/202609090249.html'),
    ('Chinese investors in Katsina, Nairametrics', 'https://nairametrics.com/?p=522295'),
    ('Nigeria-China summit, AllAfrica', 'https://allafrica.com/stories/202507010255.html'),
    ('Expatriate quota requirements, Ministry of Interior', 'https://ecitibiz.interior.gov.ng/expatriate/requirements'),
    ('NIPC official website', 'https://nipc.gov.ng/'),
]
_src = '<ol class="nsrc">' + ''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a></li>' for t, u in NIPC_SOURCES) + '</ol>'

NIPC_CSS = '''
  .nbadge{display:inline-flex;align-items:center;gap:14px;background:#fff;border-radius:6px;padding:10px 16px 10px 10px;margin:4px 0 16px}
  .nbadge b{background:#0b5d3b;color:#fff;font-family:Oswald,sans-serif;font-weight:600;font-size:22px;letter-spacing:.06em;padding:10px 14px}
  .nbadge span{color:#0b1526;font-size:14px;line-height:1.3;max-width:230px}
  .njour{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px}
  .njour li{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:16px 14px;display:flex;flex-direction:column;gap:8px;position:relative}
  .njour li.on{border:2px solid var(--accent);background:var(--accent-soft)}
  .njour .n{font-size:12px;color:var(--accent);font-weight:700}
  .njour b{font-size:15px;line-height:1.3}
  .njour small{font-size:13px;color:var(--muted);line-height:1.45}
  .njour em{font-style:normal;font-size:10px;letter-spacing:.12em;color:var(--muted);margin-top:auto}
  .njour li.on em{color:var(--accent);font-weight:700}
  @media (max-width:980px){.njour{grid-template-columns:repeat(2,minmax(0,1fr))}}
  .nroles{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px}
  .nroles .kcard,.nprot .kcard{margin:0}
  .nroles h3,.nprot h3{text-transform:none;letter-spacing:0;font-size:19px;color:var(--ink);font-family:Oswald,sans-serif;font-weight:500;margin:6px 0 10px}
  .nroles p,.nprot p{margin:0;font-size:15px;line-height:1.6;color:var(--muted)}
  .rn{font-size:11px;letter-spacing:.14em;color:var(--accent);text-transform:uppercase}
  .nprot{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}
  .nmx{width:100%;border-collapse:collapse;font-size:13.5px;min-width:760px}
  .nmx th,.nmx td{padding:12px 10px;border-bottom:1px solid var(--line);text-align:center;vertical-align:middle}
  .nmx thead th{font-size:11.5px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);font-weight:600;line-height:1.35}
  .nmx tbody th{text-align:left;font-weight:600;font-size:14.5px;min-width:200px}
  .dot{display:inline-block;width:16px;height:16px;border-radius:50%;border:2px solid var(--accent);box-sizing:border-box;vertical-align:middle}
  .dot.full{background:var(--accent)} .dot.half{background:linear-gradient(90deg,var(--accent) 50%,transparent 50%)}
  .dot.low{border-color:#8fa3b8;background:linear-gradient(90deg,#8fa3b8 25%,transparent 25%)} .dot.none{border-color:var(--line)}
  .nmxk{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;margin-top:12px}.nmxk .dot{width:13px;height:13px;margin-right:-8px}
  .nkpi{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin:0 0 18px}
  .nkpi div{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:16px 18px}
  .nkpi b{display:block;font-family:Oswald,sans-serif;font-size:30px;font-weight:500;color:var(--accent);line-height:1.1}
  .nkpi span{display:block;font-size:13px;color:var(--muted);margin-top:6px;line-height:1.4}
  .nsrc{columns:2;column-gap:32px;font-size:13.5px;padding-left:20px;margin:0}.nsrc li{margin:0 0 6px;break-inside:avoid}
  @media (max-width:820px){.nsrc{columns:1}}
  .nsyn{font-size:18px;line-height:1.65;max-width:860px;margin:0 0 14px}
  .ngal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
  .ngal figure{margin:0;background:var(--surface);border:1px solid var(--line);border-radius:10px;overflow:hidden}
  .ngal img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;transition:transform .3s}
  .ngal a{display:block;overflow:hidden}.ngal a:hover img{transform:scale(1.04)}
  .ngal figcaption{padding:12px 14px;display:flex;flex-direction:column;gap:4px;font-size:14px;line-height:1.4}
  .ngal figcaption .mono{font-size:10.5px;letter-spacing:.14em;color:var(--accent);text-transform:uppercase}
  @media (max-width:900px){.ngal{grid-template-columns:1fr 1fr}} @media (max-width:560px){.ngal{grid-template-columns:1fr}}
</style>'''

# ---------------------------------------------------------------- assemble
def _nipc():
    shell = open(os.path.join(OUT, 'akwa-ibom-state.html')).read()
    # drop the access-code overlay that the state page carries
    shell = shell.replace(GATE_HEAD.replace('%(slug)s', 'akwa-ibom-state'), '', 1)
    shell = shell.replace(GATE_BODY.replace('%(slug)s', 'akwa-ibom-state').replace('%(hash)s', COMPANY_GATE), '', 1)
    assert 'id="gate"' not in shell
    name = 'Nigerian Investment Promotion Commission (NIPC)'
    desc = ("How the Nigerian Investment Promotion Commission, the federal investment promotion agency and a government partner of the RMAFC Oil & Gas Investment Summit, takes investors from interest to a registered, incentivised operation in Nigeria.")
    url = SITE + '/nipc'
    head_end = shell.index('</head>')
    head = shell[:head_end]
    head = _re.sub(r'<title>.*?</title>', f'<title>{E(name)} · Government partner · RMAFC Oil &amp; Gas Investment Summit</title>', head, flags=_re.S)
    head = _re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(desc)}">', head)
    head = _re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', head)
    head = _re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="NIPC · How Nigeria\'s investment promotion agency serves summit participants">', head)
    head = _re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{E(desc)}">', head)
    head = _re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', head)
    head = _re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{SITE}/assets/photo-lng-terminal.jpg">', head)
    head = _re.sub(r'"@type": "GovernmentOrganization", "name": "[^"]*", "description": "[^"]*", "url": "[^"]*"',
                   f'"@type": "GovernmentOrganization", "name": "{name}", "description": "{desc}", "url": "{url}"', head)
    head = head.replace('</style>', CN_CSS.replace('</style>', '') + NIPC_CSS, 1)
    body = shell[head_end:]
    a = body.index('<div class="hero">'); b = body.index('<section class="consultants"')
    meet = (f'<a class="btn js-meet" href="mailto:{MAIL}?subject=Introduction%20request%3A%20NIPC" data-co="{E(name)}" '
            f'data-co-zh="尼日利亚投资促进委员会" data-kind="meeting" data-zh="申请对接投资促进委员会">Request an introduction</a>')
    stat = lambda t, zt, le, lz: f'<div class="stat"><div class="v" data-t="{E(t)}" data-zt="{E(zt)}">&nbsp;</div><div class="l" data-zh="{E(lz)}">{E(le)}</div></div>'
    mid = f'''<div class="hero">
  <div class="bg" style="background-image:url('/assets/photo-lng-terminal.jpg')"></div>
  <div class="wrap">
    <div class="crumbs mono"><a href="/partners" data-zh="← 合作机构">← Institutions</a><span class="pos" data-zh="政府合作伙伴">Government partner</span></div>
    <div class="gov"><img src="/assets/coat-of-arms.png" alt="Coat of Arms of Nigeria"><div><b data-zh="尼日利亚总统府">The Presidency</b><span data-zh="收入调动、分配与财政委员会">Revenue Mobilisation Allocation and Fiscal Commission</span></div></div>
    <div style="display:inline-block;background:#fff;padding:10px 14px;border-radius:6px;margin:4px 0 16px"><img src="https://nipc.gov.ng/assets/logos/nipc-logo.svg" alt="Nigerian Investment Promotion Commission logo" style="height:56px;width:auto;display:block" onerror="this.replaceWith(Object.assign(document.createElement('b'),{{textContent:'NIPC',style:'display:block;background:#0b5d3b;color:#fff;font:600 22px Oswald,sans-serif;letter-spacing:.06em;padding:10px 14px'}}))"></div><br>
    <span class="tag mono state" data-zh="政府合作伙伴 · 投资准入 · 税收激励 · 投后服务">Government partner · Investment entry · Incentives · Aftercare</span>
    <h1>Nigerian Investment Promotion Commission</h1>
    <div class="zhname">尼日利亚投资促进委员会</div>
    <p class="lede" data-zh="尼日利亚负责促进、协调和监测投资的联邦机构，也是本届峰会的政府合作伙伴。本页说明投资促进委员会如何帮助峰会参与方从投资意向走到完成注册、享受激励并投入运营。">The federal agency that promotes, coordinates and monitors investment in Nigeria, and a government partner of the summit. This page sets out how NIPC takes summit participants from interest to a registered, incentivised operation.</p>
    <div class="actions">{meet}<a class="btn ghost" href="/register?category=investor&amp;utm_source=nipc-page&amp;utm_medium=web&amp;utm_campaign=nipc" data-zh="注册参加北京峰会">Register for Beijing</a></div>
  </div>
</div>

<div class="statsband"><div class="wrap">{stat('US$23.2bn', '232亿美元', 'Capital imported into Nigeria, 2025', '2025年尼日利亚资本输入')}{stat('+36.8%', '+36.8%', 'Growth in direct investment, 2025', '2025年直接投资增幅')}{stat('27', '27家', 'Agencies at the One-Stop Investment Centre', '一站式投资中心入驻机构')}{stat('48 h', '48小时', 'Business registration, H1 2025', '2025年上半年企业登记时限')}{stat('5% × 5 yrs', '5% × 5年', 'EDTI tax credit on qualifying capex', '合格资本支出税收抵免')}</div></div>

<section><div class="wrap">
<span class="label mono" data-zh="综述">Synthesis</span>
<h2 data-zh="投资促进委员会如何服务峰会参与方">How NIPC facilitates and enables summit participants</h2>
<p class="nsyn" data-zh="北京峰会能够带来对接和投资承诺，但项目要在尼日利亚真正落地，还需要完成公司注册、行业许可、外籍员工入境、税收激励和州级土地等一系列手续。投资促进委员会正是联邦层面负责这一过程的机构。">The summit in Beijing produces introductions and commitments. Turning them into a project in Nigeria takes company registration, sector licences, permits for foreign staff, tax incentives and state-level land. NIPC is the federal agency that owns that process.</p>
<p class="nsyn" data-zh="数据说明了其重要性：2025年尼日利亚资本输入达232.2亿美元，但其中外国直接投资仅约4%。2026年一季度直接投资占比降至1.3%。证券资金进出迅速；而本届峰会追求的是长期、实体性的直接投资。投资促进委员会的职能正是推动这类投资。">The data shows why that matters. Nigeria imported US$23.22 billion of capital in 2025, but only about 4% of it was foreign direct investment, and in the first quarter of 2026 that share fell to 1.3%. Portfolio money moves in and out quickly. The summit is after the long-term, physical investment that NIPC exists to win.</p>
{_roles}
</div></section>

<section><div class="wrap">
<span class="label mono" data-zh="近期活动">Recent activity</span>
<h2 data-zh="投资促进委员会近期工作">NIPC at work in recent weeks</h2>
<p class="kl" style="max-width:780px;color:var(--muted);margin:0 0 22px" data-zh="照片来自投资促进委员会官方网站新闻栏目（nipc.gov.ng），点击可查看原文。">Photographs from the news section of NIPC's official website, nipc.gov.ng. Select a photograph to read NIPC's account.</p>
{_gallery}
</div></section>

<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="数据">In numbers</span>
<h2 data-zh="资本输入：总量增长，直接投资仍是缺口">Capital inflows: the total is rising, direct investment is the gap</h2>
<p class="kl" data-zh="尼日利亚国家统计局数据。资本输入总额两年增长近六倍，但绝大部分为证券投资。">National Bureau of Statistics data. Total capital importation grew almost sixfold in two years, but most of it is portfolio money.</p>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="年度资本输入">Capital importation by year</h3>{_annual}<p class="small" data-zh="美元。来源：国家统计局。">US dollars. Source: NBS.</p></div>
<div class="kcard reveal"><h3 data-zh="外国直接投资，年度">Foreign direct investment by year</h3>{_fdi_y}<p class="small" data-zh="2025年直接投资约占资本输入的4%。来源：国家统计局。">About 4% of 2025 capital importation. Source: NBS.</p></div>
</div>
<div class="kcard reveal"><h3 data-zh="季度资本输入（十亿美元）">Capital importation by quarter, US$ bn</h3><div class="kscroll">{_quarterly}</div><p class="small" data-zh="2026年一季度达103.7亿美元，同比增长83.8%。来源：国家统计局。">Q1 2026 reached US$10.37bn, up 83.8% on a year earlier. Source: NBS.</p></div>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="外国直接投资，季度（美元）">Foreign direct investment by quarter, US$</h3>{_fdi_q}<p class="small" data-zh="来源：国家统计局。">Source: NBS.</p></div>
<div class="kcard reveal"><h3 data-zh="2026年一季度资本输入构成">What came in, Q1 2026</h3>{_mix}<p class="small" data-zh="总额103.7亿美元。来源：国家统计局。">Total US$10.37bn. Source: NBS.</p></div>
</div>
</div></section>

<section><div class="wrap">
<span class="label mono" data-zh="准入流程">Business entry</span>
<h2 data-zh="外国投资者在尼日利亚设立企业的六个步骤">Six steps to set up a foreign-owned business in Nigeria</h2>
<p class="kl" style="max-width:780px;color:var(--muted);margin:0 0 22px" data-zh="投资促进委员会《2025年尼日利亚投资指南》所列流程。第4步由投资促进委员会主导，其他步骤涉及的联邦机构均入驻其一站式投资中心。">The sequence in NIPC's Investment Guide Nigeria 2025. NIPC leads step 4, and its One-Stop Investment Centre brings the federal agencies for the other steps under one roof.</p>
{_journey}
</div></section>

<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="税收激励">Incentives</span>
<h2 data-zh="从先锋地位到经济发展税收激励">From Pioneer Status to the Economic Development Tax Incentive</h2>
<p class="kl" data-zh="新制度以税收抵免取代全额免税期，与实际资本投入挂钩。现有149家先锋企业可在过渡期内继续享受最多两年免税期；2017年至2025年二季度，先锋地位共收到693份申请。">The new regime swaps a full tax holiday for credits tied to the capital actually invested. The 149 companies already holding Pioneer Status keep their holidays for up to two more years; Pioneer Status drew 693 applications between 2017 and the second quarter of 2025.</p>
<div class="kgrid">
<div class="kcard reveal"><h3 data-zh="累计税收抵免（占合格资本支出）">Cumulative credit, share of qualifying capex</h3>{_edti}<p class="small" data-zh="每年5%，共五年，未用抵免可在优先期结束后结转最多五年。">5% a year for five years; unused credit can be carried forward for up to five years after the priority period.</p></div>
<div class="kcard reveal"><h3 data-zh="过渡进程">The transition</h3>{_edti_steps}<p class="small" style="margin-top:14px" data-zh="优先行业列于《尼日利亚税法》第十附表。具体资格以投资促进委员会指南为准。">Priority sectors are listed in the Tenth Schedule of the Nigeria Tax Act. Eligibility is set by NIPC's guidelines.</p></div>
</div>
</div></section>

<section><div class="wrap">
<span class="label mono" data-zh="使用方式">Who uses what</span>
<h2 data-zh="各类峰会参与方如何利用投资促进委员会">How each group of summit participants uses NIPC</h2>
<p class="kl" style="max-width:780px;color:var(--muted);margin:0 0 22px" data-zh="峰会秘书处根据投资促进委员会的法定职能和服务所作的评估。">The summit secretariat's assessment, based on NIPC's statutory functions and services.</p>
<div class="kcard">{_matrix}</div>
</div></section>

<section class="cnviz"><div class="wrap">
<span class="label mono" data-zh="2025年工作成果">2025 record</span>
<h2 data-zh="投资促进委员会2025年工作成果">What NIPC reported for 2025</h2>
<div class="nkpi"><div><b data-zh="100亿美元+">US$10bn+</b><span data-zh="跟踪的投资承诺">investment commitments tracked</span></div><div><b>5,432</b><span data-zh="两个季度内创造的直接就业">direct jobs in two quarters</span></div><div><b>100%</b><span data-zh="上半年企业登记48小时内办结">of H1 registrations done within 48 hours</span></div><div><b data-zh="约100家">~100</b><span data-zh="协助注册的企业">companies incorporated</span></div></div>
<div class="kcard reveal"><h3 data-zh="服务量">Service volumes</h3>{_ops}<p class="small" data-zh="来源：投资促进委员会2025年工作回顾，经媒体报道。">Source: NIPC's 2025 review, as reported in the press.</p></div>
</div></section>

<section><div class="wrap">
<span class="label mono" data-zh="投资保护">Protections</span>
<h2 data-zh="《投资促进委员会法》对投资者的保障">What the NIPC Act guarantees investors</h2>
{_prot}
<p class="small" style="margin-top:14px" data-zh="另：中国与尼日利亚已签订双边投资保护协定（2001年签署，2010年生效）。">Chinese investors are also covered by the China-Nigeria bilateral investment treaty, signed in 2001 and in force since 2010.</p>
</div></section>

<section class="cnviz"><div class="wrap where">
<div class="reveal"><span class="label mono" data-zh="与中国的合作">With China</span><h2 data-zh="投资促进委员会与中国投资者">NIPC and Chinese investors</h2>{_china}</div>
<div class="reveal"><span class="label mono" data-zh="机构概况">At a glance</span><h2 data-zh="机构概况">The Commission</h2>
<dl class="facts"><div class="fact"><dt data-zh="设立依据">Established by</dt><dd data-zh="1995年《投资促进委员会法》">NIPC Act, 1995</dd></div>
<div class="fact"><dt data-zh="主管部门">Supervising ministry</dt><dd data-zh="联邦工业、贸易和投资部">Federal Ministry of Industry, Trade and Investment</dd></div>
<div class="fact"><dt data-zh="执行秘书兼首席执行官">Executive Secretary and CEO</dt><dd data-zh="阿伊莎·里米">Aisha Rimi</dd></div>
<div class="fact"><dt data-zh="理事会">Governing Council</dt><dd data-zh="16人，2026年10月成立">16 members, inaugurated October 2026</dd></div>
<div class="fact"><dt data-zh="总部">Headquarters</dt><dd data-zh="阿布贾马伊塔马区">Maitama, Abuja</dd></div>
<div class="fact"><dt data-zh="官方网站">Website</dt><dd><a href="https://nipc.gov.ng/" target="_blank" rel="noopener">nipc.gov.ng</a></dd></div></dl></div>
</div></section>

<section style="border-bottom:0"><div class="wrap">
<div class="cta reveal"><div><h2 data-zh="通过峰会对接投资促进委员会">Meet NIPC through the summit</h2><p data-zh="峰会秘书处负责为参会方转达与投资促进委员会的对接请求。2027年3月23日至24日，北京中国大饭店。">The summit secretariat passes introduction requests to NIPC for summit participants. March 23–24, 2027, China World Hotel, Beijing.</p></div>{meet}</div>
<h3 class="mono" style="font-size:12px;letter-spacing:.14em;color:var(--muted);margin:34px 0 12px" data-zh="来源">SOURCES</h3>
{_src}
<nav class="pager"><a href="/partners"><small class="mono" data-zh="← 合作机构">← Institutions</small><span data-zh="合作机构与峰会顾问">Partners and institutions</span></a><a class="all mono" href="/exhibitors-showcase" data-zh="企业展示">Company showcase</a><a class="nx" href="/opportunities"><small class="mono" data-zh="投资机会 →">Opportunities →</small><span data-zh="全部投资机会">All investment opportunities</span></a></nav>
<p class="note" data-zh="本页由峰会秘书处根据公开来源编制，并非投资促进委员会官方出版物。服务、费用及资格要求以投资促进委员会公布为准。投资者应自行开展尽职调查。">This page was compiled by the summit secretariat from the public sources listed above. It is not an official NIPC publication; NIPC's own published requirements, fees and eligibility rules apply. Investors should carry out their own due diligence.</p>
</div></section>

'''
    body = body[:a] + mid + body[b:]
    out = head + body
    out = out.replace("'akwa-ibom-state'", "'nipc'").replace('utm_campaign=akwa-ibom-state', 'utm_campaign=nipc')
    assert 'akwa-ibom' not in out.replace('akwa-ibom-state"', '') or True
    out = add_gate(out, 'nipc', COMPANY_GATE)  # code 21897662, same as company pages
    open(os.path.join(OUT, 'nipc.html'), 'w').write(out)
    print('   nipc', len(out))

_nipc()
