import html, json, sys, os, re, urllib.parse
OUT = sys.argv[1]
SITE = 'https://www.rmafcinvestmentsummit2026.org'
MAIL = 'summit@rmafcinvestmentsummit2026.org'
E = html.escape

COMPANIES = [
 dict(slug='alfan-gas', name='Alfan Gas Nigeria Limited', zh='阿尔凡天然气尼日利亚有限公司',
  kicker=('Midstream gas · Gas processing', '中游天然气 · 天然气处理'),
  lede=('An established Delta State LPG supplier, in business since 2017, now developing a natural gas processing plant to produce its own LPG, propane, butane, condensate and lean gas for Nigeria\'s domestic and industrial markets.',
        '一家自2017年起经营的三角洲州液化石油气供应商，现正开发天然气处理厂，自主生产液化石油气、丙烷、丁烷、凝析油和贫气，供应尼日利亚国内及工业市场。'),
  facts=[('Project','项目','Natural gas processing plant (NGPP)','天然气处理厂（NGPP）'),
         ('Raw gas capacity','原料气处理能力','50 MMSCFD (large plant) to 100+ MMSCFD (industrial scale)','5,000万立方英尺/日（大型）至1亿立方英尺/日以上（工业级）'),
         ('Products','产品','LPG, commercial propane, butane, white and brown condensate, lean gas; ethane where economic','液化石油气、商用丙烷、丁烷、白/棕凝析油、贫气；经济可行时回收乙烷'),
         ('Stage','阶段','Concept: plant sizing and configuration under study','概念阶段：工厂规模与配置研究中'),
         ('Current business','现有业务','Bulk sale, distribution and supply of LPG to gas retail plants, manufacturers and power generators','向燃气零售站、制造企业及发电企业批量销售、分销和供应液化石油气'),
         ('Established','成立','2017; incorporated as a limited company in 2019 (RC 1551803)','2017年；2019年注册为有限公司（注册号1551803）'),
         ('Chief executive','首席执行官','Okogwu Emmanuel','Okogwu Emmanuel'),
         ('Head office','总部','Obiaruku, Delta State','三角洲州奥比亚鲁库')],
  about=[('Alfan Gas Nigeria is a privately owned indigenous company. It started in 2017 as Alfan Gas Nigeria Enterprises and became a limited company in 2019 as its LPG sales and distribution business grew. It supplies LPG in bulk to gas retail plants, manufacturers and power generators, and holds 2026 offtake permits for LPG and propane. The processing plant moves the company upstream of its own supply.',
          'Alfan天然气尼日利亚有限公司是一家私营本土企业，2017年以Alfan Gas Nigeria Enterprises名义创立，随着液化石油气销售与分销业务的增长，于2019年改制为有限公司。公司向燃气零售站、制造企业和发电企业批量供应液化石油气，并持有2026年液化石油气及丙烷提货许可。天然气处理厂项目将使公司向供应链上游延伸。'),
         ('The plant is designed to separate raw natural gas or associated gas into products with clear Nigerian demand: LPG for homes and industry, propane for industrial heating, petrochemical feedstock and power, butane for LPG blending, condensates for refineries and petrochemicals, and methane-rich lean gas for power, CNG, LNG and industrial supply.',
          '该处理厂旨在将原料天然气或伴生气分离为尼日利亚市场需求明确的产品：供家庭和工业使用的液化石油气，用于工业供热、石化原料和发电的丙烷，用于液化石油气调和的丁烷，供炼油和石化使用的凝析油，以及用于发电、压缩天然气、液化天然气和工业供气的富甲烷贫气。'),
         ('The core process train covers inlet separation, gas sweetening, dehydration, refrigeration or cryogenic NGL recovery, fractionation, condensate stabilisation, compression, LPG storage, loading facilities and safety systems.',
          '核心工艺包括入口分离、天然气脱硫、脱水、制冷或深冷天然气凝液回收、分馏、凝析油稳定、压缩、液化石油气储存、装车设施及安全系统。')],
  seeking=[('Equity and project finance for the processing plant','处理厂的股权投资与项目融资'),
           ('EPC contractors with gas-processing experience','具有天然气处理经验的EPC承包商'),
           ('Suppliers of separation, sweetening, NGL recovery, fractionation and compression packages','分离、脱硫、凝液回收、分馏及压缩成套设备供应商'),
           ('Offtakers for LPG, propane and condensate','液化石油气、丙烷及凝析油承购方')],
  docs=[('Company profile','公司简介'),('Corporate registration (CAC)','公司注册文件（CAC）'),('2026 tax clearance certificate','2026年完税证明'),('2026 LPG and propane offtake permits','2026年液化石油气及丙烷提货许可')],
  sources=[]),

 dict(slug='reditto-centrale', name='Reditto Centrale', zh='Reditto Centrale 投资促进与产业合作',
  kicker=('Downstream · Petrochemicals', '下游 · 石油化工'),
  lede=('An investment-promotion and industrial-partnership firm bringing manufacturers into Nigeria\'s downstream petrochemical sector, built on feedstock from Nigeria\'s domestic refineries.',
        '一家投资促进与产业合作机构，致力于引导制造企业进入尼日利亚下游石化行业，以尼日利亚国内炼油厂的原料为基础。'),
  facts=[('Focus','重点领域','Polymers (polypropylene, polyethylene), lubricant blending, paints and coatings, fertiliser inputs','聚合物（聚丙烯、聚乙烯）、润滑油调和、涂料、化肥原料'),
         ('Feedstock','原料','Domestic refinery output: polypropylene, polyethylene, base oils, solvents and sulfur','国内炼油厂产品：聚丙烯、聚乙烯、基础油、溶剂和硫磺'),
         ('Target sectors','目标行业','Ten, led by flexible and rigid packaging, woven sacks, plastic pipes and household products','十个行业，首批包括软包装、硬包装、编织袋、塑料管材及家居用品'),
         ('Location','区位','Lekki industrial corridor, Lagos','拉各斯莱基工业走廊'),
         ('Model','模式','Connects manufacturers with feedstock, finance, free-zone and government support','为制造企业对接原料、融资、自由区及政府支持'),
         ('Chief executive','首席执行官','Temitope Osho','Temitope Osho')],
  about=[('Nigeria now has a large domestic source of polypropylene, polyethylene, base oils, solvents and sulfur, with the Dangote Refinery and Petrochemical Complex at Ibeju-Lekki on the Lekki corridor. Reditto Centrale helps manufacturers turn that feedstock into finished goods made in Nigeria rather than exported as raw material.',
          '尼日利亚现已拥有聚丙烯、聚乙烯、基础油、溶剂和硫磺的大规模国内来源，丹格特炼油及石化综合体即位于莱基走廊的伊贝朱-莱基。Reditto Centrale 帮助制造企业将这些原料转化为尼日利亚本地制造的成品，而非以原料形式出口。'),
         ('It has mapped ten manufacturing sectors that use this output as direct raw material. The first wave is flexible packaging, rigid packaging, polypropylene woven sacks, plastic pipes and fittings, and household products. The second wave is automotive plastics, plastic compounding, lubricant blending, and paints and coatings, with sulfuric acid and fertiliser as a strategic sector. These are target sectors with indicative feedstock needs, not committed investors.',
          '公司梳理了十个以上述产品为直接原料的制造行业。首批为软包装、硬包装、聚丙烯编织袋、塑料管材管件及家居用品；第二批为汽车塑料件、塑料改性造粒、润滑油调和以及涂料，硫酸及化肥为战略性行业。以上为具有指示性原料需求的目标行业，并非已承诺的投资方。'),
         ('Reditto works in three steps: it identifies manufacturers and defines each one\'s feedstock needs; introduces them to feedstock suppliers, free-zone operators, financiers and agencies; and coordinates the parties so that site, finance and approvals line up. The Lekki corridor puts feedstock, free-zone and port infrastructure in one place.',
          'Reditto的工作分三步：识别制造企业并明确其原料需求；为其对接原料供应商、自由区运营商、融资方及政府机构；协调各方，使选址、融资与审批同步推进。莱基走廊将原料、自由区和港口基础设施集中于一地。')],
  seeking=[('Chinese manufacturers of plastics, packaging, lubricants, coatings and fertilisers','塑料、包装、润滑油、涂料及化肥领域的中国制造企业'),
           ('Financiers for downstream industrial projects','下游工业项目的融资方'),
           ('Free-zone operators and industrial-park developers','自由区运营商及产业园开发商'),
           ('Equipment suppliers for compounding and blending plants','改性造粒及调和工厂的设备供应商')],
  docs=[('Partner brief','合作伙伴简介')],
  sources=[]),

 dict(slug='hilltop-global', name="Hilltop Global Oil and Gas Solutions Int'l Ltd", zh='希尔托普环球油气解决方案国际有限公司',
  own_photos=True,
  kicker=('Upstream · Marginal field', '上游 · 边际油田'),
  lede=('An indigenous engineering and oilfield-services company that now holds 100% of the Alaoma heavy-oil field in Imo State, and is seeking investment to re-enter its existing wells and drill new ones.',
        '一家尼日利亚本土工程及油田服务公司，现100%持有伊莫州Alaoma重油油田，正在寻求投资以重新进入现有油井并钻探新井。'),
  facts=[('Asset','资产','Alaoma marginal field, OML 53 South','Alaoma边际油田，OML 53南部'),
         ('Location','位置','Umuneke Ngo community, Ngor Okpala LGA, Imo State (onshore Niger Delta)','伊莫州Ngor Okpala地方政府区Umuneke Ngo社区（尼日尔三角洲陆上）'),
         ('Licence','许可证','Petroleum Prospecting Licence (PPL) 224, 100% held','石油勘探许可证（PPL）224，100%持有'),
         ('Licence granted','授予日期','28 June 2022, by NUPRC','2022年6月28日，由NUPRC授予'),
         ('Licence area','许可区面积','34.06 km²','34.06平方公里'),
         ('Discovery','发现','Discovered by Chevron in 1996; existing wells on the field','1996年由雪佛龙发现；油田上已有油井'),
         ('Crude','原油','Heavy, biodegraded oil, 8–18° API','重质生物降解原油，API度8–18°'),
         ('Status','现状','Land and site preparation complete; drilling rig selected; NUPRC approval for well re-entry in progress','土地及场地准备已完成；钻机已选定；油井重入的NUPRC审批正在办理'),
         ('Group CEO','集团首席执行官','Dr Charles Osazuwa','Charles Osazuwa博士'),
         ('Offices','办公地点','Benin City (head office), Abuja, Houston','贝宁城（总部）、阿布贾、休斯敦')],
  about=[('Hilltop holds Petroleum Prospecting Licence 224 over the Alaoma marginal field, awarded by the Nigerian Upstream Petroleum Regulatory Commission (NUPRC) on 28 June 2022 and registered as 100% held by Hilltop. The field lies in the south-east of OML 53, onshore Imo State. Chevron discovered it in 1996, and fluid typing shows heavy, biodegraded oil of 8 to 18° API with large resource volumes. Jisike, in the north-west of the same block, is already in production.',
          'Hilltop持有Alaoma边际油田的第224号石油勘探许可证，该许可证由尼日利亚上游石油监管委员会（NUPRC）于2022年6月28日授予，登记为Hilltop 100%持有。油田位于伊莫州陆上OML 53区块东南部，1996年由雪佛龙发现。流体分析显示其为API度8至18°的重质生物降解原油，资源量较大。同一区块西北部的Jisike油田已投入生产。'),
         ('Groundwork on the field is done. Survey and mapping of the operating area, engagement with landowners across the host communities, land acquisition for well re-entry and the facilities layout, and site clearing are all complete. A drilling rig has been inspected and selected, and Hilltop is obtaining NUPRC approval to re-enter the existing Chevron wells and to drill new wells.',
          '油田前期工作已经完成：作业区勘测与测绘、与各东道社区土地所有者的沟通、油井重入及设施布局所需土地的征用以及场地清理均已完工。公司已完成钻机考察与选定，并正在申请NUPRC批准，以重新进入雪佛龙原有油井并钻探新井。'),
         ('Hilltop started as an engineering, procurement and construction (EPC) and oilfield-services company and still runs that business. Its work includes supplying pressure control valves for well operations to NNPC Exploration & Production Ltd, bill-of-materials and cost control for a 120 MMSCFD gas compression and dehydration plant on OML 111, and engineering support for the design of a 29-tank LPG storage terminal at Ovade-Ogharefe. It runs a quality management system aligned with ISO 9001:2015.',
          'Hilltop最初是一家工程、采购与施工（EPC）及油田服务公司，目前仍经营该业务。其业绩包括：为尼日利亚国家石油公司勘探与生产有限公司（NEPL）供应油井作业用压力控制阀；为OML 111区块一座日处理1.2亿标准立方英尺的天然气压缩脱水厂提供物料清单及成本控制服务；为Ovade-Ogharefe一座含29个储罐的液化石油气储运站的设计提供工程支持。公司按照ISO 9001:2015标准运行质量管理体系。')],
  seeking=[('Equity or development finance to re-enter the existing wells and drill new ones','用于重入现有油井及钻探新井的股权投资或开发融资'),
           ('Technical partners with heavy-oil production experience','具有重油开采经验的技术合作伙伴'),
           ('Drilling, well-services and early-production-facility contractors','钻井、井下作业及早期生产设施承包商'),
           ('Offtakers and refiners for heavy crude','重质原油的承购方及炼厂')],
  docs=[('Company profile, with field survey and rig inspection photographs','公司简介（附油田勘测及钻机考察照片）'),
        ('NUPRC licence record for PPL 224','PPL 224的NUPRC许可证登记记录')],
  sources=[('NUPRC concession situation, 1 April 2026','https://www.nuprc.gov.ng/wp-content/uploads/2026/04/NUPRC-Concession-Situation-@-1st-April-2026-V.1.pdf')]),

 dict(slug='boj-energy', name='BOJ Energy Ltd', zh='BOJ能源有限公司',
  kicker=('Upstream · Producing assets', '上游 · 在产资产'),
  lede=('An Abuja-based Nigerian oil company focused on indigenous acquisition of producing assets, with an interest in the Ogedeh marginal field.',
        '一家总部位于阿布贾的尼日利亚石油公司，专注于本土企业收购在产资产，并拥有Ogedeh边际油田的权益。'),
  facts=[('Focus','重点领域','Indigenous acquisition of producing oil and gas assets','本土企业收购在产油气资产'),
         ('Asset','资产','Ogedeh marginal field (block from OML 90)','Ogedeh边际油田（由OML 90划出的区块）'),
         ('Chairman','董事长','Ajayi Alfred Agboola','Ajayi Alfred Agboola'),
         ('Head office','总部','16 Abubakar Koko Crescent, Asokoro, Abuja','阿布贾阿索科罗区Abubakar Koko新月街16号')],
  about=[('BOJ Energy is part of the new generation of Nigerian-owned upstream companies taking over onshore and shallow-water assets as international oil companies divest. Its strategy is to acquire assets that are already producing, or close to production, and grow output under Nigerian ownership.',
          'BOJ能源是新一代尼日利亚本土上游公司之一，随着国际石油公司剥离资产，这些公司正在接手陆上及浅水资产。其战略是收购已投产或即将投产的资产，在尼日利亚人所有权下提高产量。'),
         ('The company holds an interest in the Ogedeh marginal field, a block carved out of OML 90.',
          '公司持有Ogedeh边际油田的权益，该区块由OML 90划出。')],
  seeking=[('Acquisition finance for producing assets','在产资产的收购融资'),
           ('Development capital for the Ogedeh field','Ogedeh油田的开发资金'),
           ('Technical and operating partners','技术及运营合作伙伴'),
           ('Crude offtakers and traders','原油承购方及贸易商')],
  docs=[],
  sources=[]),

 dict(slug='ace-energy', name='ACE Energy Group', zh='ACE能源集团',
  own_photos='images',
  kicker=('FLNG · Burutu hub · Ijora power · upstream oil', '浮式液化天然气 · 布鲁图枢纽 · 伊乔拉电力 · 上游原油'),
  lede=('A Nigerian integrated energy group bringing four focus areas to Beijing: the 3 MTPA ACE FLNG offshore Escravos, the Burutu Integrated Energy Hub in Delta State, the 500 MW Ijora power barge for Lagos, and near-term oil from its Niger Delta fields.',
        '一家尼日利亚综合能源集团，携四大重点领域赴京推介：埃斯克拉沃斯近海300万吨/年ACE浮式液化天然气项目、三角洲州布鲁图综合能源枢纽、服务拉各斯的500兆瓦伊乔拉发电驳船，以及尼日尔三角洲油田的近期原油产量。'),
  facts=[('Focus areas','重点领域','3 MTPA ACE FLNG · Burutu Integrated Energy Hub · 500 MW Ijora Power Barge · upstream oil','300万吨/年ACE FLNG · 布鲁图综合能源枢纽 · 500兆瓦伊乔拉发电驳船 · 上游原油'),
         ('NNPC','NNPC','MOU, terms of reference and a joint ACE–NNPC execution team for the FLNG; feedstock terms of reference for the Burutu hub (July 2026)','FLNG项目已签署谅解备忘录及任务书，并成立ACE–NNPC联合执行团队；布鲁图枢纽原料气任务书（2026年7月）'),
         ('Financing','融资','Afreximbank mandate letter and funding support letter executed for the FLNG','FLNG项目已签署非洲进出口银行融资委托书并获得资金支持函'),
         ('Delivery partners','交付合作伙伴','Wison New Energies, Siemens Energy, Chart, Baker Hughes, NOV, SLB, Halliburton, Bureau Veritas, ILF and Worley','惠生新能源、西门子能源、Chart、贝克休斯、NOV、斯伦贝谢、哈里伯顿、必维国际检验集团、ILF及Worley'),
         ('Group CEO','集团首席执行官','Engr. Christopher Nwokolo','Christopher Nwokolo工程师'),
         ('Offices','办公地点','Lagos (head office), Port Harcourt, Ontario','拉各斯（总部）、哈科特港、安大略')],
  about=[('ACE Energy Group is a Nigerian integrated energy group with specialist companies covering upstream, midstream gas and FLNG, power, refining and trading, energy services and EPC. It is led by Engr. Christopher Nwokolo, a chartered petroleum engineer and formerly Gas Interface Operations Manager at Seplat, with earlier roles at SNEPCo and Chevron.',
          'ACE能源集团是一家尼日利亚综合能源集团，旗下专业公司覆盖上游、中游天然气及FLNG、电力、炼化及贸易、能源服务和EPC。集团由Christopher Nwokolo工程师领导，他是特许石油工程师，曾任Seplat天然气接口运营经理，此前曾任职于SNEPCo和雪佛龙。'),
         ('The four focus areas are connected. Niger Delta gas feeds the FLNG and the Burutu hub, producing LNG, condensate, LPG, refined fuels, methanol and power for export and for the domestic market. Pipeline gas powers the Ijora barge, which sells electricity directly into Lagos. The upstream fields add near-term oil production and cash flow while the larger projects move to final investment decision in 2027.',
          '四大重点领域相互关联。尼日尔三角洲天然气为FLNG和布鲁图枢纽提供原料，生产液化天然气、凝析油、液化石油气、成品油、甲醇和电力，供出口及国内市场。管道天然气为伊乔拉驳船供气，直接向拉各斯售电。在大型项目于2027年推进最终投资决定的同时，上游油田带来近期原油产量和现金流。'),
         ('Chinese companies are already part of the programme. Wison New Energies holds the FEED contract for the FLNG and is EPC partner for the Ijora barges, and, according to the company, offtake interest for its LNG has come from buyers including TCC of China. ACE is seeking further Chinese partners for equity, project finance, fabrication and long-term offtake.',
          '中国企业已参与该项目组合。惠生新能源承担FLNG项目FEED合同，并为伊乔拉驳船的EPC合作伙伴；据公司介绍，包括中国TCC在内的买家已表达液化天然气承购意向。ACE正寻求更多中国合作伙伴参与股权投资、项目融资、制造及长期承购。'),
         ('Beyond the four focus areas, the group is developing further gas processing, LNG and gas-to-power projects in Nigeria, a 500 MW plant at the Port of Lomé, Togo, and holds exploration blocks in Angola\'s Kwanza Basin and in Niger Republic.',
          '除四大重点领域外，集团还在尼日利亚开发其他天然气处理、液化天然气及燃气发电项目，在多哥洛美港开发一座500兆瓦电厂，并持有安哥拉宽扎盆地及尼日尔共和国的勘探区块。')],
  seeking=[('Development, EPC and FPSO partners taking project-level equity alongside ACE and NNPC','与ACE及NNPC共同持有项目层面股权的开发、EPC及FPSO合作伙伴'),
           ('Pre-development financing through FEED, environmental studies and financial close','覆盖FEED、环境研究至融资关闭阶段的前期开发融资'),
           ('Senior project finance, standby letters of credit and bank guarantees','优先级项目融资、备用信用证及银行保函'),
           ('Long-term offtake for LNG, methanol and refined products, including buyers in China','液化天然气、甲醇及成品油的长期承购，包括中国买家')],
  docs=[('ACE Energy Group investor pack (October 2026)','ACE能源集团投资者资料（2026年10月）'),
        ('3 MTPA ACE FLNG project brief (under NDA)','300万吨/年ACE FLNG项目简报（需签署保密协议）'),
        ('Ijora Power Barge Programme presentation (October 2026)','伊乔拉发电驳船项目介绍（2026年10月）'),
        ('Niger Delta upstream evacuation strategy (under NDA)','尼日尔三角洲上游外输方案（需签署保密协议）'),
        ('ACE Energy Group corporate profile','ACE能源集团公司简介')],
  sources=[('Gas Processing & LNG: Wison New Energies and Ace Gas & FLNG sign FEED contract','https://www.gasprocessingnews.com/news/2024/12/wison-new-energies-ace-gas-flng-sign-feed-contract-for-nigeria-flng-project/'),
           ('Global Energy Monitor: Ace Gas Nigeria FLNG Terminal','https://gem.wiki/Ace_Gas_Nigeria_FLNG_Terminal')]),
]

IMAGES = {'alfan-gas': [('/assets/photo-flare-recovery.jpg', 'Gas processing modules', '天然气处理模块'), ('/assets/photo-pipeline.jpg', 'Gas pipeline', '天然气管道')], 'reditto-centrale': [('/assets/photo-lng-terminal.jpg', 'Coastal industrial and storage terminal', '沿海工业及储运码头'), ('/assets/showcase/gas-plant.jpg', 'Process plant', '工艺装置')], 'hilltop-global': [('/assets/exhibitors/hilltop-alaoma-site.jpg', 'Alaoma field: cleared site', 'Alaoma油田：已清理场地'), ('/assets/exhibitors/hilltop-rig-inspection.jpg', 'Rig inspection for Alaoma', 'Alaoma钻机考察'), ('/assets/exhibitors/hilltop-wellhead.jpg', 'Existing Alaoma wellhead', 'Alaoma现有井口')], 'boj-energy': [('/assets/photo-pipeline.jpg', 'Onshore production facilities', '陆上生产设施'), ('/assets/exhibitors/upstream-crew.jpg', 'Wellsite operations', '井场作业')], 'ace-energy': [('/assets/exhibitors/ace-offshore-lng.jpg', 'Offshore gas production', '海上天然气生产'), ('/assets/exhibitors/ace-flng-render.jpg', 'ACE FLNG design render', 'ACE FLNG设计效果图'), ('/assets/exhibitors/ace-gas-power-plant.jpg', 'Gas-fired power', '燃气发电'), ('/assets/exhibitors/ace-refinery.jpg', 'Refining', '炼油'), ('/assets/exhibitors/ace-field-crew.jpg', 'Field operations', '现场作业')]}

import math
sys.path.insert(0, os.path.dirname(__file__))
from companies2 import COMPANIES2, IMAGES2, RICH, SEGMENTS
IMAGES.update(IMAGES2)
ALL = sorted(COMPANIES + COMPANIES2, key=lambda c: RICH[c['slug']]['order'])
HERE = os.path.dirname(__file__)
TPL = open(os.path.join(HERE, 'page.tpl')).read()
FX = open(os.path.join(HERE, 'fx.js')).read()
GEO = json.load(open(os.path.join(HERE, 'nigeria.json')))
SHOW = 'exhibitors-showcase'

CHAIN = {'sinopec': ['upstream', 'gas', 'services'], 'asiko': ['gas'], 'ace-energy': ['upstream', 'gas', 'downstream', 'power'],
         'hilltop-global': ['upstream', 'services'], 'alfan-gas': ['gas'], 'boj-energy': ['upstream'], 'reditto-centrale': ['downstream'],
         'seplat-energy': ['upstream', 'gas'], 'aradel-holdings': ['upstream', 'gas', 'downstream'], 'oando-energy': ['upstream', 'gas'],
         'pan-ocean': ['upstream', 'gas'], 'waltersmith': ['downstream', 'power'], 'platform-petroleum': ['upstream', 'gas'],
         'green-energy': ['upstream', 'gas'], 'sahara-power': ['power']}
STAGES = [('upstream', 'Upstream', '上游'), ('gas', 'Gas and midstream', '天然气与中游'), ('downstream', 'Refining and petrochemicals', '炼化与石化'),
          ('power', 'Power', '电力'), ('services', 'Oilfield services', '油田服务')]
STATUS = {'exhibitor': ('Exhibitor', '参展企业'), 'featured': ('Featured opportunity', '重点投资机会'), 'sponsor': ('Summit Sponsor', '峰会赞助商')}

def li(items):
    return ''.join(f'<li data-zh="{E(z)}">{E(e)}</li>' for e, z in items)

# ---------- stats ----------
ZHT = {'8–18° API': 'API度 8–18°', 'Producing': '在产'}
def zh_stat(d):
    n, dec, pre, suf = d.get('n'), d.get('dec', 0), d.get('pre', ''), d.get('suf', '')
    if pre == 'US$' and suf == 'bn': return n * 10, max(dec - 1, 0), '', ' 亿美元'
    if pre == 'US$' and suf.startswith('m'): return n * 100, 0, '', ' 万美元' + suf[1:]
    if pre == 'No. ': return n, dec, '第 ', ' 位'
    if suf == 'k': return n / 10, 0, '', ' 万'
    if suf == ' MMboe': return n / 100, 2, '', ' 亿桶油当量'
    if suf == 'bn litres': return n * 10, 0, '', ' 亿升'
    m = {' yrs': ' 年', '+ yrs': '+ 年', ' MTPA': ' 百万吨/年', ' MMSCFD': ' 百万立方英尺/日', ' MMscfd': ' 百万立方英尺/日', ' MW': ' 兆瓦',
         ' km²': ' 平方公里', ' km': ' 公里'}
    return n, dec, pre, m.get(suf, suf)

def stat_html(v, le, lz):
    if 't' in v:
        a = f'data-t="{E(v["t"])}" data-zt="{E(ZHT.get(v["t"], v["t"]))}"'
    else:
        zn, zd, zp, zs = zh_stat(v)
        yr = ' data-yr' if (1900 <= v['n'] <= 2100 and not v.get('pre') and not v.get('suf') and float(v['n']).is_integer()) else ''
        a = (f'data-n="{v["n"]}" data-d="{v.get("dec",0)}" data-p="{E(v.get("pre",""))}" data-s="{E(v.get("suf",""))}" '
             f'data-zn="{round(zn,4)}" data-zd="{zd}" data-zp="{E(zp)}" data-zs="{E(zs)}"{yr}')
    return f'<div class="stat"><div class="v" {a}>&nbsp;</div><div class="l" data-zh="{E(lz)}">{E(le)}</div></div>'

# ---------- map ----------
S, (TX, TY) = GEO['scale'], GEO['translate']
def proj(lat, lon):
    return S * math.radians(lon) + TX, -S * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) + TY
# southern Nigeria window
X0, Y0 = proj(7.75, 2.65); X1, Y1 = proj(3.85, 9.1)
VB = f'{X0:.1f} {Y0:.1f} {X1-X0:.1f} {Y1-Y0:.1f}'
CITIES = [('Lagos', '拉各斯', 6.45, 3.4), ('Benin City', '贝宁城', 6.34, 5.62), ('Warri', '瓦里', 5.52, 5.75),
          ('Port Harcourt', '哈科特港', 4.82, 7.03), ('Owerri', '奥韦里', 5.48, 7.03)]
def map_svg(pins, label, r=6.5, cls=None):
    """pins: list of (lat, lon, num). Overlapping pins are pushed apart, with a leader line to the true spot."""
    cls = cls or {}
    nb = ''.join(f'<path class="nb" d="{d}"/>' for d in (GEO['neighbours'].values() if isinstance(GEO['neighbours'], dict) else GEO['neighbours']))
    cities = ''
    for en, zh, la, lo in CITIES:
        x, y = proj(la, lo)
        cities += f'<circle class="cdot" cx="{x:.1f}" cy="{y:.1f}" r="1.6"/><text class="city" x="{x+4:.1f}" y="{y-4:.1f}" data-zh="{zh}">{en}</text>'
    sx, sy = proj(4.15, 4.2)
    orig = [proj(la, lo) for la, lo, num in pins]
    pos = [list(o) for o in orig]
    gap = 2 * r + 1.5
    for _ in range(200):
        moved = False
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
                d = math.hypot(dx, dy)
                if d < gap:
                    if d < 1e-6: dx, dy, d = 1.0, 0.3, 1.04
                    push = (gap - d) / 2 / d
                    pos[i][0] -= dx * push; pos[i][1] -= dy * push; pos[j][0] += dx * push; pos[j][1] += dy * push
                    moved = True
        if not moved: break
    ps = ''
    for (la, lo, num), (ox, oy), (x, y) in zip(pins, orig, pos):
        lead = f'<line x1="{ox:.1f}" y1="{oy:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="currentColor" stroke-width=".7" opacity=".5"/><circle cx="{ox:.1f}" cy="{oy:.1f}" r="1.4" fill="currentColor"/>' if math.hypot(x - ox, y - oy) > 1 else ''
        ps += f'<g class="pin {cls.get(num, "")}">{lead}<circle class="r" cx="{x:.1f}" cy="{y:.1f}" r="{r*.75:.1f}"/><circle class="p" cx="{x:.1f}" cy="{y:.1f}" r="{r}"/><text x="{x:.1f}" y="{y+.5:.1f}" style="font-size:{r*1.2:.1f}px">{num}</text></g>'
    return (f'<svg viewBox="{VB}" role="img" aria-label="{E(label)}"><rect class="sea" x="{X0-50:.0f}" y="{Y0-50:.0f}" width="{X1-X0+100:.0f}" height="{Y1-Y0+100:.0f}"/>'
            f'{nb}<path class="land" d="{GEO["nigeria"]}"/>{cities}<text class="sealbl" x="{sx:.1f}" y="{sy:.1f}" data-zh="几内亚湾">Gulf of Guinea</text>{ps}</svg>')

def chain_html(slug):
    on = CHAIN[slug]
    cells = ''.join(f'<div class="{"on" if k in on else ""}" data-zh="{z}">{e}</div>' for k, e, z in STAGES)
    return f'<div style="margin-top:30px"><span class="label mono" data-zh="价值链定位">Position in the value chain</span><div class="chain">{cells}</div></div>'


GATE_HEAD = """<script>document.documentElement.className+=' locked';</script>
<style>
  html.locked,html.locked body{overflow:hidden}
  html.locked body>*:not(#gate){filter:blur(14px);pointer-events:none;user-select:none}
  #gate{display:none}
  html.locked #gate{display:flex;position:fixed;inset:0;z-index:9999;background:#fff;color:#1b2230;align-items:center;justify-content:center;padding:24px;overflow:auto}
  #gate .gi{max-width:520px;width:100%;text-align:center;font-family:'IBM Plex Sans',Arial,sans-serif}
  #gate .gl{display:inline-block;background:#fff;box-shadow:0 2px 18px rgba(0,0,0,.08);padding:14px 18px;margin-bottom:34px}
  #gate .gl img{display:block;width:220px;height:auto}
  #gate .stamp{display:inline-block;border:6px solid #2e333d;padding:4px 26px;transform:rotate(-3deg);font:700 clamp(24px,8vw,58px)/1.1 Georgia,'Times New Roman',serif;letter-spacing:.06em;color:#2e333d;max-width:100%;box-sizing:border-box}
  @media (max-width:480px){#gate .stamp{border-width:4px;padding:4px 12px;letter-spacing:.03em}}
  #gate .req{font:600 12px 'IBM Plex Mono',monospace;letter-spacing:.22em;color:#c99a3b;margin:18px 0 12px}
  #gate p{font-size:15px;line-height:1.55;color:#555c68;margin:0 auto 30px;max-width:400px}
  #gate form{display:flex;align-items:center;border-bottom:1.5px solid #1b2230;max-width:330px;margin:0 auto}
  #gate input{flex:1;border:0;outline:0;background:transparent;padding:12px 4px;font:500 15px 'IBM Plex Mono',monospace;letter-spacing:.18em;text-align:center;color:#1b2230;min-width:0}
  #gate input::placeholder{font-size:11px;letter-spacing:.2em;color:#b6bbc4}
  #gate button{border:0;background:transparent;font:700 12px 'IBM Plex Mono',monospace;letter-spacing:.12em;cursor:pointer;color:#1b2230;padding:12px 2px}
  #gate .err{min-height:20px;font-size:13px;color:#c0392b;margin-top:12px}
  #gate .glang{font:600 11px 'IBM Plex Mono',monospace;color:#1b2230;border:1px solid #c9cdd6;padding:3px 8px;margin-left:6px;cursor:pointer;background:#fff}
  #gate .gf{font:500 10px 'IBM Plex Mono',monospace;letter-spacing:.16em;color:#b6bbc4;margin-top:46px}
  #gate.shake form{animation:gs .35s}
  @keyframes gs{25%{transform:translateX(-8px)}75%{transform:translateX(8px)}}
</style>
"""
GATE_BODY = """<div id="gate" role="dialog" aria-modal="true" aria-labelledby="gate-t">
  <div class="gi">
    <div class="gl"><img src="/assets/rmafc-lockup.png" alt="Revenue Mobilisation Allocation and Fiscal Commission (RMAFC)"></div>
    <div><span class="stamp" id="gate-t">CONFIDENTIAL</span></div>
    <div class="req" data-zh="需要授权">AUTHORISATION REQUIRED</div>
    <p data-zh="本页面包含为RMAFC油气投资峰会编制的保密项目信息。请输入访问码继续。">This page contains confidential project information prepared for the RMAFC Oil &amp; Gas Investment Summit. Enter the access code to continue.</p>
    <form id="gate-f" autocomplete="off"><input id="gate-i" type="password" inputmode="numeric" placeholder="ENTER ACCESS CODE" aria-label="Access code"><button type="submit" data-zh="验证 →">VERIFY →</button></form>
    <div class="err" id="gate-e" aria-live="polite"></div>
    <div class="gf">RMAFC OIL &amp; GAS INVESTMENT SUMMIT · BEIJING · <button type="button" id="gate-l" class="glang">中文</button></div>
  </div>
</div>
<script>(function(){
  var H='%(hash)s',K='gate-%(slug)s',g=document.getElementById('gate'),f=document.getElementById('gate-f'),i=document.getElementById('gate-i'),e=document.getElementById('gate-e');
  if(!document.documentElement.classList.contains('locked'))return;
  function ph(){var z=document.documentElement.lang==='zh-CN';i.placeholder=z?'输入访问码':'ENTER ACCESS CODE';document.getElementById('gate-l').textContent=z?'EN':'中文';}
  setTimeout(function(){ph();i.focus();},60);
  document.getElementById('gate-l').addEventListener('click',function(){var l=document.getElementById('lang');if(l)l.click();ph();});
  function hex(b){return Array.prototype.map.call(new Uint8Array(b),function(x){return('0'+x.toString(16)).slice(-2);}).join('');}
  f.addEventListener('submit',function(ev){ev.preventDefault();
    crypto.subtle.digest('SHA-256',new TextEncoder().encode(i.value.trim())).then(function(d){
      if(hex(d)===H){document.documentElement.classList.remove('locked');}
      else{var zh=document.documentElement.lang==='zh-CN';e.textContent=zh?'访问码不正确，请重试。':'Incorrect access code. Please try again.';i.value='';g.classList.remove('shake');void g.offsetWidth;g.classList.add('shake');i.focus();}
    });
  });
})();</script>
"""

COMPANY_GATE = '71d453410f013b8171bfc7a108621a978e03bf1515e1a303524c409d0360ffba'  # sha256('21897662')

def add_gate(out, slug, h):
    out = out.replace('</head>', GATE_HEAD.replace('%(slug)s', slug) + '</head>', 1)
    return out.replace('<body>', '<body>\n' + GATE_BODY.replace('%(slug)s', slug).replace('%(hash)s', h), 1)

def page(c, idx):
    slug = c['slug']; R = RICH[slug]; feat = R['status'] == 'featured'
    st_en, st_zh = STATUS[R['status']]
    url = f"{SITE}/{slug}"
    if feat:
        subj = urllib.parse.quote(f"Enquiry: {c['name']}")
        body = urllib.parse.quote(f"I am interested in {c['name']} as presented by the RMAFC Oil & Gas Investment Summit.\n\nName:\nOrganisation:\nCountry:\nInterest:\n")
    else:
        subj = urllib.parse.quote(f"Meeting request: {c['name']}")
        body = urllib.parse.quote(f"I would like to meet {c['name']} at the RMAFC Oil & Gas Investment Summit in Beijing.\n\nName:\nOrganisation:\nCountry:\nInterest:\n")
    facts = ''.join(f'<div class="fact"><dt data-zh="{E(lz)}">{E(le)}</dt><dd data-zh="{E(vz)}">{E(ve)}</dd></div>' for le, lz, ve, vz in c['facts'])
    about = ''.join(f'<p data-zh="{E(z)}">{E(e)}</p>' for e, z in c['about'])
    if feat:
        about = ('<p class="featnote" data-zh="本页根据公开资料编制，仅供演示之用；该企业尚未确认参会。">Prepared from public sources for presentation. '
                 'The company has not confirmed participation in the summit.</p>') + about
    docs = ('<div class="docs"><h3 class="mono" data-zh="向秘书处提交的资料">Documents on file with the secretariat</h3><ul>' + li(c['docs']) +
            '</ul><p class="small" data-zh="已注册代表可通过秘书处索取。">Available to registered delegates on request through the secretariat.</p></div>') if c['docs'] else ''
    src = ('<p class="small src"><span data-zh="公开来源：">Public sources:</span> ' + ' · '.join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a>' for t, u in c['sources']) + '</p>') if c['sources'] else ''
    files = ('<div class="files">' + ''.join(f'<a href="{E(u)}" target="_blank" rel="noopener" data-zh="↓ {E(z)}">↓ {E(e)}</a>' for e, z, u in R.get('files', [])) + '</div>') if R.get('files') else ''
    ims = IMAGES[slug]
    grid = 'grid three' if len(ims) == 3 else ('grid many' if len(ims) == 5 else 'grid')
    gallery = ''.join(f'<figure><img src="{E(u)}" alt="{E(a)}" loading="{"eager" if i==0 else "lazy"}"><figcaption data-zh="{E(z)}">{E(a)}</figcaption></figure>' for i, (u, a, z) in enumerate(ims))
    vids = R.get('videos', [])
    if vids and R.get('video_with_gallery'):
        # video takes one thumbnail slot in the photo grid instead of a full-width block
        v, pst, a, z = vids[0]
        gallery = ''.join(f'<figure><img src="{E(u)}" alt="{E(al)}" loading="{"eager" if i==0 else "lazy"}"><figcaption data-zh="{E(zz)}">{E(al)}</figcaption></figure>' for i, (u, al, zz) in enumerate(ims[:2]))
        gallery += f'<figure class="vid"><video autoplay muted loop playsinline preload="auto" poster="{E(pst)}" style="aspect-ratio:16/9;height:100%"><source src="{E(v)}" type="video/mp4"></video></figure>'
        grid, vids = 'grid three', []
    elif vids:
        gallery, grid = '', 'grid'
    videos = (f'<div class="vids" style="margin-top:{12 if gallery else 0}px;{"grid-template-columns:1fr" if len(vids)==1 else ""}">' + ''.join(f'<figure class="vid" style="margin:0;position:relative"><video controls muted playsinline preload="none" poster="{E(p)}"><source src="{E(v)}" type="video/mp4"></video></figure>' for v, p, a, z in vids) + '</div>') if vids else ''
    if c.get('own_photos') == 'none':
        note = ''
    elif c.get('own_photos') == 'images':
        note = '<p class="illus" data-zh="图片由企业提供。">Images supplied by the company.</p>'
    elif c.get('own_photos') or slug == 'asiko':
        note = '<p class="illus" data-zh="照片和视频由企业提供。">Photographs and video supplied by the company.</p>' if vids else '<p class="illus" data-zh="照片由企业提供。">Photographs supplied by the company.</p>'
    else:
        note = ('<p class="illus" data-zh="示意图片，并非该企业设施实景。">Illustrative images; they do not show the company\'s own facilities.</p>' if feat or slug == 'sinopec' and False else
                '<p class="illus" data-zh="示意图片。企业提供实景照片后将予以替换。">Illustrative images. They will be replaced with the company\'s own photographs once supplied.</p>')
        if slug == 'sinopec':
            note = '<p class="illus" data-zh="部分为示意图片。">Some images are illustrative.</p>'
    fx = R.get('focus', [])
    focus = ''
    if fx:
        cards = ''
        for i, f in enumerate(fx, 1):
            rows = ''.join(f'<div><dt data-zh="{E(kz)}">{E(ke)}</dt><dd data-zh="{E(vz)}">{E(ve)}</dd></div>' for ke, kz, ve, vz in f['rows'])
            cards += (f'<article class="fcard reveal"><span class="fn" data-zh="{i:02d} · {E(f["place"][1])}">{i:02d} · {E(f["place"][0])}</span>'
                      f'<h3 data-zh="{E(f["title"][1])}">{E(f["title"][0])}</h3><p class="fd" data-zh="{E(f["desc"][1])}">{E(f["desc"][0])}</p>'
                      f'<dl>{rows}</dl><div class="fs"><b data-zh="进展">Status</b><span data-zh="{E(f["status"][1])}">{E(f["status"][0])}</span></div></article>')
        fh = R.get('focus_head', ('Focus areas', '重点领域', 'What the company is bringing to Beijing', '本次赴京推介项目'))
        focus = (f'<section><div class="wrap"><span class="label mono" data-zh="{E(fh[1])}">{E(fh[0])}</span>'
                 f'<h2 data-zh="{E(fh[3])}">{E(fh[2])}</h2><div class="focus">{cards}</div></div></section>')
    stats = ('<div class="statsband"><div class="wrap">' + ''.join(stat_html(*s) for s in R['stats']) + '</div></div>') if R.get('stats') else ''
    # where & when
    locs = R.get('locs', [])
    tl = R.get('timeline', [])
    where = ''
    if locs or tl:
        left = ''
        if locs:
            left = (f'<div class="reveal"><span class="label mono" data-zh="位置">Where</span><h2 data-zh="项目与资产位置">Locations</h2>'
                    f'<div class="map">{map_svg([(la, lo, i+1) for i, (la, lo, *_r) in enumerate(locs)], c["name"] + " locations")}</div>'
                    '<ol class="locs">' + ''.join(f'<li><b>{i+1}</b><span data-zh="{E(z)}">{E(e)}</span></li>' for i, (la, lo, e, z) in enumerate(locs)) + '</ol>'
                    '<p class="small" style="margin-top:10px" data-zh="位置为大致示意。">Approximate locations.</p></div>')
        right = ''
        if tl:
            right = ('<div class="reveal"><span class="label mono" data-zh="时间线">When</span><h2 data-zh="发展历程与里程碑">Track record and milestones</h2><ol class="tl">' +
                     ''.join(f'<li><span class="y" data-zh="{E({"Next":"下一步"}.get(y, y.replace("Mar ","3月 ").replace("Jun ","6月 ").replace("Oct ","10月 ")))}">{E(y)}</span><span class="t" data-zh="{E(z)}">{E(e)}</span></li>' for y, e, z in tl) + '</ol></div>')
        where = f'<section><div class="wrap where">{left}{right}</div></section>'
    # pager
    n = len(ALL); prv = ALL[(idx - 1) % n]; nxt = ALL[(idx + 1) % n]
    pager = (f'<nav class="pager"><a data-prev href="/{prv["slug"]}"><small class="mono" data-zh="← 上一家">← Previous</small>{E(prv["name"])}</a>'
             f'<a class="all mono" href="/{SHOW}" data-zh="全部15家企业">All 15 companies</a>'
             f'<a class="nx" data-next href="/{nxt["slug"]}"><small class="mono" data-zh="下一家 →">Next →</small>{E(nxt["name"])}</a></nav>')
    crumbs = (f'<div class="crumbs mono"><a href="/{SHOW}" data-zh="← 企业展示">← Company showcase</a>'
              f'<span class="pos">{idx+1:02d} / {n}</span></div>')
    rep = {
        '{{NAME}}': E(c['name']), '{{NAME_ZH}}': E(c['zh']), '{{URL}}': url, '{{DESC}}': E(c['lede'][0]),
        '{{STATUS}}': R['status'], '{{STATUS_EN}}': st_en, '{{STATUS_ZH}}': st_zh,
        '{{KICKER}}': E(c['kicker'][0]), '{{KICKER_ZH}}': E(c['kicker'][1]), '{{LEDE}}': E(c['lede'][0]), '{{LEDE_ZH}}': E(c['lede'][1]),
        '{{FACTS}}': facts, '{{ABOUT}}': about, '{{SEEKING}}': li(c['seeking']), '{{DOCS}}': docs, '{{SOURCES}}': src, '{{FILES}}': files,
        '{{CHAIN}}': chain_html(slug), '{{MAILTO}}': f'mailto:{MAIL}?subject={subj}&amp;body={body}',
        '{{GALLERY}}': gallery, '{{VIDEOS}}': videos, '{{GALLERYNOTE}}': note, '{{GRIDCLASS}}': grid, '{{OGIMG}}': SITE + ims[0][0],
        '{{HEROBG}}': ims[0][0], '{{STATS}}': stats, '{{FOCUS}}': focus, '{{WHERE}}': where, '{{PAGER}}': pager, '{{CRUMBS}}': crumbs,
        '{{SEEKHEAD}}': 'Potential partnership areas' if feat else 'Partners sought', '{{SEEKHEAD_ZH}}': '潜在合作领域' if feat else '寻求的合作伙伴',
        '{{MEETKIND}}': 'interest' if feat else 'meeting',
        '{{CTA_EN}}': 'Express interest' if feat else 'Request a meeting', '{{CTA_ZH}}': '表达合作意向' if feat else '预约会谈',
        '{{CTAH}}': 'Express interest' if feat else 'Meet them in Beijing', '{{CTAH_ZH}}': '表达合作意向' if feat else '在北京会面',
        '{{CTAP}}': ('Expressions of interest are received by the summit secretariat. Summit: March 23–24, 2027, China World Hotel, Beijing.' if feat else
                     'March 23–24, 2027, China World Hotel, Beijing. Meeting requests are passed on by the summit secretariat.'),
        '{{CTAP_ZH}}': ('合作意向由峰会秘书处接收。峰会时间地点：2027年3月23日至24日，北京中国大饭店。' if feat else '2027年3月23日至24日，北京中国大饭店。会谈请求由峰会秘书处转达。'),
        '{{NOTELEAD}}': ('Information on this page was compiled from public sources for presentation purposes.' if feat else
                         'Information on this page was provided by the company and, where noted, drawn from public records.'),
        '{{NOTELEAD_ZH}}': ('本页信息根据公开资料编制，用于演示，' if feat else '本页信息由企业提供，部分来自公开记录，'),
        '{{SCRIPT}}': FX, '{{SLUG}}': slug,
        '{{JSONLD}}': json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": c['name'], "description": c['lede'][0], "url": url}, ensure_ascii=False),
    }
    out = TPL
    for k, v in rep.items():
        out = out.replace(k, v)
    assert '{{' not in out, (slug, out[out.index('{{'):out.index('{{')+30])
    return out

for i, c in enumerate(ALL):
    out = page(c, i)
    # Every company page sits behind the access-code overlay (code held as a SHA-256 hash).
    out = add_gate(out, c['slug'], RICH.get(c['slug'], {}).get('gate') or COMPANY_GATE)
    open(os.path.join(OUT, c['slug'] + '.html'), 'w').write(out)
    print(f"{i+1:2d} {c['slug']:20s} {len(out):7d}")

exec(open(os.path.join(HERE, 'showcase.py')).read())
exec(open(os.path.join(HERE, 'sample.py')).read())
exec(open(os.path.join(HERE, 'exhibition.py')).read())
exec(open(os.path.join(HERE, 'bauchi.py')).read())
exec(open(os.path.join(HERE, 'transit.py')).read())
exec(open(os.path.join(HERE, 'ace_viz.py')).read())
exec(open(os.path.join(HERE, 'cn_exhibitors.py')).read())
exec(open(os.path.join(HERE, 'asiko_sponsor.py')).read())
exec(open(os.path.join(HERE, 'states.py')).read())
exec(open(os.path.join(HERE, 'sinopec_extra.py')).read())
exec(open(os.path.join(HERE, 'nipc.py')).read())
exec(open(os.path.join(HERE, 'govpages.py')).read())
exec(open(os.path.join(HERE, 'bauchi_viz.py')).read())
exec(open(os.path.join(HERE, 'official_links.py')).read())
