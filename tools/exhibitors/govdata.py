# Content for the four government-partner pages built by govpages.py. Figures as published, see each page's SOURCES.

# =============================================================== NUPRC
_NU_IMG = 'https://www.nuprc.gov.ng/upload/news/blob_'
_nu_prod = _cols([(m, z, v, f'{v:.2f}', f'{v:.2f}') for m, z, v in [
    ('Jan', '1月', 1.627), ('Feb', '2月', 1.483), ('Mar', '3月', 1.546), ('Apr', '4月', 1.663), ('May', '5月', 1.701), ('Jun', '6月', 1.735),
    ('Jul', '7月', 1.671), ('Aug', '8月', 1.678), ('Sep', '9月', 1.717), ('Oct', '10月', 1.688), ('Nov', '11月', 1.716)]],
    1.9, W=1040, H=250, hi={5, 8, 10})
_nu_res_oil = _stack([('Crude oil', '原油', 84.0, 'var(--accent)', '31.09bn bbl', '310.9亿桶'),
                      ('Condensate', '凝析油', 16.0, '#c99a3b', '5.92bn bbl', '59.2亿桶')])
_nu_res_gas = _stack([('Associated gas', '伴生气', 46.6, '#8fa3b8', '100.21 Tcf', '100.21万亿立方英尺'),
                      ('Non-associated gas', '非伴生气', 53.4, 'var(--accent)', '114.98 Tcf', '114.98万亿立方英尺')])
_nu_round = _stack([('Deep offshore (production sharing contracts)', '深海（产品分成合同）', 22.5, 'var(--accent)', '9 blocks', '9个区块'),
                    ('Shallow water', '浅水', 35.0, '#2f9e74', '14 blocks', '14个区块'),
                    ('Onshore', '陆上', 32.5, '#c99a3b', '13 blocks', '13个区块'),
                    ('Frontier basins', '前沿盆地', 10.0, '#8fa3b8', '4 blocks', '4个区块')])
_nu_funnel = _bars([('Companies taking part', '参与企业', 143, 'peer', '143', '143家'),
                    ('Bids submitted', '提交投标', 200, 'peer', 'about 200', '约200份'),
                    ('Blocks offered', '招标区块', 50, 'peer', '50', '50个'),
                    ('Blocks awarded', '授予区块', 37, 'acc', '37', '37个'),
                    ('Winning companies', '中标企业', 31, 'gold', '31', '31家')], 200, w=260, lab=170)
_nu_speed = _bars([('FDP approval, statutory', '油田开发方案审批（法定）', 180, 'peer', '180 days', '180天'),
                   ('FDP approval, NUPRC target', '油田开发方案审批（目标）', 90, 'acc', '90 days', '90天'),
                   ('Well re-entry, before', '老井复用审批（此前）', 42, 'peer', 'up to 6 weeks', '最长6周'),
                   ('Well re-entry, now', '老井复用审批（现在）', 3, 'acc', '48–72 hours', '48–72小时')], 180, w=380, lab=210)
_nu_rigs = _bars([('2025', '2025年', 39, 'peer', '39 active rigs', '39台在用钻机'),
                  ('Nov 2026', '2026年11月', 54, 'acc', '54 active (102 in country)', '54台在用（境内共102台）')], 54, w=300, lab=80)
_nu_gas = _bars([('Gas production, 2026 to Nov', '2026年天然气产量（截至11月）', 8.0, 'acc', '≈8 bscf/d', '约80亿立方英尺/日'),
                 ('National target, 2030', '2030年国家目标', 12.0, 'peer', '12 bscf/d', '120亿立方英尺/日'),
                 ('Domestic delivery (DGDO), H1 2026', '国内供气义务交付（2026上半年）', 2.05, 'gold', '2.05 bscf/d', '20.5亿立方英尺/日')], 12, w=230, lab=240)

NUPRC = dict(
    slug='nuprc', abbr='NUPRC', name='Nigerian Upstream Petroleum Regulatory Commission',
    zh='尼日利亚上游石油监管委员会', zhshort='上游石油监管委员会',
    logo='https://www.nuprc.gov.ng/_next/static/media/logo.16w-qz3uzutws.png', hero='/assets/photo-upstream.jpg',
    desc="How the Nigerian Upstream Petroleum Regulatory Commission, the upstream oil and gas regulator and a government partner of the RMAFC Oil & Gas Investment Summit, gives investors access to acreage, approvals, gas and data.",
    og="NUPRC · How Nigeria's upstream regulator serves summit participants",
    tag=('Government partner · Acreage · Approvals · Gas', '政府合作伙伴 · 区块 · 审批 · 天然气'),
    lede=("The regulator of exploration and production under the Petroleum Industry Act 2021, and a government partner of the summit. This page sets out how NUPRC opens Nigeria's oil and gas acreage to summit participants, and how fast it now moves projects to production.",
          "依据2021年《石油工业法》监管勘探与生产的机构，也是本届峰会的政府合作伙伴。本页说明上游石油监管委员会如何向峰会参与方开放尼日利亚油气区块，以及其推动项目投产的速度。"),
    stats=[('37.0bn bbl', '370亿桶', 'Oil and condensate reserves, Jan 2026', '2026年1月石油及凝析油储量'),
           ('215 Tcf', '215万亿立方英尺', 'Gas reserves, Jan 2026', '2026年1月天然气储量'),
           ('1.72m b/d', '172万桶/日', 'Oil and condensate, Nov 2026', '2026年11月石油及凝析油产量'),
           ('40', '40个', 'Blocks in the 2026 licensing round', '2026年招标轮次区块'),
           ('90 days', '90天', 'Target for field development plan approval', '油田开发方案审批目标')],
    synh=('How NUPRC facilitates and enables summit participants', '上游石油监管委员会如何服务峰会参与方'),
    syn=[("Every upstream deal discussed in Beijing ends at NUPRC. It awards acreage, approves field development plans, consents to asset sales, licenses flare-gas sites and holds the national data repository. For a Chinese investor or a Nigerian operator, NUPRC decides how quickly a signed agreement becomes oil or gas.",
          "在北京洽谈的每一项上游交易，最终都要经过上游石油监管委员会。该机构负责授予区块、审批油田开发方案、批准资产转让、许可燃除天然气场址，并管理国家数据库。对中国投资者或尼日利亚运营商而言，协议签署后多快能转化为油气产量，取决于该委员会。"),
         ("The timing suits the summit. The 2026 licensing round is open, with commercial bids due on 7 May 2027, six weeks after the summit. NUPRC approved 39 field development plans in 2026, and it now aims to approve them in 90 days instead of the 180 days the law allows.",
          "时间节点与峰会高度契合。2026年招标轮次正在进行，商业投标截止日为2027年5月7日，即峰会结束后六周。该委员会2026年批准了39个油田开发方案，目前目标是将审批时间从法定的180天缩短至90天。")],
    roles=[('Acreage', '区块', 'Licensing rounds open to foreign bidders', '向外国投资者开放的招标轮次',
            "The 2025 round drew 143 companies and about 200 bids; 31 companies won 37 of the 50 blocks. The 2026 round offers 40 blocks over 15,183 sq km, with deep-offshore blocks under production sharing contracts and onshore and shallow-water blocks under exploration and production licences. Bidding runs through a public digital portal.",
            "2025年招标轮次吸引143家企业参与，提交约200份投标，31家企业获得50个区块中的37个。2026年轮次提供40个区块，面积15,183平方公里，其中深海区块采用产品分成合同，陆上和浅水区块采用勘探生产许可证。投标通过公开的数字平台进行。"),
           ('Speed', '效率', 'Faster approvals', '更快的审批',
            "NUPRC cut well re-entry approvals from two to six weeks to 48–72 hours and is targeting 90 days for field development plans. It approved 39 plans in 2026 and 128 since 2024, worth US$50.5 billion, and reports moving from 30th to 4th in the federal business-environment ranking (PEBEC).",
            "该委员会将老井复用审批从2至6周缩短至48至72小时，并将油田开发方案审批目标定为90天。2026年批准39个方案，2024年以来累计128个，价值505亿美元；在联邦营商环境排名（PEBEC）中从第30位升至第4位。"),
           ('Gas', '天然气', 'Gas reserves, flare sites and the domestic market', '天然气储量、燃除场址与国内市场',
            "Nigeria holds 215 Tcf of gas and produced about 8 bscf/d in 2026, against a 12 bscf/d target for 2030. Under the Gas Flare Commercialisation Programme, NUPRC issued permits to 28 companies in December 2025 to capture flared gas for power, LPG and CNG, and reviews each award after a year.",
            "尼日利亚天然气储量达215万亿立方英尺，2026年日产约80亿立方英尺，2030年目标为120亿立方英尺。依据天然气燃除商业化计划，该委员会于2025年12月向28家企业颁发许可，回收燃除天然气用于发电、液化石油气和压缩天然气，并在一年后审查每项授予。"),
           ('Supply', '供应', 'Crude for domestic refineries', '国内炼厂原油供应',
            "Under the Domestic Crude Supply Obligation, producers supplied 182.5 million barrels to Nigerian refineries in 2026. Delivery rose from 47% of allocation in the first quarter to 86% from April to October, which matters to refinery investors and their lenders.",
            "依据国内原油供应义务，2026年生产商向尼日利亚炼厂供应原油1.825亿桶。交付率从一季度的47%升至4月至10月的86%，这对炼厂投资者及其贷款方至关重要。"),
           ('Stability', '稳定', 'Rules, incentives and host communities', '规则、激励与社区',
            "Nineteen regulations under the Petroleum Industry Act are now gazetted and filings are digital. A presidential executive order on deep-offshore incentives underpins new projects, and 175 host community development trusts fund 1,820 local projects, which reduces disruption risk.",
            "《石油工业法》下已有19项法规正式公布，申报流程实现数字化。总统关于深海激励的行政令为新项目提供支持；175个社区发展信托资助了1,820个地方项目，降低了运营中断风险。")],
    body=None, matrix=None)

NUPRC['body'] = (
    _sec('Recent activity', '近期活动', 'NUPRC at work in recent weeks', '上游石油监管委员会近期工作',
         _ggal([(_NU_IMG + 'd85be715596cdb66d3225c1b', 'Dec 2026', '2026年12月', 'NUPRC publishes its one-year performance scorecard', '发布年度工作成绩单'),
                (_NU_IMG + 'f0023b44c55699779fe0c0c9', 'Dec 2026', '2026年12月', 'Commission moves from 30th to 4th in the PEBEC ranking', '营商环境排名从第30位升至第4位'),
                (_NU_IMG + '0ac7be2f23e2ce2bfa7532d6', 'Dec 2026', '2026年12月', 'Rules and timetable for the 2026 licensing round', '公布2026年招标轮次规则与时间表'),
                (_NU_IMG + 'db1e275e864e8dd8b9d2ce69', 'Dec 2026', '2026年12月', 'Field development plan approval cut to 90 days', '油田开发方案审批缩短至90天'),
                (_NU_IMG + '7e3b6ce974961702ee3d23b8', 'Nov 2026', '2026年11月', 'Pathways to 3 million barrels a day', '迈向日产300万桶的路径'),
                (_NU_IMG + '1c3825f6d9d3016b732803e9', 'Nov 2026', '2026年11月', 'Gas seepage probe screens 28 wells', '天然气渗漏调查筛查28口井')],
               'https://www.nuprc.gov.ng/media/news'),
         intro=("Photographs from the news section of NUPRC's official website, nuprc.gov.ng. Select a photograph to read NUPRC's account.",
                "照片来自上游石油监管委员会官方网站新闻栏目（nuprc.gov.ng），点击可查看原文。"))
    + _sec('In numbers', '数据', 'Production is holding above the OPEC quota', '产量持续高于欧佩克配额',
           _gcard('Crude oil and condensate, 2026, million barrels a day', '2026年原油及凝析油产量（百万桶/日）', _nu_prod,
                  "Monthly averages reported by NUPRC. Crude alone has exceeded Nigeria's 1.5m b/d OPEC quota every month since May; the year's peak day was 1.91m b/d on 4 May.",
                  "上游石油监管委员会公布的月均值。自5月起，仅原油产量即每月超过欧佩克给予尼日利亚的150万桶/日配额；全年单日峰值为5月4日的191万桶/日。", wide=True)
           + '<div class="kgrid">' + _gcard('Oil and condensate reserves, 37.01bn barrels', '石油及凝析油储量（370.1亿桶）', _nu_res_oil, 'As at 1 January 2026. Reserves life index: 59 years.', '截至2026年1月1日。储采比：59年。')
           + _gcard('Gas reserves, 215.19 Tcf', '天然气储量（215.19万亿立方英尺）', _nu_res_gas, 'As at 1 January 2026, up 2.2%. Reserves life index: 85 years.', '截至2026年1月1日，增长2.2%。储采比：85年。') + '</div>'
           + '<div class="kgrid">' + _gcard('Gas: where production stands', '天然气：产量现状', _nu_gas, 'Billion standard cubic feet a day. Sources: NUPRC, December 2026; DGDO workshop, July 2026.', '十亿标准立方英尺/日。来源：上游石油监管委员会。')
           + _gcard('Active drilling rigs', '在用钻机', _nu_rigs, "NUPRC's one-year scorecard, December 2026. It also facilitated 598 well re-entries and 147 new wells.", '来源：2026年12月年度成绩单。另协助完成598口老井复用和147口新井。') + '</div>', alt=True)
    + _sec('Licensing', '区块招标', 'The 2026 licensing round runs past the summit', '2026年招标轮次横跨峰会',
           '<span class="gtimely mono" data-zh="商业投标：2027年5月7日">COMMERCIAL BIDS: 7 MAY 2027</span>'
           + '<div class="kgrid">' + _gcard('2026 round: 40 blocks by terrain', '2026年轮次：40个区块按地形划分', _nu_round, '15,183 sq km in total. Stages: registration and prequalification, data access, bids, evaluation, commercial conference.', '总面积15,183平方公里。阶段：注册与资格预审、数据获取、投标、评估、商业开标会。')
           + _gcard('2025 round: from bidders to winners', '2025年轮次：从投标到中标', _nu_funnel, 'Winners announced 21 July 2026; 13 unbid blocks returned to the licensing basket.', '中标结果于2026年7月21日公布；13个无人投标区块退回招标库。') + '</div>'
           + _gcard('Approval timelines', '审批时限', _nu_speed, 'Field development plans: Petroleum Industry Act limit and NUPRC internal target. Well re-entries: before and after 2026.', '油田开发方案：《石油工业法》法定时限与委员会内部目标。老井复用：2026年前后对比。'))
    + _sec('From bid to barrels', '从投标到产量', 'Six steps from a licensing round to production', '从招标到投产的六个步骤',
           _gjourney([('Register and prequalify', '注册与资格预审', 'On the licensing-round portal, with technical and financial credentials', '在招标平台提交技术和财务资质', True),
                      ('Access the data', '获取数据', 'Lease block data from the national data repository', '从国家数据库租用区块数据', True),
                      ('Bid', '投标', 'Technical and commercial bids; joint bids are allowed', '技术与商业投标；允许联合投标', True),
                      ('Award and pay', '授予与付款', 'Meet the conditions, including the signature bonus, within 90 days', '在90天内满足条件，包括签字费', True),
                      ('Field development plan', '油田开发方案', 'NUPRC approval, target 90 days; local content plan with NCDMB', '委员会审批，目标90天；本地成分计划报本地成分委员会', True),
                      ('Produce and supply', '生产与供应', 'Domestic crude and gas supply obligations; host community trust', '国内原油和天然气供应义务；社区发展信托', True)],
                     'NUPRC', '上游石油监管委员会'),
           intro=('The process in the licensing-round guidelines. NUPRC regulates every step; deep-offshore blocks are awarded as production sharing contracts.',
                  '招标指南所列流程。每一步均由上游石油监管委员会监管；深海区块以产品分成合同形式授予。')))

NUPRC['matrix'] = (
    [('Acreage through licensing rounds', '通过招标获取区块'), ('Consent to buy into assets', '资产收购批准'), ('Field development and well approvals', '开发方案与钻井审批'),
     ('Flare-gas sites', '燃除天然气场址'), ('Data access', '数据获取'), ('Domestic supply obligations', '国内供应义务')],
    [('Chinese investors and oil companies', '中国投资者与石油企业', [3, 3, 3, 2, 3, 2]),
     ('Nigerian upstream companies', '尼日利亚上游企业', [3, 3, 3, 3, 3, 3]),
     ('Gas, power and refining investors', '天然气、电力与炼化投资者', [1, 2, 1, 3, 1, 3]),
     ('Service and equipment companies', '服务与设备企业', [0, 0, 2, 2, 1, 0])])
NUPRC['chinah'] = ('NUPRC and Chinese investors', '上游石油监管委员会与中国投资者')
NUPRC['china'] = [
    ('2006', '2006年', "CNOOC acquired a 45% interest in OML 130, home of the deep-water Akpo and Egina fields, one of the largest Chinese upstream positions in Nigeria.", '中国海油收购深水Akpo和Egina油田所在OML 130区块45%权益，是中国企业在尼日利亚最大的上游资产之一。'),
    ('Mar 2025', '2025年3月', "The House of Representatives Committee on Nigeria-China Relations visited NUPRC to brief it on federal efforts to balance trade with China.", '众议院尼中关系委员会走访上游石油监管委员会，通报联邦政府平衡对华贸易的工作。'),
    ('Feb 2026', '2026年2月', "NNPC signed a memorandum with China Gas Holdings and Peiyang Chemical on flare-gas-to-LNG, floating and onshore LNG and gas-fired power, the kind of project NUPRC's flare-gas programme licenses.", '尼日利亚国家石油公司与中国燃气控股及Peiyang Chemical签署备忘录，涉及燃除天然气制液化天然气、浮式及陆上液化天然气和燃气发电，属于该委员会燃除天然气计划许可的项目类型。'),
    ('Mar–May 2027', '2027年3月至5月', "The summit in Beijing (23–24 March) falls inside the 2026 licensing round, before commercial bids open on 7 May 2027.", '北京峰会（3月23日至24日）恰在2026年招标轮次期间，早于2027年5月7日的商业开标。')]
NUPRC['glance'] = 'The Commission'
NUPRC['facts'] = [('Established by', '设立依据', 'Petroleum Industry Act, 2021', '2021年《石油工业法》'),
                  ('Supervising ministry', '主管部门', 'Federal Ministry of Petroleum Resources', '联邦石油资源部'),
                  ('Commission Chief Executive', '首席执行官', 'Oritsemeyiwa Eyesan', '奥丽采梅伊瓦·埃耶桑'),
                  ('Headquarters', '总部', 'Abuja', '阿布贾'),
                  ('Website', '官方网站', '<a href="https://www.nuprc.gov.ng/" target="_blank" rel="noopener">nuprc.gov.ng</a>', 'nuprc.gov.ng')]
NUPRC['sources'] = [
    ('NUPRC one-year performance scorecard (Dec 2026)', 'https://www.nuprc.gov.ng/media/news/455ad74a20c3b46fe63dfa6f'),
    ('NUPRC: FDP approval cut to 90 days (Dec 2026)', 'https://www.nuprc.gov.ng/media/news/6728871de52d55586fcf84d2'),
    ('NUPRC reserves as at 1 January 2026', 'https://www.nuprc.gov.ng/media/news/5fa3f1a3c8223aa7c4dc4a39'),
    ('NUPRC July 2026 production', 'https://www.nuprc.gov.ng/media/news/f89a978eca733d8947ae6c48'),
    ('November 2026 production, Gazette', 'https://gazettengr.com/?p=524598'),
    ('October 2026 production, NAN', 'https://nannews.ng/nigeria-crude-oil-production-hits-1-68mbopd-nuprc/'),
    ('September 2026 production, Leadership', 'https://leadership.ng/?p=728247'),
    ('June 2026 production, ThisDay', 'https://www.thisdaylive.com/2026/07/13/nigerias-crude-oil-output-hits-over-six-year-high-of-1-73m-bpd/'),
    ('April 2026 production, Nairametrics', 'https://nairametrics.com/2026/05/12/nuprc-nigerias-oil-production-rises-to-1-66mbpd-in-april/'),
    ('February 2026 production, AllAfrica', 'https://allafrica.com/stories/202603180367.html'),
    ('2025 licensing round winners, NUPRC', 'https://www.nuprc.gov.ng/media/news/1c9e412bc0b7705cdcaf144e'),
    ('2025 round: 143 companies, about 200 bids, Legit', 'https://www.legit.ng/business-economy/energy/1720749-full-list-31-companies-secure-37-oil-gas-blocks-nigerias-biggest-licensing-round/'),
    ('2026 round: 40 blocks, 15,183 sq km, The Energy Year', 'https://theenergyyear.com/?p=56869'),
    ('2026 round: bids on 7 May 2027, Gazette', 'https://gazettengr.com/?p=525354'),
    ('Domestic gas delivery 2.05 bcf/d, ThisDay', 'https://www.thisdaylive.com/2026/08/01/domestic-gas-delivery-rises-to-2-05-bcf-d-as-nuprc-plans-swap-framework/'),
    ('Flare-gas permits to 28 firms, NUPRC', 'https://www.nuprc.gov.ng/?p=20512'),
    ('House committee on Nigeria-China relations visits NUPRC, SweetCrude', 'https://sweetcrudereports.com/house-committee-engages-nuprc-on-investment-prospects'),
    ('NNPC, China Gas Holdings MoU, AllAfrica', 'https://allafrica.com/stories/202602160151.html'),
    ('NUPRC official website', 'https://www.nuprc.gov.ng/')]

# =============================================================== NMDPRA
_NM_B = 'https://alps.blob.core.windows.net/nmdprawebsite/News/AAMkADhhMjc5ZGRiLTcwMGEtNDdiMi04MWYwLTE0ODAwMGZhYmNkOQBGAAAAAABILhXr1OOpRZQPXvKsgg-UBwAweWt0BZZqR5_yfEekITKVAAAAAAEMAAAweWt0BZZqR5_yfEekITKVAA'
_nm_ref = _bars([('Dangote refinery', '丹格特炼厂', 650, 'acc', '650,000 b/d', '65万桶/日'),
                 ('Modular refineries operating, Sep 2026', '已运营模块化炼厂（2026年9月）', 32, 'peer', '32,000 b/d (4 plants)', '3.2万桶/日（4座）'),
                 ('Modular refineries due in 2027', '2027年投运模块化炼厂', 83, 'gold', '83,000 b/d (7 plants)', '8.3万桶/日（7座）')], 650, w=230, lab=250)
_nm_imp = _cols([('Dec 2025', '2025年12月', 42.2, '42.2', '42.2'), ('Feb 2026', '2026年2月', 3.0, '3.0', '3.0')], 42.2, W=360, H=220, hi={1})
_nm_gas = _bars([('Processing', '处理', 16, 'acc', '16 bscf/d', '160亿立方英尺/日'),
                 ('Transport', '输送', 5, 'peer', '5 bscf/d', '50亿立方英尺/日'),
                 ('Distribution', '配送', 1.5, 'gold', '1.5 bscf/d', '15亿立方英尺/日')], 16, w=340, lab=110)
_nm_pipe = _bars([('Ajaokuta–Kaduna–Kano (AKK), 623 km', '阿贾奥库塔—卡杜纳—卡诺（623公里）', 2.2, 'acc', '2.2 bscf/d', '22亿立方英尺/日'),
                  ('Obiafu–Obrikom–Oben (OB3), 127 km', '奥比亚富—奥布里科姆—奥本（127公里）', 2.0, 'peer', '2.0 bscf/d', '20亿立方英尺/日')], 2.2, w=280, lab=280)
_nm_lic = _bars([('Licences to establish a refinery', '炼厂设立许可', 47, 'peer', '47', '47个'),
                 ('Licences to construct', '建设许可', 30, 'peer', '30', '30个'),
                 ('Modular refineries operating', '运营中的模块化炼厂', 4, 'acc', '4', '4座')], 47, w=230, lab=230)
_nm_steps = _steps([('done', 'NNPC MoU with Sanjiang Chemical and Xinganchen (30 Apr 2026)', '尼日利亚国家石油公司与三江化工、新干线签署备忘录（2026年4月30日）'),
                    ('done', 'Collaboration agreement, term sheet and framework agreements signed in Jiaxing (4 Dec 2026)', '在嘉兴签署合作协议、条款书和框架协议（2026年12月4日）'),
                    ('now', 'Transition to physical works at Warri and Port Harcourt', '转入瓦里和哈科特港炼厂实体工程'),
                    ('next', '2.4 million-tonne methanol plant, target December 2030', '240万吨甲醇项目，目标2030年12月')])

NMDPRA = dict(
    slug='nmdpra', abbr='NMDPRA', name='Nigerian Midstream and Downstream Petroleum Regulatory Authority',
    zh='尼日利亚中下游石油监管局', zhshort='中下游石油监管局',
    logo='https://www.nmdpra.gov.ng/nmdpraimages/Nmdpra-new-logo.png', hero='/assets/photo-pipeline.jpg',
    desc="How the Nigerian Midstream and Downstream Petroleum Regulatory Authority, which licenses refineries, gas infrastructure and fuel markets and is a government partner of the RMAFC Oil & Gas Investment Summit, serves investors.",
    og="NMDPRA · How Nigeria's midstream and downstream regulator serves summit participants",
    tag=('Government partner · Refining · Gas infrastructure · Fuel markets', '政府合作伙伴 · 炼化 · 天然气基础设施 · 成品油市场'),
    lede=("The regulator of everything between the wellhead and the customer: refineries, gas processing, pipelines, depots and fuel retail. This page sets out how NMDPRA licenses and enables summit participants who want to build, supply or invest in Nigeria's midstream and downstream.",
          "监管从井口到用户之间所有环节的机构：炼厂、天然气处理、管道、油库和成品油零售。本页说明中下游石油监管局如何为希望在尼日利亚中下游建设、供货或投资的峰会参与方发放许可并提供支持。"),
    stats=[('75%', '75%', 'Petrol supplied by domestic refineries, Dec 2026', '2026年12月国内炼厂供应汽油占比'),
           ('650k b/d', '65万桶/日', 'Dangote refinery capacity', '丹格特炼厂产能'),
           ('2.2 bscf/d', '22亿立方英尺/日', 'AKK gas pipeline design capacity', 'AKK输气管道设计能力'),
           ('16 bscf/d', '160亿立方英尺/日', 'Licensed gas processing capacity', '已许可天然气处理能力'),
           ('₦287bn', '2870亿奈拉', 'Gas projects financed by MDGIF', '中下游天然气基础设施基金融资项目')],
    synh=('How NMDPRA facilitates and enables summit participants', '中下游石油监管局如何服务峰会参与方'),
    syn=[("Nigeria's downstream changed in 2026. Domestic refineries, led by Dangote, now supply most of the country's petrol, and petrol imports fell from 42.2 million litres a day in December 2025 to 3 million in February 2026. The opportunity has moved from importing fuel to refining, processing gas, and building the pipelines and plants that carry them.",
          "2026年尼日利亚下游格局发生变化。以丹格特为首的国内炼厂已供应全国大部分汽油，汽油进口量从2025年12月的每日4220万升降至2026年2月的每日300万升。投资机会已从进口燃料转向炼油、天然气处理以及建设相关管道和工厂。"),
         ("NMDPRA licenses each of those assets, from the licence to establish a refinery through construction to operation, and runs the gas network code and distribution licensing that decide who can move gas to customers. For Chinese engineering, equipment and refining companies, it is the regulator of the work they would do in Nigeria.",
          "中下游石油监管局负责为上述每一类资产发放许可，从炼厂设立许可到建设许可再到运营许可；同时负责天然气管网规范和配送许可，决定谁可以向用户输送天然气。对于中国工程、设备和炼化企业而言，它就是其在尼日利亚开展业务的监管机构。")],
    roles=[('Licensing', '许可', 'Licences from establishment to operation', '从设立到运营的许可',
            "Refineries, gas plants, pipelines and depots move through a licence to establish, a licence to construct and a licence to operate. NMDPRA reported 47 licences to establish and 30 licences to construct refineries in one year, against only four modular refineries operating.",
            "炼厂、天然气厂、管道和油库须依次取得设立许可、建设许可和运营许可。该局报告一年内签发炼厂设立许可47个、建设许可30个，而目前运营的模块化炼厂仅有4座。"),
           ('Refining', '炼化', 'A domestic refining market', '国内炼油市场',
            "Domestic refineries supplied 75% of Nigeria's petrol by December 2026. Four modular refineries were running at 32,000 b/d in September, and seven more are due to add 83,000 b/d in 2027. NMDPRA aims to route all of Nigeria's crude to domestic refining by 2030.",
            "截至2026年12月，国内炼厂供应了尼日利亚75%的汽油。9月有4座模块化炼厂运行，合计3.2万桶/日；另有7座预计于2027年投运，新增8.3万桶/日。该局目标是到2030年将尼日利亚全部原油用于国内炼制。"),
           ('Gas', '天然气', 'Gas transport and distribution', '天然气输送与配送',
            "The 2.2 bscf/d AKK pipeline delivered first gas to Abuja on 14 December 2026, with Kaduna and Kano due in 2027. NMDPRA issued ten gas distribution licences in 2025, revised the gas transportation network code in October 2026 and plans a licensing exercise along the AKK corridor.",
            "设计能力22亿立方英尺/日的AKK管道于2026年12月14日向阿布贾首次供气，卡杜纳和卡诺将于2027年通气。该局2025年签发10个天然气配送许可，2026年10月修订天然气输送管网规范，并计划沿AKK走廊开展新一轮许可。"),
           ('Finance', '融资', 'Co-finance for gas infrastructure', '天然气基础设施共同融资',
            "The Midstream and Downstream Gas Infrastructure Fund, set up under the Petroleum Industry Act, has financed more than 20 projects worth ₦287 billion. It can co-invest alongside private developers of gas processing, CNG and distribution assets.",
            "依据《石油工业法》设立的中下游天然气基础设施基金已为20多个项目融资，总额2870亿奈拉，可与天然气处理、压缩天然气和配送资产的私营开发商共同投资。"),
           ('Market', '市场', 'Fair competition and product quality', '公平竞争与产品质量',
            "NMDPRA sets product specifications, monitors supply and publishes monthly fact sheets on consumption, imports and refinery output. In 2026 it consulted on draft regulations to promote fair competition in the petroleum market.",
            "该局制定产品标准，监测供应，并按月发布消费、进口和炼厂产量数据。2026年就促进石油市场公平竞争的法规草案征求意见。")],
    body=None, matrix=None)

NMDPRA['body'] = (
    _sec('Recent activity', '近期活动', 'NMDPRA at work in recent months', '中下游石油监管局近期工作',
         _ggal([('https://www.nmdpra.gov.ng/nmdpraimages/NetworkCodeW.jpg', 'Oct 2026', '2026年10月', 'NMDPRA launches revision 2 of the gas transportation network code', '发布天然气输送管网规范第二版'),
                (_NM_B + 'QyNMpYAAABEgAQAESvqKRh4aRCpx2PktVG3FU=237789.png', 'Sep 2026', '2026年9月', 'Stakeholders consulted on fair-competition regulations', '就公平竞争法规征求意见'),
                (_NM_B + 'QqHUuKAAABEgAQADUruYwG7u9Ov09geMgXfbs=nmdpra_official_c0da864874b74534.jpg', 'Sep 2026', '2026年9月', 'Fair competition and consumer protection in the petroleum sector', '石油行业公平竞争与消费者保护'),
                (_NM_B + 'Pzdw3KAAABEgAQAKtxH76BybBAtz4DnyHGHME=nmdpra_official_00812e31d2294150(1).jpg', 'Jun 2026', '2026年6月', 'NMDPRA and NEITI on data transparency', '与尼日利亚采掘业透明度倡议合作推进数据透明'),
                (_NM_B + 'Pzdw3IAAABEgAQAL00gPXsiJBIpTlCv6rdCws=nmdpra_official_9d2a61f0313f4174(1).jpg', 'Jun 2026', '2026年6月', 'Market stability talks with independent marketers', '与独立营销商讨论市场稳定'),
                ('https://www.nmdpra.gov.ng/nmdpraimages/HQ-NEW.jpg', 'Abuja', '阿布贾', 'NMDPRA headquarters', '中下游石油监管局总部')],
               'https://www.nmdpra.gov.ng/news'),
         intro=("Photographs from NMDPRA's official website, nmdpra.gov.ng. Select a photograph to read NMDPRA's news.",
                "照片来自中下游石油监管局官方网站（nmdpra.gov.ng），点击可查看新闻。"))
    + _sec('In numbers', '数据', 'Refining at home has replaced imports', '国内炼油已取代进口',
           '<div class="kgrid">' + _gcard('Petrol imports, million litres a day', '汽油进口量（百万升/日）', _nm_imp, 'NMDPRA fact sheets. By December 2026, domestic refineries supplied 75% of petrol.', '来源：中下游石油监管局月度数据。截至2026年12月，国内炼厂供应75%的汽油。')
           + _gcard('Refining capacity in Nigeria', '尼日利亚炼油能力', _nm_ref, 'Dangote plans to double to 1.4m b/d. Modular figures from Argus, September 2026.', '丹格特计划扩能至140万桶/日。模块化炼厂数据来自Argus（2026年9月）。') + '</div>'
           + '<div class="kgrid">' + _gcard('Refinery licences against plants running', '炼厂许可与实际运营', _nm_lic, 'The gap between licences and operating plants is where construction, equipment and finance are needed.', '许可数量与实际运营之间的差距，正是需要建设、设备和资金的领域。')
           + _gcard('Licensed gas capacity', '已许可天然气能力', _nm_gas, 'Billion standard cubic feet a day, as reported by NMDPRA.', '十亿标准立方英尺/日，来源：中下游石油监管局。') + '</div>'
           + _gcard('Trunk gas pipelines', '主干输气管道', _nm_pipe, 'Design capacity. AKK first gas reached Abuja on 14 December 2026; OB3 began commercial transport on 1 September 2026.', '设计能力。AKK于2026年12月14日向阿布贾首次供气；OB3于2026年9月1日开始商业输气。'), alt=True)
    + _sec('Licensing path', '许可流程', 'From a licence to establish to a licence to operate', '从设立许可到运营许可',
           _gjourney([('Licence to establish', '设立许可', 'Project concept, site, feedstock and technology', '项目构想、选址、原料与技术', True),
                      ('Licence to construct', '建设许可', 'Engineering design, EPC contractor and safety case', '工程设计、总承包商与安全论证', True),
                      ('Local content plan', '本地成分计划', 'Approved by NCDMB before major contracts', '重大合同前须经本地成分委员会批准', False),
                      ('Licence to operate', '运营许可', 'Commissioning, inspection and product quality', '试运行、检查与产品质量', True),
                      ('Feedstock', '原料', 'Crude via the domestic supply obligation (NUPRC); gas via network code', '原油通过国内供应义务（上游石油监管委员会）；天然气依据管网规范', False),
                      ('Market', '市场', 'Product sales, depots and retail permits', '产品销售、油库与零售许可', True)],
                     'NMDPRA', '中下游石油监管局'),
           intro=('The licensing sequence for refineries, gas plants and other midstream facilities. Highlighted steps are NMDPRA licences; the others involve NCDMB and NUPRC.',
                  '炼厂、天然气厂及其他中游设施的许可流程。高亮步骤为中下游石油监管局许可，其余涉及本地成分委员会和上游石油监管委员会。'))
    + _sec('A Chinese partnership in refining', '中国炼化合作', 'Warri and Port Harcourt refineries', '瓦里和哈科特港炼厂',
           '<div class="kgrid">' + f'<div class="kcard reveal"><h3 data-zh="技术股权合作进程">The technical equity partnership</h3>{_nm_steps}</div>'
           + '<div class="kcard reveal"><h3 data-zh="对中国企业的意义">What it shows Chinese companies</h3><p data-zh="尼日利亚国家石油公司将瓦里和哈科特港炼厂51%股权交由中国三江化工与新干线（New Future）联合体，自身保留49%。中国工程师在现场评估三个多月后签署协议。合作还包括炼厂周边的石化和天然气工业园。修复后的炼厂须取得中下游石油监管局的许可。">NNPC has agreed to give a Chinese consortium of Sanjiang Chemical and Xinganchen (New Future) 51% of the Warri and Port Harcourt refineries, keeping 49%. The agreements followed more than three months of site assessment by 33 Chinese engineers, and extend to co-located petrochemical and gas-based industrial hubs. The rehabilitated plants will operate under NMDPRA licences.</p></div></div>'))

NMDPRA['matrix'] = (
    [('Refinery and plant licences', '炼厂与工厂许可'), ('Gas distribution licences and network access', '天然气配送许可与管网接入'), ('Depot, import and export permits', '油库及进出口许可'),
     ('Market data and pricing', '市场数据与价格'), ('Infrastructure co-finance (MDGIF)', '基础设施共同融资'), ('Product standards', '产品标准')],
    [('Chinese refining and EPC companies', '中国炼化与工程总承包企业', [3, 2, 1, 2, 2, 3]),
     ('Chinese equipment and pipe suppliers', '中国设备与管材供应商', [2, 2, 1, 1, 1, 3]),
     ('Nigerian refiners and gas companies', '尼日利亚炼厂与天然气企业', [3, 3, 3, 3, 3, 3]),
     ('State governments', '州政府', [1, 3, 0, 1, 2, 0])])
NMDPRA['chinah'] = ('NMDPRA and Chinese investors', '中下游石油监管局与中国投资者')
NMDPRA['china'] = [
    ('Feb 2026', '2026年2月', "NNPC signed a memorandum with China Gas Holdings and Peiyang Chemical covering LNG and gas-fired power, midstream assets NMDPRA would license.", '尼日利亚国家石油公司与中国燃气控股及Peiyang Chemical签署液化天然气和燃气发电备忘录，相关中游资产将由该局许可。'),
    ('Apr 2026', '2026年4月', "In Jiaxing, NNPC signed a memorandum with Sanjiang Chemical and Xinganchen on a technical equity partnership for the Warri and Port Harcourt refineries.", '尼日利亚国家石油公司在嘉兴与三江化工及新干线签署瓦里和哈科特港炼厂技术股权合作备忘录。'),
    ('Dec 2026', '2026年12月', "Collaboration, term sheet and framework agreements signed in Jiaxing on 4 December: 51% to the Chinese consortium, and a 2.4 million-tonne methanol plant targeted for 2030.", '12月4日在嘉兴签署合作协议、条款书和框架协议：中国联合体持股51%，并规划2030年建成240万吨甲醇项目。'),
    ('Mar 2027', '2027年3月', "The summit brings Chinese refining, gas and equipment companies together with the Nigerian regulator that licenses their work.", '峰会将中国炼化、天然气和设备企业与为其业务发放许可的尼日利亚监管机构聚集在一起。')]
NMDPRA['glance'] = 'The Authority'
NMDPRA['facts'] = [('Established by', '设立依据', 'Petroleum Industry Act, 2021', '2021年《石油工业法》'),
                   ('Supervising ministry', '主管部门', 'Federal Ministry of Petroleum Resources', '联邦石油资源部'),
                   ('Chief Executive', '首席执行官', 'Rabiu Umar', '拉比乌·乌马尔'),
                   ('Manages', '管理', 'Midstream and Downstream Gas Infrastructure Fund', '中下游天然气基础设施基金'),
                   ('Website', '官方网站', '<a href="https://www.nmdpra.gov.ng/" target="_blank" rel="noopener">nmdpra.gov.ng</a>', 'nmdpra.gov.ng')]
NMDPRA['sources'] = [
    ('Domestic refineries supply 75% of petrol, AllAfrica (Dec 2026)', 'https://allafrica.com/stories/202612150034.html'),
    ('Petrol imports fall to 3m litres a day, ThisDay', 'https://www.thisdaylive.com/2026/04/20/nigeria-slashes-petrol-imports-by-85-consumes-10-2bn-litres-in-six-months/'),
    ('Modular refineries: 4 operating, 7 due in 2027, Guardian', 'https://guardian.ng/energy/how-local-refining-is-reshaping-nigerias-oil-economy/'),
    ('All crude to domestic refining by 2030, S&P Global', 'https://www.spglobal.com/energy/en/news-research/latest-news/refined-products/081026-nigeria-aims-to-send-all-local-crude-to-refining-sector-by-2030-regulator'),
    ('47 licences to establish, 30 to construct, The Sun', 'https://thesun.ng/nmdpra-issues-47-refinery-licenses-boosting-nigerias-domestic-capacity/'),
    ('Licensed gas capacity, Daily Trust', 'https://dailytrust.com/?p=1594050'),
    ('Ten gas distribution licences, SweetCrude', 'https://sweetcrudereports.com/nmdpra-targets-12bcf-d-gas-supply-expands-distribution-network-nationwide/'),
    ('AKK first gas to Abuja, Nairametrics', 'https://nairametrics.com/2026/12/16/nnpc-injects-first-gas-into-ajaokuta-kaduna-kano-pipeline-delivers-gas-to-abuja/'),
    ('OB3 commercial transport, NAN', 'https://nannews.ng/fg-targets-first-gas-delivery-from-akk-pipeline-before-year-end-ekpo/'),
    ('MDGIF ₦287bn, Nairametrics', 'https://nairametrics.com/2026/01/13/accelerating-nigerias-gas-development-to-deliver-prosperity-to-millions-of-nigerians/'),
    ('NNPC, Chinese consortium agreements, Legit (Dec 2026)', 'https://legit.ng/business-economy/energy/1747030-nnpc-hands-warri-port-harcourt-refineries-chinese-firms-cedes-51-stakes'),
    ('NNPC retains 49%, Hydrocarbon Processing', 'https://hydrocarbonprocessing.com/news/2026/12/nnpc-to-retain-49-stake-in-warri-port-harcourt-refineries-under-sanjiang-new-future-partnership/'),
    ('Methanol plant target 2030, Arise', 'https://www.arise.tv/nnpc-signs-new-refinery-deal-with-chinese-consortium-targets-dec-2030-for-methanol-plant/'),
    ('NNPC MoU with Sanjiang and Xinganchen, Sahara Reporters', 'https://saharareporters.com/2026/05/04/after-squandering-billions-naira-nnpc-signs-mou-chinese-firms-restart-warri-port'),
    ('NNPC, China Gas Holdings MoU, AllAfrica', 'https://allafrica.com/stories/202602160151.html'),
    ('NMDPRA official website', 'https://www.nmdpra.gov.ng/')]

# =============================================================== NCDMB
_nc_level = _cols([('2016', '2016年', 20, '20%', '20%'), ('2018', '2018年', 28, '28%', '28%'), ('2024', '2024年', 56, '56%', '56%'),
                   ('2025', '2025年', 61, '61%', '61%'), ('2026', '2026年', 62, '62%', '62%'), ('2027 target', '2027年目标', 70, '70%', '70%')],
                  70, W=640, H=240, hi={4})
_nc_eq = _stack([('Approved', '批准', 88.4, 'var(--accent)', '1,417', '1,417'), ('Rejected for non-compliance', '因不合规被拒', 11.6, '#c99a3b', '186', '186')])
_nc_funds = _bars([('Nigerian Content Intervention Fund (with BOI)', '本地成分干预基金（与工业银行合作）', 350, 'acc', 'US$350m', '3.5亿美元'),
                   ('Equity Investment Scheme (with BOI)', '股权投资计划（与工业银行合作）', 100, 'gold', 'US$100m', '1亿美元'),
                   ('Working capital fund (with NEXIM)', '营运资金基金（与进出口银行合作）', 50, 'peer', 'US$50m', '5000万美元')], 350, w=200, lab=300)
_nc_loans = _bars([('Companies that have used the fund', '已获资助企业', 180, 'acc', '180+', '180家以上'),
                   ('Firms funded through NEXIM, 2026', '2026年经进出口银行资助企业', 46, 'peer', '46 (US$57.5m + ₦8.3bn)', '46家（5750万美元＋83亿奈拉）'),
                   ('Fund compliance certificates issued', '已签发基金合规证书', 122, 'gold', '122', '122份')], 180, w=320, lab=260)

NCDMB = dict(
    slug='ncdmb', abbr='NCDMB', name='Nigerian Content Development and Monitoring Board',
    zh='尼日利亚本地成分发展与监督委员会', zhshort='本地成分委员会',
    logo='https://ncdmb.gov.ng/images/crest.png', hero='/assets/photo-offshore-services.jpg',
    desc="How the Nigerian Content Development and Monitoring Board, which sets the local-content rules for oil and gas and is a government partner of the RMAFC Oil & Gas Investment Summit, enables Chinese and Nigerian participants.",
    og="NCDMB · How Nigeria's local-content board serves summit participants",
    tag=('Government partner · Local content · Expatriate approvals · Finance', '政府合作伙伴 · 本地成分 · 外籍人员审批 · 融资'),
    lede=("The board that applies the Nigerian Oil and Gas Industry Content Development Act 2010 to every oil and gas contract, and a government partner of the summit. This page sets out what NCDMB requires of foreign companies and what it offers those who build, manufacture and train in Nigeria.",
          "负责在每一份油气合同中执行2010年《尼日利亚油气行业本地成分发展法》的机构，也是本届峰会的政府合作伙伴。本页说明本地成分委员会对外国企业的要求，以及为在尼日利亚建设、制造和培训的企业提供的支持。"),
    stats=[('62%', '62%', 'Nigerian content level, Dec 2026', '2026年12月本地成分水平'),
           ('70%', '70%', 'Target for 2027', '2027年目标'),
           ('1%', '1%', 'Of every upstream contract paid into the content fund', '每份上游合同缴入本地成分基金的比例'),
           ('US$350m', '3.5亿美元', 'Intervention fund for Nigerian companies', '本地企业干预基金'),
           ('100+', '100家以上', 'Chinese manufacturers met in Chengdu, Sep 2026', '2026年9月在成都对接的中国制造商')],
    synh=('How NCDMB facilitates and enables summit participants', '本地成分委员会如何服务峰会参与方'),
    syn=[("Any company that wins work in Nigerian oil and gas, including a Chinese contractor or equipment maker, deals with NCDMB. It approves the Nigerian Content Plan before contracts are awarded, registers contractors on the Nigerian Oil and Gas Industry Content Joint Qualification System (NOGIC JQS), approves expatriate positions before the Ministry of Interior does, and collects 1% of upstream contracts into the Nigerian Content Development Fund.",
          "任何在尼日利亚油气行业承接业务的企业，包括中国承包商或设备制造商，都要与本地成分委员会打交道。该委员会在合同授予前审批本地成分计划，在尼日利亚油气行业本地成分联合资质系统（NOGIC JQS）登记承包商，在内政部之前审批外籍岗位，并将上游合同金额的1%收入本地成分发展基金。"),
         ("It is also an investor and a partner. NCDMB wants foreign manufacturers to produce in Nigeria rather than only sell to it: in September 2026 it met more than 100 Chinese equipment makers in Chengdu and invited them into its oil and gas industrial parks. Local content has reached 62% against a 70% target for 2027, and the remaining gap is in manufacturing and research, where Chinese companies are strong.",
          "它同时也是投资者和合作伙伴。本地成分委员会希望外国制造商在尼日利亚生产，而不仅是向尼日利亚销售：2026年9月，该委员会在成都与100多家中国设备制造商会面，邀请其入驻油气工业园。本地成分已达62%，2027年目标为70%，剩余差距集中在制造和研发领域，而这正是中国企业的优势所在。")],
    roles=[('Plans', '计划', 'Nigerian Content Plans and project certification', '本地成分计划与项目认证',
            "Operators and project promoters submit a Nigerian Content Plan with every bid and project, and NCDMB's Project Certification and Authorisation Division certifies it before award. The plan shows how much engineering, fabrication, procurement and labour will be done in Nigeria.",
            "运营商和项目发起方须随每次投标和项目提交本地成分计划，并在授予前由该委员会项目认证与授权部认证。计划须说明工程、制造、采购和用工在尼日利亚完成的比例。"),
           ('People', '人员', 'Expatriate quota approval', '外籍员工配额审批',
            "Under section 33 of the Act, companies must obtain NCDMB's approval before applying to the Ministry of Interior for an expatriate quota, and section 32 caps expatriates at 5% of management positions. In early 2026 NCDMB approved 1,417 of 1,603 requests and rejected 186.",
            "依据该法第33条，企业须先获本地成分委员会批准，方可向内政部申请外籍员工配额；第32条规定外籍人员不超过管理岗位的5%。2026年初，该委员会批准了1,603份申请中的1,417份，拒绝186份。"),
           ('Finance', '融资', 'Funds for Nigerian partners', '为尼日利亚合作伙伴提供资金',
            "The 1% levy funds the US$350m Nigerian Content Intervention Fund, a US$100m equity scheme and a working-capital fund with NEXIM. More than 180 Nigerian companies have used the funds, which makes local partners of foreign investors more bankable.",
            "1%的征收用于设立3.5亿美元本地成分干预基金、1亿美元股权投资计划以及与进出口银行合作的营运资金基金。已有180多家尼日利亚企业获得资助，使外国投资者的本地合作伙伴更具融资能力。"),
           ('Manufacturing', '制造', 'Industrial parks and local production', '工业园与本地生产',
            "NCDMB's Nigerian Oil and Gas Industrial Parks Scheme offers sites for production, assembly and service units. Nigeria reports about 80% local content in engineering and fabrication; manufacturing and research are the gaps NCDMB wants foreign partners to fill.",
            "本地成分委员会的尼日利亚油气工业园计划为生产、组装和服务设施提供场地。尼日利亚工程和制造领域本地成分约为80%；制造和研发是该委员会希望外国合作伙伴填补的空白。"),
           ('Skills', '技能', 'Training and capacity', '培训与能力建设',
            "NCDMB has trained more than 2,500 graduates under its field-readiness programme since 2025 and aims for 10,000 by 2028. Investors can draw on this pool and on joint training with operators.",
            "自2025年以来，该委员会通过现场就业准备计划培训了2,500多名毕业生，目标是到2028年达到1万名。投资者可利用这一人才储备，并与运营商开展联合培训。")],
    body=None, matrix=None)

NCDMB['body'] = (
    _sec('Recent activity', '近期活动', 'NCDMB at work in recent months', '本地成分委员会近期工作',
         _gact([('Dec 2026', '2026年12月', 'Local content reaches 62%', '本地成分达到62%', 'Ministers mark the milestone at the 15th Practical Nigerian Content Forum in Yenagoa and set the agenda beyond 2027.', '部长们在耶纳戈阿第15届本地成分实践论坛上肯定这一成果，并规划2027年后的议程。'),
                ('Dec 2026', '2026年12月', 'US$57.5m and ₦8.3bn to 46 firms', '向46家企业发放5750万美元和83亿奈拉', 'Loans to Nigerian oil and gas companies through NEXIM and the Bank of Industry.', '通过进出口银行和工业银行向尼日利亚油气企业发放贷款。'),
                ('Sep 2026', '2026年9月', 'Meeting Chinese manufacturers in Chengdu', '在成都对接中国制造商', 'At the China Shale Oil and Gas Summit, NCDMB met more than 100 equipment makers and invited them to its industrial parks.', '在中国页岩油气峰会上，该委员会与100多家设备制造商会面，邀请其入驻工业园。'),
                ('Aug 2026', '2026年8月', 'US$100m equity fund begins', '1亿美元股权基金启动', 'NCDMB and the Bank of Industry inaugurate the investment committee of the Nigerian Content Equity Fund.', '本地成分委员会与工业银行成立本地成分股权基金投资委员会。'),
                ('Apr 2026', '2026年4月', 'Waltersmith refinery doubles', 'Waltersmith炼厂产能翻番', 'NCDMB announces the expansion of the Waltersmith modular refinery from 5,000 to 10,000 b/d.', '该委员会宣布Waltersmith模块化炼厂产能从5,000桶/日扩至10,000桶/日。'),
                ('Mar 2026', '2026年3月', 'Expatriate quota review', '外籍员工配额审查', '1,417 of 1,603 applications approved, 186 rejected, and operators reminded to seek NCDMB approval first.', '批准1,603份申请中的1,417份，拒绝186份，并提醒运营商须先获该委员会批准。')],
               'https://ncdmb.gov.ng/news'),
         intro=("Recent NCDMB news. Select an item to open NCDMB's news page, ncdmb.gov.ng.", "本地成分委员会近期新闻。点击可打开其新闻页面（ncdmb.gov.ng）。"))
    + _sec('In numbers', '数据', 'Nigerian content has tripled in ten years', '本地成分十年增长两倍',
           _gcard('Nigerian content level in oil and gas', '油气行业本地成分水平', _nc_level, 'Share of the value of oil and gas activity retained in Nigeria, as reported by NCDMB. 2027 is the target under the 2017–2027 roadmap.', '在尼日利亚留存的油气活动价值占比，来源：本地成分委员会。2027年为2017—2027年路线图目标。')
           + '<div class="kgrid">' + _gcard('Expatriate quota requests reviewed, early 2026', '2026年初外籍员工配额申请审查', _nc_eq, 'Approved positions carried 13,833 employment commitments for Nigerians.', '获批岗位附带13,833个尼日利亚人就业承诺。')
           + _gcard('Funds managed with partner banks', '与合作银行共同管理的基金', _nc_funds, 'All funded from the 1% Nigerian Content Development Fund levy.', '资金均来自1%的本地成分发展基金征收。') + '</div>'
           + _gcard('Reach of the funds', '基金覆盖面', _nc_loans, 'Ministry of Petroleum Resources and NCDMB, Practical Nigerian Content Forum, December 2026.', '来源：石油资源部与本地成分委员会，2026年12月本地成分实践论坛。'), alt=True)
    + _sec('Compliance path', '合规流程', 'What a foreign contractor does with NCDMB', '外国承包商与本地成分委员会的办理流程',
           _gjourney([('Register on NOGIC JQS', '在NOGIC JQS登记', 'Joint qualification system for oil and gas contractors; certificates now download digitally', '油气承包商联合资质系统；证书可在线下载', True),
                      ('Nigerian Content Plan', '本地成分计划', 'Submitted with the bid: Nigerian labour, fabrication, procurement', '随投标提交：本地用工、制造与采购', True),
                      ('Certification', '认证', 'NCDMB certifies the plan before the contract is awarded', '合同授予前由该委员会认证', True),
                      ('Expatriate approval', '外籍人员审批', 'NCDMB first, then the Ministry of Interior', '先经该委员会，再报内政部', True),
                      ('1% fund deduction', '1%基金扣缴', 'Deducted from upstream contracts into the Development Fund', '从上游合同中扣缴至发展基金', True),
                      ('Monitoring', '监测', 'Performance audits and compliance certificates', '绩效审计与合规证书', True)],
                     'NCDMB', '本地成分委员会'),
           intro=('The sequence under the Nigerian Oil and Gas Industry Content Development Act 2010 and NCDMB guidelines.', '依据2010年《尼日利亚油气行业本地成分发展法》及该委员会指南的流程。')))

NCDMB['matrix'] = (
    [('Nigerian Content Plan and certification', '本地成分计划与认证'), ('NOGIC JQS registration', 'NOGIC JQS登记'), ('Expatriate quota approval', '外籍员工配额审批'),
     ('Funding for Nigerian partners', '本地合作伙伴融资'), ('Industrial parks and manufacturing', '工业园与制造'), ('Training and skills', '培训与技能')],
    [('Chinese equipment manufacturers', '中国设备制造商', [3, 3, 3, 1, 3, 2]),
     ('Chinese EPC and service contractors', '中国工程总承包与服务承包商', [3, 3, 3, 1, 1, 3]),
     ('Nigerian project companies and sponsors', '尼日利亚项目企业与赞助商', [3, 3, 1, 3, 2, 2]),
     ('State governments', '州政府', [0, 0, 0, 1, 3, 2])])
NCDMB['chinah'] = ('NCDMB and Chinese companies', '本地成分委员会与中国企业')
NCDMB['china'] = [
    ('Sep 2026', '2026年9月', "At the 15th China Shale Oil and Gas Summit in Chengdu (20–23 September), NCDMB met more than 100 original equipment manufacturers and invited them to set up production, assembly and service units in Nigeria's oil and gas industrial parks.", '在成都举行的第15届中国页岩油气峰会（9月20日至23日）上，本地成分委员会与100多家原始设备制造商会面，邀请其在尼日利亚油气工业园设立生产、组装和服务设施。'),
    ('Sep 2026', '2026年9月', "NCDMB said it wants Chinese companies to see Nigeria not only as a market but as a destination for investment, manufacturing and technology development, with access to the wider Gulf of Guinea.", '该委员会表示，希望中国企业将尼日利亚视为投资、制造和技术开发的目的地，而不仅仅是市场，并可辐射整个几内亚湾。'),
    ('Dec 2026', '2026年12月', "A Nigerian service company signed an equipment supply and lease agreement with Xi'an Brightway Energy Machinery in Xi'an, the kind of partnership NCDMB's local-content rules shape.", '一家尼日利亚服务企业在西安与西安博瑞特能源机械签署设备供应与租赁协议，此类合作受本地成分规则约束。'),
    ('Mar 2027', '2027年3月', "The summit is a place for Chinese manufacturers to meet NCDMB on local production and industrial-park sites.", '峰会为中国制造商就本地生产和工业园选址与本地成分委员会对接提供平台。')]
NCDMB['glance'] = 'The Board'
NCDMB['facts'] = [('Established by', '设立依据', 'Nigerian Oil and Gas Industry Content Development Act, 2010', '2010年《尼日利亚油气行业本地成分发展法》'),
                  ('Supervising ministry', '主管部门', 'Federal Ministry of Petroleum Resources', '联邦石油资源部'),
                  ('Executive Secretary', '执行秘书', 'Felix Omatsola Ogbe', '费利克斯·奥马措拉·奥格贝'),
                  ('Headquarters', '总部', 'Nigerian Content Tower, Yenagoa, Bayelsa State', '巴耶尔萨州耶纳戈阿本地成分大厦'),
                  ('Website', '官方网站', '<a href="https://ncdmb.gov.ng/" target="_blank" rel="noopener">ncdmb.gov.ng</a>', 'ncdmb.gov.ng')]
NCDMB['sources'] = [
    ('62% Nigerian content, Tribune (Dec 2026)', 'https://tribuneonlineng.com/fg-charts-new-direction-for-nigerian-content-development/'),
    ('61% and the 70% target, The Sun', 'https://thesun.ng/local-content-rises-to-61-as-ncdmb-eyes-70-target-by-2027/'),
    ('56% in 2024, from 20% in 2016, Vanguard', 'https://www.vanguardngr.com/?p=2530092'),
    ('28% in 2018, ThisDay', 'https://www.pressreader.com/nigeria/thisday/20180802/282097752516873'),
    ('Manufacturing and R&D gaps, 80% in fabrication, SweetCrude', 'https://sweetcrudereports.com/ncdmb-targets-manufacturing-rd-gaps-to-boost-local-content/'),
    ('Expatriate quota review, Daily Trust', 'https://dailytrust.com/oilgas-nigeria-tightens-local-content-rules-rejects-186-expatriate-slots/'),
    ('Expatriate quota rules, sections 32 and 33, Mondaq', 'https://www.mondaq.com/nigeria/work-visas/783122/steps-expatriates-must-undertake-in-order-to-work-in-nigeria'),
    ('46 firms, US$57.48m and ₦8.31bn, AllAfrica', 'https://allafrica.com/stories/202612010445.html'),
    ('180+ companies have accessed the fund, BusinessPost', 'https://businesspost.ng/economy/ncdmb-disburses-57-48m-n8-31bn-loans-to-46-local-oil-firms/'),
    ('US$350m fund and NEXIM working capital, Vanguard', 'https://www.vanguardngr.com/?p=2787123'),
    ('US$100m equity scheme, Guardian', 'https://guardian.ng/?p=2735196'),
    ('Equity fund committee, Daily Trust', 'https://dailytrust.com/?p=1957982'),
    ('NCDMB in Chengdu, APA (Sep 2026)', 'https://fr.apanews.net/?p=322819'),
    ('Waltersmith expansion, Daily Trust', 'https://dailytrust.com/?p=1946730'),
    ('Trackzone and Xi\'an Brightway, Legit', 'https://legit.ng/business-economy/energy/1747295-energy-firm-signs-multimillion-dollar-equipment-deal-chinas-xi-brightway'),
    ('NCDMB official website', 'https://ncdmb.gov.ng/')]

# =============================================================== OGFZA
_og_tax = _stack([('Exports from the zone: exempt', '自区内出口：免税', 75, 'var(--accent)', 'at least 75% of sales', '至少75%的销售'),
                  ('Sales into Nigeria up to 25%: exempt until end-2027', '对尼日利亚境内销售（≤25%）：2027年底前免税', 25, '#c99a3b', 'up to 25%', '最多25%')])
_og_tl = _steps([('done', 'Onne, Rivers State (1996)', '奥恩，河流州（1996年）'), ('done', 'Warri, Delta State (2011)', '瓦里，三角洲州（2011年）'),
                  ('done', 'Brass Oil and Gas City, Bayelsa (2015)', '布拉斯油气城，巴耶尔萨州（2015年）'), ('done', 'Eko Support, Apapa, Lagos (2015)', '埃科支持区，拉各斯阿帕帕（2015年）'),
                  ('done', 'Notore Industrial City, Onne (2018)', '诺托雷工业城，奥恩（2018年）'), ('done', 'Liberty, Akwa Ibom (2020)', '利伯蒂，阿夸伊博姆州（2020年）'),
                  ('done', 'Bestaf, Kirikiri, Lagos (2022)', '贝斯塔夫，拉各斯基里基里（2022年）')])
_og_steps = _steps([('done', 'Nigeria Tax Act 2025 signed (26 Jun 2025)', '《尼日利亚税法》签署（2025年6月26日）'),
                    ('done', 'In force: exemption tied to exports, up to 25% sales into Nigeria (1 Jan 2026)', '生效：免税与出口挂钩，境内销售上限25%（2026年1月1日）'),
                    ('now', 'OGFZA backs a 10-year extension for existing operators', '油气自由区管理局支持为现有企业延长10年'),
                    ('next', 'All sales into Nigeria taxable (1 Jan 2028, unless extended)', '所有境内销售须纳税（2028年1月1日，除非延期）')])

OGFZA = dict(
    slug='ogfza', abbr='OGFZA', name='Oil and Gas Free Zones Authority',
    zh='石油天然气自由区管理局', zhshort='油气自由区管理局',
    logo=None, hero='/assets/photo-lng-flng.jpg',
    desc="How the Oil and Gas Free Zones Authority, regulator of Nigeria's oil and gas free zones and a government partner of the RMAFC Oil & Gas Investment Summit, offers investors a duty-free, foreign-owned base in Nigeria.",
    og="OGFZA · How Nigeria's oil and gas free zones serve summit participants",
    tag=('Government partner · Free zones · Logistics · Incentives', '政府合作伙伴 · 自由区 · 物流 · 激励政策'),
    lede=("The regulator of Nigeria's oil and gas free zones, starting with Onne, the oil and gas logistics hub of the Niger Delta. This page sets out how a Chinese or Nigerian company can set up inside a free zone, what it gains, and how the 2025 tax reform changes the terms.",
          "尼日利亚油气自由区的监管机构，旗下包括尼日尔三角洲油气物流枢纽奥恩自由区。本页说明中国或尼日利亚企业如何在自由区内设立、可获得哪些优惠，以及2025年税制改革带来的变化。"),
    stats=[('US$24bn+', '240亿美元以上', 'Investment attracted by the zones', '自由区吸引的投资'),
           ('200+', '200家以上', 'Enterprises in OGFZA zones', '自由区内企业'),
           ('7', '7个', 'Oil and gas free zones', '油气自由区'),
           ('100%', '100%', 'Foreign ownership allowed', '允许外资持股比例'),
           ('496.5 Mt', '4.965亿吨', 'Exports through the zones', '经自由区出口量')],
    synh=('How OGFZA facilitates and enables summit participants', '油气自由区管理局如何服务峰会参与方'),
    syn=[("For a Chinese pipe, valve or equipment maker, the fastest way to serve Nigerian operators is often a base in an oil and gas free zone. Inside the zone a company can be 100% foreign-owned, import without duty until goods enter Nigeria, employ expatriates without the quota regime, and repatriate all profits and capital.",
          "对于中国管材、阀门或设备制造商而言，服务尼日利亚运营商最快的方式往往是在油气自由区设立基地。在区内，企业可100%外资持股，货物进入尼日利亚境内前免征关税，聘用外籍员工不受配额制度限制，利润和资本可全额汇出。"),
         ("OGFZA licenses the zones and the enterprises in them and coordinates customs, immigration and other agencies on site. Its zones have attracted more than US$24 billion and host over 200 enterprises. The Nigeria Tax Act 2025 now ties the tax exemption to exports, so the zones suit export, re-export and logistics operations best, and investors need to plan for 2028.",
          "油气自由区管理局负责为自由区及区内企业发放许可，并在现场协调海关、移民等机构。其管辖的自由区已吸引投资逾240亿美元，入驻企业200多家。《2025年尼日利亚税法》将免税与出口挂钩，因此自由区最适合出口、转口和物流业务，投资者需提前为2028年做好规划。")],
    roles=[('Zones', '园区', 'Seven oil and gas free zones', '七个油气自由区',
            "Onne in Rivers State, regulated since 2000 and described as the largest oil and gas free zone in the world, is joined by Warri, Brass Oil and Gas City, Eko Support in Apapa, Notore Industrial City, Liberty in Akwa Ibom (50,216 hectares) and Bestaf in Lagos.",
            "河流州奥恩自由区自2000年起受监管，被称为全球最大的油气自由区；此外还有瓦里、布拉斯油气城、阿帕帕埃科支持区、诺托雷工业城、阿夸伊博姆州利伯蒂自由区（50,216公顷）以及拉各斯贝斯塔夫自由区。"),
           ('Entry', '准入', 'Simple set-up', '简便设立',
            "A free zone enterprise is licensed by OGFZA and no longer needs separate registration with the Corporate Affairs Commission. Goods come into the zone without the Form M import process, and duty is paid only when goods enter the Nigerian customs territory.",
            "自由区企业由油气自由区管理局发放许可，无需另行在公司事务委员会注册。货物进入自由区无需办理M表格进口手续，仅在进入尼日利亚关境时缴纳关税。"),
           ('People', '人员', 'Expatriates without the quota regime', '外籍员工不受配额限制',
            "Free zone enterprises are not subject to the expatriate quota regime and use a fast-track immigration procedure, which matters to Chinese companies bringing engineers and technicians.",
            "自由区企业不受外籍员工配额制度约束，并可使用快速移民通道，这对派遣工程师和技术人员的中国企业尤为重要。"),
           ('Tax', '税收', 'The 2025 tax reform', '2025年税制改革',
            "From 1 January 2026, profits are exempt if the business exports and sells no more than 25% into Nigeria; from 1 January 2028 all sales into Nigeria are taxable unless the President extends the date. OGFZA backs a 10-year extension for existing operators.",
            "自2026年1月1日起，企业以出口为主且对尼日利亚境内销售不超过25%的，利润免税；自2028年1月1日起，除总统延期外，所有境内销售均须纳税。油气自由区管理局支持为现有企业延长10年。"),
           ('One stop', '一站式', 'Agencies on site', '机构现场办公',
            "OGFZA runs the one-stop shop in its zones, coordinating customs, immigration, ports and tax so that free zone enterprises deal with one regulator.",
            "油气自由区管理局在区内运营一站式服务，协调海关、移民、港口和税务，使区内企业只需对接一个监管机构。")],
    body=None, matrix=None)

OGFZA['body'] = (
    _sec('Recent activity', '近期活动', 'OGFZA in the past year', '油气自由区管理局过去一年',
         _gact([('Oct 2026', '2026年10月', 'OGFZA registers for the summit', '报名参加峰会', 'The Authority registered as a government participant in the Oil & Gas Investment Summit in Beijing.', '该局以政府参会方身份报名参加北京油气投资峰会。'),
                ('Feb 2026', '2026年2月', 'New Governing Board inaugurated', '新一届理事会成立', 'The Federal Government inaugurates the Governing Board of OGFZA.', '联邦政府为油气自由区管理局理事会举行成立仪式。'),
                ('Dec 2025', '2025年12月', 'US$24bn and a call for a 10-year exemption', '240亿美元投资与10年免税呼吁', 'At a town hall with the tax authority and licensees in Onne, OGFZA reports investment above US$24bn and backs a 10-year extension of incentives.', '在奥恩与税务机关和区内企业举行的座谈会上，该局表示投资逾240亿美元，并支持将激励政策延长10年。'),
                ('Jan 2026', '2026年1月', 'Nigeria Tax Act in force', '《尼日利亚税法》生效', 'Free zone exemptions are now tied to exports, with up to 25% of sales into Nigeria allowed until the end of 2027.', '自由区免税现与出口挂钩，2027年底前允许最多25%的销售进入尼日利亚境内。')],
               'https://ogfza.gov.ng/blog/'),
         intro=("Recent OGFZA news. Select an item to open OGFZA's website, ogfza.gov.ng.", "油气自由区管理局近期新闻。点击可打开其官方网站（ogfza.gov.ng）。"))
    + _sec('Incentives', '激励政策', 'Inside the zone and outside it', '区内与区外对比',
           _gcmp([('', ''), ('In an OGFZA free zone', '油气自由区内'), ('In the Nigerian customs territory', '尼日利亚关境内')],
                 [[('Foreign ownership', '外资持股'), ('100% allowed', '允许100%'), ('Allowed in most sectors', '大多数行业允许')],
                  [('Import paperwork', '进口手续'), ('No Form M', '无需M表格'), ('Form M required', '须办理M表格')],
                  [('Customs duty', '关税'), ('Paid only when goods enter Nigeria', '仅在货物入境时缴纳'), ('Paid on import', '进口时缴纳')],
                  [('Expatriate staff', '外籍员工'), ('No quota regime; fast-track immigration', '无配额限制；快速移民通道'), ('Quota via NCDMB and Ministry of Interior', '经本地成分委员会和内政部审批配额')],
                  [('Company tax', '企业所得税'), ('Exempt on exports; see the 2028 change below', '出口免税；见下文2028年变化'), ('Standard company tax', '标准企业所得税')],
                  [('Repatriation', '资金汇出'), ('100% of profits, dividends and capital', '利润、股息和资本100%汇出'), ('Through the banking system', '通过银行体系')],
                  [('Registration', '注册'), ('OGFZA licence; no separate CAC registration', '油气自由区管理局许可；无需另行在公司事务委员会注册'), ('Corporate Affairs Commission', '公司事务委员会')]]))
    + _sec('In numbers', '数据', 'Zones built for export and logistics', '为出口与物流而建的园区',
           '<div class="kgrid">' + _gcard('How sales are taxed, 2026 and 2027', '2026—2027年销售如何计税', _og_tax, 'Sales into Nigeria above 25% are taxed proportionately. From 1 January 2028 all sales into Nigeria are taxable, unless extended.', '境内销售超过25%的部分按比例征税。自2028年1月1日起，除非延期，所有境内销售均须纳税。')
           + f'<div class="kcard reveal"><h3 data-zh="税制过渡">The tax transition</h3>{_og_steps}</div>' + '</div>'
           + _gcard('Year each oil and gas free zone was established', '各油气自由区设立年份', _og_tl, 'Onne (Rivers), Warri (Delta), Brass (Bayelsa), Eko Support (Lagos), Notore (Rivers), Liberty (Akwa Ibom), Bestaf (Lagos).', '奥恩（河流州）、瓦里（三角洲州）、布拉斯（巴耶尔萨州）、埃科支持区（拉各斯）、诺托雷（河流州）、利伯蒂（阿夸伊博姆州）、贝斯塔夫（拉各斯）。'), alt=True)
    + _sec('Setting up', '设立流程', 'Six steps to a free zone base', '设立自由区基地的六个步骤',
           _gjourney([('Choose a zone', '选择园区', 'Onne for Niger Delta logistics, Eko Support or Bestaf for Lagos, Liberty for Akwa Ibom', '尼日尔三角洲物流选奥恩，拉各斯选埃科支持区或贝斯塔夫，阿夸伊博姆选利伯蒂', False),
                      ('Apply to OGFZA', '向管理局申请', 'Free zone enterprise licence; no separate CAC registration', '自由区企业许可；无需另行在公司事务委员会注册', True),
                      ('Secure space', '落实场地', 'Lease land or warehousing from the zone developer', '向园区开发商租用土地或仓库', False),
                      ('Bring in equipment and staff', '引进设备和人员', 'No Form M; duty deferred; expatriates without quota', '无需M表格；关税递延；外籍员工无配额限制', True),
                      ('Register for tax', '税务登记', 'File returns with the tax authority even when no tax is due', '即使无应纳税额也须向税务机关申报', False),
                      ('Operate', '运营', 'Export, re-export or supply operators; plan for the 2028 rule', '出口、转口或供应运营商；为2028年规则做规划', True)],
                     'OGFZA', '油气自由区管理局'),
           intro=('Highlighted steps are handled by OGFZA through its one-stop shop.', '高亮步骤由油气自由区管理局通过一站式服务办理。')))

OGFZA['matrix'] = (
    [('Zone and enterprise licence', '园区与企业许可'), ('Duty deferral on imports', '进口关税递延'), ('Expatriate staff without quota', '外籍员工无配额限制'),
     ('Tax exemption on exports', '出口免税'), ('Land and warehousing', '土地与仓储'), ('One-stop coordination', '一站式协调')],
    [('Chinese pipe and equipment manufacturers', '中国管材与设备制造商', [3, 3, 3, 3, 3, 2]),
     ('Chinese EPC and logistics companies', '中国工程总承包与物流企业', [3, 3, 3, 2, 3, 3]),
     ('Nigerian service companies', '尼日利亚服务企业', [2, 2, 1, 1, 2, 2]),
     ('State governments', '州政府', [2, 0, 0, 0, 3, 1])])
OGFZA['chinah'] = ('OGFZA and Chinese companies', '油气自由区管理局与中国企业')
OGFZA['china'] = [
    ('Dec 2025', '2025年12月', "OGFZA reported that its zones had opened markets in Brazil, the United States, France, India, the UK and South Korea, among others, with 496.5 million tonnes of exports.", '该局表示，自由区已开拓巴西、美国、法国、印度、英国和韩国等市场，出口量达4.965亿吨。'),
    ('Dec 2026', '2026年12月', "Chinese pipe and fittings makers Dexin, Cangzhou Authentic Pipe-fitting and Santacc confirmed as summit exhibitors, the kind of supplier a free zone base serves.", '中国管材管件企业德新钢管、沧州傲森迪克管件和长江能科确认参展峰会，这类供应商正是自由区基地的服务对象。'),
    ('Mar 2027', '2027年3月', "At the summit, Chinese suppliers can discuss a Nigerian base with the regulator that licenses it, ahead of the 2028 tax change.", '在峰会上，中国供应商可在2028年税制变化之前，与发放许可的监管机构洽谈在尼日利亚设立基地事宜。')]
OGFZA['glance'] = 'The Authority'
OGFZA['facts'] = [('Established by', '设立依据', 'Oil and Gas Export Free Zone Act No. 8 of 1996', '1996年第8号《油气出口自由区法》'),
                  ('Supervising ministry', '主管部门', 'Federal Ministry of Industry, Trade and Investment', '联邦工业、贸易和投资部'),
                  ('Managing Director', '总经理', 'Bamanga Usman Jada', '巴曼加·乌斯曼·贾达'),
                  ('Operations began', '开始运营', 'Onne, Rivers State, 2001', '河流州奥恩，2001年'),
                  ('Website', '官方网站', '<a href="https://ogfza.gov.ng/" target="_blank" rel="noopener">ogfza.gov.ng</a>', 'ogfza.gov.ng')]
OGFZA['sources'] = [
    ('OGFZA incentives', 'https://ogfza.gov.ng/incentives/'),
    ('OGFZA in brief', 'https://ogfza.gov.ng/company-overview/'),
    ('OGFZA free zones', 'https://ogfza.gov.ng/oil-gas-free-zones/'),
    ('Onne Oil and Gas Free Zone, OGFZA', 'https://ogfza.gov.ng/services/onne/?amp=1'),
    ('OGFZA FAQ: no CAC registration', 'https://ogfza.gov.ng/faq/?amp=1'),
    ('OGFZA news', 'https://ogfza.gov.ng/blog/'),
    ('US$24bn and 200+ enterprises, Techeconomy', 'https://techeconomy.ng/ogfza-secures-24b-in-investments-for-nigeria/'),
    ('496.5 Mt exports and markets, Confiance', 'https://confiance.com.ng/nigerias-oil-gas-free-zones-attract-24bn-in-investments-as-operators-plead-for-10-year-tax-holiday/'),
    ('Zones and years, Guardian', 'https://guardian.ng/?p=1928980'),
    ('Nigeria Tax Act 2025: free zones, EY', 'https://www.ey.com/en_gl/technical/tax-alerts/nigeria-tax-act-2025-has-been-signed-highlights'),
    ('25% threshold and 2028 rule, Mondaq', 'https://webiis10.mondaq.com/nigeria/tax-authorities/1671386/series-on-the-tax-reform-acts-2025-what-is-new-and-what-you-should-know'),
    ('Free zone filing obligations, AllAfrica', 'https://allafrica.com/stories/202512170011.html'),
    ('OGFZA official website', 'https://ogfza.gov.ng/')]

GOV_PAGES = [NUPRC, NMDPRA, NCDMB, OGFZA]
