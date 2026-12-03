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
  kicker=('Gas · LNG, upstream, power and refining', '天然气 · 液化天然气、上游、电力与炼化'),
  lede=('A Nigerian integrated energy group developing the 3 MTPA ACE FLNG offshore Escravos and eight more gas projects, near-term oil fields in the Niger Delta, gas-to-power barges and refineries.',
        '一家尼日利亚综合能源集团，正在开发埃斯克拉沃斯近海300万吨/年ACE浮式液化天然气（FLNG）项目及另外八个天然气项目，以及尼日尔三角洲近期可投产油田、燃气发电驳船和炼油厂。'),
  facts=[('Flagship project','旗舰项目','3 MTPA ACE FLNG with a 235 MW power barge, offshore Escravos','埃斯克拉沃斯近海300万吨/年ACE FLNG，配套235兆瓦发电驳船'),
         ('FLNG feed gas','FLNG原料气','550 MMSCFD, from ACE-operated and third-party fields including OML 109, 49, 95, 62 and OPL 281','5.5亿立方英尺/日，来自ACE运营及第三方油田，包括OML 109、49、95、62及OPL 281'),
         ('FLNG output','FLNG产出','3 MTPA LNG · 150,000 t/yr LPG · 75,000 t/yr propane · 25,000 bopd condensate','液化天然气300万吨/年 · 液化石油气15万吨/年 · 丙烷7.5万吨/年 · 凝析油2.5万桶/日'),
         ('FLNG status','FLNG进展','Licence to Establish (Feb 2023); FEED under way; MOU and terms of reference with NNPC; Afreximbank mandate letter executed; first gas targeted Q2 2030','已获建设许可（2023年2月）；FEED进行中；已与NNPC签署谅解备忘录及任务书；已签署非洲进出口银行融资委托书；目标2030年第二季度首气'),
         ('Gas portfolio','天然气项目组合','9 projects, 4 LNG hubs, over 11 MTPA of LNG capacity in development','9个项目、4个液化天然气枢纽，在开发液化天然气产能逾1,100万吨/年'),
         ('Earliest cash flow','最早现金流','OML 20 gas processing for NLNG, first gas targeted Q2 2028','OML 20天然气处理项目（供应尼日利亚液化天然气公司），目标2028年第二季度首气'),
         ('Upstream','上游','Osuopele SW (OML 46) and OPL 289 in Nigeria; blocks in Angola and Niger Republic; production target 40,000+ bopd','尼日利亚Osuopele SW（OML 46）及OPL 289；安哥拉及尼日尔共和国区块；产量目标4万桶/日以上'),
         ('Group CEO','集团首席执行官','Engr. Christopher Nwokolo','Christopher Nwokolo工程师'),
         ('Offices','办公地点','Lagos (head office), Port Harcourt, Ontario','拉各斯（总部）、哈科特港、安大略')],
  about=[('ACE Energy Group is a Nigerian integrated energy group with six specialist companies covering upstream, midstream gas and FLNG, power, refining and trading, energy services and EPC. It is led by Engr. Christopher Nwokolo, formerly Gas Interface Operations Manager at Seplat, with earlier roles at SNEPCo and Chevron.',
          'ACE能源集团是一家尼日利亚综合能源集团，旗下六家专业公司覆盖上游、中游天然气及FLNG、电力、炼化及贸易、能源服务和EPC。集团由Christopher Nwokolo工程师领导，他曾任Seplat天然气接口运营经理，此前曾任职于SNEPCo和雪佛龙。'),
         ('The 3 MTPA ACE FLNG offshore Escravos is the group\'s flagship. A co-located 235 MW power barge will take 50 MMSCFD of processed gas for nearby communities and industry. The project received its Licence to Establish in February 2023 and is in FEED with Chinese contractor Wison New Energies, with Chart, Baker Hughes and Siemens Energy among the delivery partners. Financing is being arranged under an executed Afreximbank mandate, and, according to the company, offtake interest has come from buyers including TCC of China.',
          '埃斯克拉沃斯近海300万吨/年ACE FLNG是集团的旗舰项目。同址的235兆瓦发电驳船将使用5,000万立方英尺/日的处理气，为周边社区和工业供电。该项目于2023年2月获得建设许可，目前正与中国承包商惠生新能源开展FEED，Chart、贝克休斯和西门子能源等为交付合作伙伴。融资依据已签署的非洲进出口银行委托书安排；据公司介绍，包括中国TCC在内的买家已表达承购意向。'),
         ('Behind it sits a gas portfolio of nine projects across the Niger Delta: a second 3 MTPA FLNG on OPL 289, a 200 MMSCFD gas processing plant on OML 20 supplying NLNG, a 2 MTPA LNG and energy hub at Burutu with NNPC feedstock terms signed in July 2026, a 1.2 MTPA LNG plant in the Lekki Free Trade Zone, the refurbishment of an existing cryogenic barge, four flare-to-LNG sites, inland LPG depots with power plants, and a 1 MTPA gas-to-methanol plant.',
          '在此之外，集团在尼日尔三角洲拥有九个天然气项目：OPL 289第二座300万吨/年FLNG；OML 20一座日处理2亿立方英尺、向尼日利亚液化天然气公司供气的天然气处理厂；布鲁图200万吨/年液化天然气及能源枢纽（已于2026年7月与NNPC签署原料气条款）；莱基自由贸易区120万吨/年液化天然气厂；一艘现有深冷驳船的翻新；四个燃除气制液化天然气站点；配套发电厂的内陆液化石油气库；以及一座100万吨/年天然气制甲醇厂。'),
         ('Upstream, ACE is developing two Niger Delta assets with Baker Hughes and Halliburton: Osuopele SW in OML 46, a fully appraised field with ten hydrocarbon-bearing reservoirs, and OPL 289, which it is invited to develop with the concession holder. The group also holds blocks KON 3, KON 10 and KON 14 in Angola\'s Kwanza Basin and three blocks in Niger Republic.',
          '上游方面，ACE正与贝克休斯和哈里伯顿合作开发尼日尔三角洲两项资产：OML 46内已完成评价、拥有十个含油气储层的Osuopele SW油田，以及应区块持有人邀请开发的OPL 289。集团还持有安哥拉宽扎盆地KON 3、KON 10和KON 14区块及尼日尔共和国三个区块。'),
         ('In power and refining, the group is developing a 500 MW floating power barge for Lagos State at Ijora, with final investment decision targeted for Q4 2027, a 500 MW plant at the Port of Lomé, Togo, and refineries with Wison Engineering, including a 100,000 bpsd refinery at the Burutu hub.',
          '在电力和炼化方面，集团正在拉各斯州伊乔拉开发一座500兆瓦浮式发电驳船（目标2027年第四季度最终投资决定），在多哥洛美港开发一座500兆瓦电厂，并与惠生工程合作开发炼油厂，其中包括布鲁图枢纽一座日加工10万桶的炼油厂。')],
  seeking=[('Equity at project and SPV level, and senior and mezzanine project finance','项目及特殊目的公司层面的股权投资，以及优先级和夹层项目融资'),
           ('Long-term LNG, LPG and methanol offtake, including buyers in China','长期液化天然气、液化石油气及甲醇承购，包括中国买家'),
           ('LC and bank guarantee lines for long-lead equipment','长周期设备的信用证及银行保函额度'),
           ('EPC, fabrication and technology partners for FLNG, gas processing and power barges','FLNG、天然气处理及发电驳船的EPC、制造与技术合作伙伴'),
           ('Partners for the Osuopele and OPL 289 oil developments','Osuopele及OPL 289原油开发合作伙伴')],
  docs=[('ACE Energy Group corporate profile','ACE能源集团公司简介'),('ACE Gas & FLNG midstream investor profile (Nov 2026)','ACE天然气及FLNG公司中游投资者简介（2026年11月）'),('ACE upstream portfolio investor deck (under NDA)','ACE上游资产组合投资者简报（需签署保密协议）'),('NNPC–ACE FLNG terms of reference','NNPC–ACE FLNG项目任务书'),('ACE Global Refining and Trading company profile','ACE全球炼化与贸易公司简介')],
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

CHAIN = {'sinopec': ['upstream', 'services'], 'asiko': ['gas'], 'ace-energy': ['upstream', 'gas', 'downstream', 'power'],
         'hilltop-global': ['upstream', 'services'], 'alfan-gas': ['gas'], 'boj-energy': ['upstream'], 'reditto-centrale': ['downstream'],
         'seplat-energy': ['upstream', 'gas'], 'aradel-holdings': ['upstream', 'gas', 'downstream'], 'oando-energy': ['upstream', 'gas'],
         'pan-ocean': ['upstream', 'gas'], 'waltersmith': ['downstream', 'power'], 'platform-petroleum': ['upstream', 'gas'],
         'green-energy': ['upstream', 'gas'], 'sahara-power': ['power']}
STAGES = [('upstream', 'Upstream', '上游'), ('gas', 'Gas and midstream', '天然气与中游'), ('downstream', 'Refining and petrochemicals', '炼化与石化'),
          ('power', 'Power', '电力'), ('services', 'Oilfield services', '油田服务')]
STATUS = {'exhibitor': ('Exhibitor', '参展企业'), 'featured': ('Featured opportunity', '重点投资机会')}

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
        '{{HEROBG}}': ims[0][0], '{{STATS}}': stats, '{{WHERE}}': where, '{{PAGER}}': pager, '{{CRUMBS}}': crumbs,
        '{{SEEKHEAD}}': 'Potential partnership areas' if feat else 'Partners sought', '{{SEEKHEAD_ZH}}': '潜在合作领域' if feat else '寻求的合作伙伴',
        '{{CTA_EN}}': 'Express interest' if feat else 'Request a meeting', '{{CTA_ZH}}': '表达合作意向' if feat else '预约会谈',
        '{{CTAH}}': 'Express interest' if feat else 'Meet them in Beijing', '{{CTAH_ZH}}': '表达合作意向' if feat else '在北京会面',
        '{{CTAP}}': ('Expressions of interest are received by the summit secretariat. Summit: February–March 2027, China World Hotel, Beijing.' if feat else
                     'February–March 2027, China World Hotel, Beijing. Meeting requests are passed on by the summit secretariat.'),
        '{{CTAP_ZH}}': ('合作意向由峰会秘书处接收。峰会时间地点：2027年2月至3月，北京中国大饭店。' if feat else '2027年2月至3月，北京中国大饭店。会谈请求由峰会秘书处转达。'),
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
    open(os.path.join(OUT, c['slug'] + '.html'), 'w').write(out)
    print(f"{i+1:2d} {c['slug']:20s} {len(out):7d}")

exec(open(os.path.join(HERE, 'showcase.py')).read())
exec(open(os.path.join(HERE, 'sample.py')).read())
exec(open(os.path.join(HERE, 'exhibition.py')).read())
