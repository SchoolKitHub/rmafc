# Bauchi State Government page (/bauchi-state), built with the company page template.
# Run from the end of gen.py (exec'd in its globals). Not part of the 15-company showcase.
import re as _re

B = dict(slug='bauchi-state', name='Bauchi State Government', zh='尼日利亚鲍奇州政府',
  kicker=('Kolmani · AJK pipeline · industrial hub · frontier basins', '科尔马尼 · AJK管道 · 工业园区 · 前沿盆地'),
  lede=('The gateway to Northern Nigeria\'s first commercial oil and gas province. Bauchi State brings four strategic pillars to Beijing, built around the Kolmani field: a potential Alkaleri–Jigawa–Kano pipeline, the Kolmani industrial processing cluster, frontier exploration acreage and an oil and gas academy.',
        '尼日利亚北部首个商业性油气产区的门户。鲍奇州围绕科尔马尼油田，携四大战略支柱赴京推介：潜在的阿尔卡莱里—吉加瓦—卡诺管道、科尔马尼工业加工集群、前沿勘探区块以及油气学院。'),
  facts=[('Government', '政府', 'Bauchi State Government, North-East Nigeria', '尼日利亚东北部鲍奇州政府'),
         ('Governor', '州长', 'Sen. Bala Abdulkadir Muhammad', 'Bala Abdulkadir Muhammad参议员'),
         ('Anchor resource', '核心资源', 'Kolmani Integrated Development Project, OPLs 809 and 810, straddling Bauchi and Gombe States', '科尔马尼综合开发项目，OPL 809及810区块，横跨鲍奇州与贡贝州'),
         ('Estimated reserves', '估算储量', 'Over 1 billion barrels of crude oil and 500 billion scf of gas', '原油逾10亿桶，天然气5,000亿标准立方英尺'),
         ('Upstream operators', '上游作业者', 'NNPC Ltd and New Nigeria Development Company (NNDC), with consortium partners', '尼日利亚国家石油公司（NNPC）与新尼日利亚发展公司（NNDC）及其财团合作伙伴'),
         ('State potential', '州发展潜力', 'Alkaleri–Jigawa–Kano (AJK) pipeline, linking Kolmani to the AKK gas pipeline, if Kolmani reaches production', '阿尔卡莱里—吉加瓦—卡诺（AJK）管道，连接科尔马尼与AKK天然气管道，以科尔马尼投产为前提'),
         ('State incentives', '州级激励', 'Land in a designated Industrial/Free Trade Zone, tax reliefs, state-backed security', '指定工业/自由贸易区土地、税收减免、州政府支持的安保体系'),
         ('Investment desk', '投资服务窗口', 'Ministry of Natural Resources Development (MNRD) with the Bauchi State Internal Revenue Service', '自然资源开发部（MNRD）与鲍奇州税务局'),
         ('Skills', '人才', 'Oil and Gas Academy, Alkaleri, Bauchi State (OGAABS)', '鲍奇州阿尔卡莱里油气学院（OGAABS）')],
  about=[('NNPC confirmed commercial hydrocarbons at Kolmani, on OPLs 809 and 810 in the Gongola Basin between Bauchi and Gombe States, in 2019, and the Kolmani Integrated Development Project was flagged off at Alkaleri in November 2022. The field has estimated reserves of over 1 billion barrels of crude oil and 500 billion standard cubic feet of gas, and opens an inland energy corridor serving more than 100 million consumers across Northern Nigeria and neighbouring Niger, Chad and Northern Cameroon.',
          '2019年，尼日利亚国家石油公司在鲍奇州与贡贝州之间贡戈拉盆地的OPL 809和810区块确认科尔马尼发现商业性油气；科尔马尼综合开发项目于2022年11月在阿尔卡莱里启动。该油田估算原油储量逾10亿桶、天然气5,000亿标准立方英尺，开辟了一条内陆能源走廊，服务尼日利亚北部及邻国尼日尔、乍得和喀麦隆北部逾1亿消费者。'),
         ('Oil and gas is largely a federal matter. Upstream operatorship of OPLs 809 and 810 is held by NNPC Ltd and the New Nigeria Development Company with their consortium partners, and licences are awarded federally. Bauchi State does not offer upstream assets. What it brings to Beijing are its state-level platforms: the Kolmani Industrial Hub with land and incentives, a state special purpose vehicle for licensing rounds, and its oil and gas academy. The AJK pipeline is shown as a potential: it is beyond the State’s authority and financial capacity, and depends on the Kolmani project itself going ahead.',
          '油气事务主要属联邦管辖。OPL 809和810区块的上游作业权由尼日利亚国家石油公司和新尼日利亚发展公司及其财团合作伙伴持有，许可证由联邦政府授予。鲍奇州不出让上游资产。其赴京推介的是州级平台：配套土地与激励政策的科尔马尼工业园区、参与许可证招标的州特殊目的公司，以及州油气学院。AJK管道仅作为发展潜力列出：该项目超出州政府的权限和财力，且取决于科尔马尼项目本身能否实现。'),
         ('These are stated as potentials, not projects under procurement. The State has designated the industrial hub and put land, tax and security arrangements in place. Engagement is through the One-Stop Investment Desk, by memorandum of understanding or technical partnership.',
          '以上内容为发展潜力，并非正在招标的项目。州政府已划定工业园区，并落实土地、税收和安保安排。合作通过一站式投资服务窗口，以谅解备忘录或技术合作的方式开展。')],
  seeking=[('Federal and private pipeline developers interested in the AJK corridor once Kolmani is producing', '有意在科尔马尼投产后开发AJK走廊的联邦及私营管道开发商'),
           ('Investors and EPC partners for modular refining, gas processing and LPG, fertiliser and gas-fired power at the Kolmani Industrial Hub', '科尔马尼工业园区模块化炼油、天然气处理及液化石油气、化肥和燃气发电项目的投资方及EPC合作伙伴'),
           ('Geophysical companies to co-fund aeromagnetic, gravity and 2D/3D seismic surveys of open Bauchi acreage', '共同出资开展鲍奇州空白区块航磁、重力及二维/三维地震勘探的物探公司'),
           ('Technical partners for the state SPV in NUPRC licensing rounds', '参与NUPRC许可证招标的州特殊目的公司技术合作伙伴'),
           ('Laboratory, simulation and training partners for the Oil and Gas Academy, Alkaleri', '阿尔卡莱里油气学院的实验室、仿真及培训合作伙伴')],
  docs=[],
  sources=[('Enerdata: NNPC starts operations at the Kolmani oil and gas field', 'https://www.enerdata.net/publications/daily-energy-news/nnpc-starts-operations-kolmani-oil-and-gas-field-northern-nigeria.html'),
           ('247 Ureports: Bauchi and Gombe communities call for oil exploration in the North', 'https://247ureports.com/2022/01/bauchi-gombe-communities-wants-fg-to-begin-oil-exploration-in-north/')])

R = dict(status='state', order=99,
  stats=[(dict(t='1bn+ bbl'), 'Estimated crude oil, Kolmani', '科尔马尼估算原油储量'),
         (dict(t='500 bscf'), 'Estimated gas, Kolmani', '科尔马尼估算天然气储量（标准立方英尺）'),
         (dict(n=300, suf=' MW'), 'Gas-fired power potential at the hub', '园区燃气发电潜力'),
         (dict(t='100m+'), 'Consumers in the northern corridor', '北部走廊消费者')],
  timeline=[('2019', 'NNPC confirms commercial oil and gas at Kolmani, OPLs 809 and 810, the first in Northern Nigeria', '尼日利亚国家石油公司确认科尔马尼OPL 809和810区块发现商业性油气，为尼日利亚北部首次'),
            ('2022', 'Host communities in Bauchi and Gombe call for exploration to begin and for modular refineries', '鲍奇州和贡贝州东道社区呼吁启动勘探并建设模块化炼油厂'),
            ('2022', 'Presidential flag-off of the Kolmani Integrated Development Project at Alkaleri, Bauchi State (November)', '科尔马尼综合开发项目在鲍奇州阿尔卡莱里由总统主持启动（11月）'),
            ('2025', 'NNPC announces a return to Kolmani; rigs are demobilised in July', '尼日利亚国家石油公司宣布重返科尔马尼；钻机于7月撤离'),
            ('2026', 'RMAFC oversight visit to Kolmani recommends remobilisation (August); drilling expected to resume in December', 'RMAFC实地监督科尔马尼，建议重新调集设备（8月）；预计12月恢复钻探'),
            ('2026', 'Bauchi State sets out its four strategic pillars for the Beijing summit (December)', '鲍奇州为北京峰会提出四大战略支柱（12月）'),
            ('Next', 'Partners for the Kolmani Industrial Hub; federal licensing rounds for open Bauchi acreage', '寻求科尔马尼工业园区合作伙伴；鲍奇州空白区块参加联邦许可证招标')],
  locs=[(10.04, 10.73, 'Kolmani field, OPLs 809 and 810 (Bauchi–Gombe)', '科尔马尼油田，OPL 809及810区块（鲍奇—贡贝）'),
        (10.27, 10.33, 'Alkaleri: Kolmani Industrial Hub and Oil and Gas Academy', '阿尔卡莱里：科尔马尼工业园区及油气学院'),
        (10.31, 9.84, 'Bauchi: state capital and One-Stop Investment Desk', '鲍奇：州首府及一站式投资服务窗口'),
        (12.00, 8.52, 'Kano: potential AJK pipeline terminus, on the AKK gas pipeline', '卡诺：潜在AJK管道终点，位于AKK天然气管道')],
  files=[('Bauchi State oil and gas potentials (PDF, 8 pages)', '鲍奇州油气潜力（PDF，8页）', '/participants/bauchi/bauchi-state-oil-and-gas-potentials.pdf')],
  focus_head=('Strategic pillars', '战略支柱', 'Four pillars Bauchi State brings to Beijing', '鲍奇州赴京推介的四大支柱'),
  focus=[
    dict(place=('Alkaleri – Jigawa – Kano', '阿尔卡莱里—吉加瓦—卡诺'), title=('Pillar A · AJK pipeline (potential)', '支柱A · AJK管道（潜力）'),
         desc=('A state potential, not a state project: bulk evacuation of crude oil, gas and white products from Kolmani to Northern industrial and commercial centres. It is beyond the State\'s authority and financial capacity, and depends on the Kolmani project going ahead.', '州发展潜力，而非州政府项目：将科尔马尼的原油、天然气及成品油大批量输送至北部工业和商业中心。该项目超出州政府的权限和财力，且取决于科尔马尼项目能否实现。'),
         rows=[('Depends on', '前提条件', 'Commercial production at Kolmani, OPLs 809 and 810', '科尔马尼OPL 809及810区块实现商业化生产'),
               ('Would be led by', '主导方', 'Federal agencies (NMDPRA, NUPRC, NCDMB) and private developers, with Bauchi State\'s support', '联邦机构（NMDPRA、NUPRC、NCDMB）及私营开发商，鲍奇州政府予以支持'),
               ('Route', '线路', 'Kolmani field through Jigawa State to Kano, joining the Ajaokuta–Kaduna–Kano (AKK) gas pipeline', '科尔马尼油田经吉加瓦州至卡诺，接入阿贾奥库塔—卡杜纳—卡诺（AKK）天然气管道'),
               ('Products', '输送产品', 'Crude oil, natural gas and white products', '原油、天然气及成品油')],
         status=('Potential only; no developer or funding in place', '仅为发展潜力；尚无开发商或资金')),
    dict(place=('Kolmani Industrial Hub, Alkaleri', '阿尔卡莱里科尔马尼工业园区'), title=('Pillar B · Processing cluster', '支柱B · 加工集群'),
         desc=('Local value from Kolmani crude and gas: four anchor industries in one hub, with captive power and surplus to the North-East grid.', '就地转化科尔马尼原油和天然气：一个园区内四大支柱产业，自备电力并向东北部电网输送富余电量。'),
         rows=[('Refining', '炼油', 'Modular trains of 10,000–30,000 bpd, up to a 120,000 bpd regional masterplan', '单列1万至3万桶/日的模块化装置，区域规划最高12万桶/日'),
               ('Gas', '天然气', 'NGL extraction, LPG bottling, CNG and lean gas', '天然气凝液提取、液化石油气灌装、压缩天然气及贫气'),
               ('Fertiliser', '化肥', 'Urea, ammonia and NPK from lean gas', '以贫气生产尿素、合成氨及NPK复合肥'),
               ('Power', '电力', 'Up to 300 MW in 50–100 MW phases', '分50至100兆瓦分期建设，最高300兆瓦')],
         status=('Hub designated; land and incentives in place; not under procurement', '园区已划定；土地及激励政策已落实；尚未招标')),
    dict(place=('Gongola Arm and Chad Basin', '贡戈拉凹陷及乍得盆地'), title=('Pillar C · Frontier exploration', '支柱C · 前沿勘探'),
         desc=('Open acreage beyond OPLs 809 and 810, in formations similar to the producing Doba (Chad) and Agadem (Niger) basins.', 'OPL 809和810以外的空白区块，地层与乍得多巴盆地和尼日尔阿加德姆盆地等产油盆地相似。'),
         rows=[('Geology', '地质', 'Gongola Arm of the Upper Benue Trough; parts of the Chad Basin', '上贝努埃海槽贡戈拉凹陷；乍得盆地部分区域'),
               ('Surveys', '勘探', 'Co-funded aeromagnetic, gravity and 2D/3D seismic to de-risk acreage', '共同出资开展航磁、重力及二维/三维地震勘探，降低区块风险'),
               ('Licensing', '许可', 'Partner with the State SPV in NUPRC licensing rounds', '与州特殊目的公司合作参加NUPRC许可证招标')],
         status=('Acreage unallocated; federal licensing rounds apply', '区块尚未分配；适用联邦许可证招标')),
    dict(place=('OGAABS, Alkaleri', '阿尔卡莱里油气学院'), title=('Pillar D · Skills and laboratories', '支柱D · 人才与实验室'),
         desc=('A local workforce for Kolmani and the hub, anchored on the State\'s Oil and Gas Academy.', '以州油气学院为依托，为科尔马尼及园区培养本地人才。'),
         rows=[('Areas', '领域', 'Laboratories, equipment supply, professional training, artisan skills, research', '实验室、设备供应、专业培训、技工技能、科研'),
               ('Engagement', '合作方式', 'By MoU or technical partnership', '以谅解备忘录或技术合作方式')],
         status=('Academy in place', '学院已建成'))])

IMG_B = [('/assets/exhibitors/bauchi-kolmani-rig.jpg', 'Bauchi and Gombe State officials with drilling crews at the Kolmani rig (photo: Dateline Nigeria)', '鲍奇州和贡贝州官员与钻井人员在科尔马尼钻机现场（图片：Dateline Nigeria）'),
         ('/assets/exhibitors/bauchi-kolmani-kr2.jpg', 'Kolmani River-2 (KR-2) wellhead (photo: Arise News)', '科尔马尼Kolmani River-2（KR-2）井口（图片：Arise News）'),
         ('/assets/exhibitors/bauchi-kolmani-ceremony.jpg', 'Officials at a Kolmani project ceremony (photo: LEADERSHIP)', '官员出席科尔马尼项目仪式（图片：LEADERSHIP）'),
         ('/assets/exhibitors/bauchi-rift-map.jpg', 'Benue Trough rift basins, Niger Delta to Chad (published map)', '贝努埃海槽裂谷盆地，从尼日尔三角洲至乍得（已发表地图）'),
         ('/assets/exhibitors/bauchi-ogaabs.jpg', 'Oil and Gas Academy, Alkaleri (OGAABS)', '阿尔卡莱里油气学院（OGAABS）')]

RICH['bauchi-state'] = R
IMAGES['bauchi-state'] = IMG_B
CHAIN['bauchi-state'] = ['upstream', 'gas', 'downstream', 'power', 'services']
STATUS['state'] = ('State Principal Sponsor', '州政府首席赞助商')
ZHT.update({'1bn+ bbl': '10亿+ 桶', '500 bscf': '5,000亿', '100m+': '1亿+'})

# Northern Nigeria map window, with the AJK route drawn
_saved = (X0, Y0, X1, Y1, VB, CITIES)
X0, Y0 = proj(13.4, 6.9); X1, Y1 = proj(8.6, 13.8)
VB = f'{X0:.1f} {Y0:.1f} {X1-X0:.1f} {Y1-Y0:.1f}'
CITIES = [('Kaduna', '卡杜纳', 10.52, 7.44), ('Dutse', '杜采', 11.76, 9.34), ('Jos', '乔斯', 9.9, 8.89), ('Gombe', '贡贝', 10.29, 11.17),
          ('Maiduguri', '迈杜古里', 11.85, 13.16), ('Abuja', '阿布贾', 9.06, 7.49)]
_orig_map = map_svg
def _route(pts):
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in (proj(la, lo) for la, lo in pts))
def map_svg(pins, label, r=6.5, cls=None):
    s = _orig_map(pins, label, r * 0.8, cls)
    akk = f'<path d="{_route([(10.52, 7.44), (12.0, 8.52)])}" fill="none" stroke="#6b7385" stroke-width="1.6"/>'
    ajk = f'<path d="{_route([(10.04, 10.73), (10.27, 10.33), (11.76, 9.34), (12.0, 8.52)])}" fill="none" stroke="#c0392b" stroke-width="1.8" stroke-dasharray="5 3"/>'
    lx, ly = proj(11.05, 10.0)
    kx, ky = proj(11.0, 7.0)
    lbl = (f'<text class="city" x="{lx:.1f}" y="{ly:.1f}" style="fill:#c0392b" data-zh="AJK管道（潜力）">AJK pipeline (potential)</text>'
           f'<text class="city" x="{kx:.1f}" y="{ky:.1f}" data-zh="AKK管道" text-anchor="start">AKK pipeline</text>')
    i = s.index('<g class="pin')
    return s[:i] + akk + ajk + lbl + s[i:]

out = page(B, 0)
map_svg = _orig_map
X0, Y0, X1, Y1, VB, CITIES = _saved

out = _re.sub(r'<nav class="pager">.*?</nav>', '<nav class="pager"><a href="/partners"><small class="mono" data-zh="← 合作机构">← Institutions</small><span data-zh="合作机构与峰会顾问">Partners and institutions</span></a>'
              '<a class="all mono" href="/exhibitors-showcase" data-zh="企业展示">Company showcase</a>'
              '<a class="nx" href="/opportunities"><small class="mono" data-zh="投资机会 →">Opportunities →</small><span data-zh="全部投资机会">All investment opportunities</span></a></nav>', out, flags=_re.S)
out = _re.sub(r'<div class="crumbs mono">.*?</div>', '<div class="crumbs mono"><a href="/partners" data-zh="← 合作机构">← Institutions</a><span class="pos" data-zh="州政府">State government</span></div>', out, count=1, flags=_re.S)
out = out.replace('<span class="tag mono state"', '<div style="display:inline-block;background:#fff;padding:8px 10px;border-radius:6px;margin:4px 0 16px"><img src="/assets/partners/bauchi-state-logo.png" alt="Bauchi State Government seal" style="height:84px;width:auto;display:block"></div><br><span class="tag mono state"', 1)
out = out.replace('<h2 data-zh="企业与项目">The company and its project</h2>', '<h2 data-zh="州政府与发展潜力">The State and its potentials</h2>')
out = out.replace('provided by the company and, where noted, drawn from public records.', 'provided by the Bauchi State Government and, where noted, drawn from public records.')
out = out.replace('本页信息由企业提供，部分来自公开记录，', '本页信息由鲍奇州政府提供，部分来自公开记录，')
out = out.replace('not an endorsement of the company or its project by RMAFC', 'not an endorsement of the State or its projects by RMAFC')
out = _re.sub(r'(<p class="illus"[^>]*data-zh=")[^"]*(">)[^<]*(</p>)', r'\1照片来自公开新闻报道，出处见各图说明；学院徽标由学院提供。\2Photographs are from public news coverage and credited in each caption; the academy emblem is its own.\3', out, count=1)
out = out.replace('"@type": "Organization"', '"@type": "GovernmentOrganization"')
out = add_gate(out, B['slug'], COMPANY_GATE)
open(os.path.join(OUT, B['slug'] + '.html'), 'w').write(out)
print('   bauchi-state', len(out))
