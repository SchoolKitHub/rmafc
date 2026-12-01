# Sample exhibitor page for a FICTIONAL company (Kavana Oil), used in outreach
# emails to show prospects what a page looks like and what material we need.
# Executed from gen.py (shares its globals). Not part of the 15-company showcase.

SAMPLE = dict(slug='kavana-oil', name='Kavana Oil & Gas Limited', zh='卡瓦纳石油天然气有限公司',
  kicker=('Upstream and gas · Marginal field', '上游与天然气 · 边际油田'),
  lede=('An indigenous Nigerian producer developing the onshore Kavana field in Delta State, raising US$45 million to drill four wells and build a 25 MMscfd gas plant.',
        '一家尼日利亚本土生产商，正在开发三角洲州陆上Kavana油田，融资4,500万美元，用于钻探四口开发井并建设日处理2,500万立方英尺的天然气厂。'),
  facts=[('Asset', '资产', 'Kavana marginal field, onshore Delta State', '三角洲州陆上Kavana边际油田'),
         ('Interest', '权益', '100%, operator', '100%，作业者'),
         ('Reserves (2P)', '储量（2P）', '18 million barrels of oil and 120 Bcf of gas', '原油1,800万桶，天然气1,200亿立方英尺'),
         ('Production today', '当前产量', '3,500 barrels a day from two wells', '两口井日产3,500桶'),
         ('Target', '目标', '12,000 barrels a day and 25 MMscfd of gas by 2029', '2029年日产1.2万桶原油及2,500万立方英尺天然气'),
         ('Raise', '融资', 'US$45m: US$30m for drilling, US$15m for the gas plant', '4,500万美元：钻井3,000万美元，天然气厂1,500万美元'),
         ('Status', '现状', 'Phase 2 field development plan approved; rig tender open', '第二阶段油田开发方案已获批；钻机招标进行中'),
         ('Managing director', '董事总经理', 'Adaeze Okonkwo', 'Adaeze Okonkwo'),
         ('Offices', '办公地点', 'Warri (operations), Lagos (head office)', '瓦里（作业）、拉各斯（总部）')],
  about=[('Kavana Oil & Gas holds 100% of the Kavana marginal field, onshore Delta State, and has produced from it since 2023. Two re-entered wells now deliver 3,500 barrels a day through an existing trunk line to an export terminal.',
          '卡瓦纳石油天然气公司持有三角洲州陆上Kavana边际油田100%权益，自2023年起投产。两口重入井目前日产3,500桶，经现有干线管道输送至外输码头。'),
         ('The approved Phase 2 plan adds four development wells and a 25 MMscfd gas processing plant, so associated gas that is flared today is sold as LPG, condensate and pipeline gas instead. Output is planned to reach 12,000 barrels a day by 2029.',
          '已获批的第二阶段方案将新增四口开发井和一座日处理2,500万立方英尺的天然气处理厂，使目前燃除的伴生气转化为液化石油气、凝析油和管输天然气对外销售。计划于2029年将原油产量提高至日产1.2万桶。'),
         ('The company is raising US$45 million and is looking for Chinese partners for drilling, gas-plant engineering and equipment, and for offtake of its LPG and condensate.',
          '公司正在融资4,500万美元，并寻求中国合作伙伴参与钻井、天然气厂工程与设备供应，以及液化石油气和凝析油的承购。')],
  seeking=[('Equity or development finance for the US$30m drilling programme', '3,000万美元钻井计划的股权投资或开发融资'),
           ('EPC contractor for the 25 MMscfd gas processing plant', '日处理2,500万立方英尺天然气处理厂的EPC承包商'),
           ('Drilling rig and well-services contractors', '钻机及井下作业承包商'),
           ('Offtakers for LPG and condensate', '液化石油气及凝析油承购方')],
  docs=[('Company profile', '公司简介'), ('Phase 2 field development plan (summary)', '第二阶段油田开发方案（摘要）'),
        ('Licence and regulatory approvals', '许可证及监管批文'), ('Audited accounts, last three years', '近三年经审计财务报表'),
        ('Investor presentation', '投资者演示文件')],
  sources=[])

RICH['kavana-oil'] = dict(status='sample', seg='upstream', order=0,
  stats=[(dict(n=3500), 'Barrels a day today', '当前日产量（桶）'), (dict(n=12000), 'Barrels a day target, 2029', '2029年目标日产量（桶）'),
         (dict(n=25, suf=' MMscfd'), 'Gas plant capacity', '天然气厂处理能力'), (dict(n=45, pre='US$', suf='m'), 'Capital being raised', '融资规模')],
  timeline=[('2021', 'Marginal field licence awarded', '获得边际油田许可证'), ('2022', 'Kavana-2 well re-entered and tested', 'Kavana-2井重入及测试'),
            ('2023', 'First oil through the existing trunk line', '经现有干线管道实现首油'), ('2025', 'Phase 2 development plan approved', '第二阶段开发方案获批'),
            ('2027', 'Four development wells drilled', '钻探四口开发井'), ('2029', 'Gas plant on stream; 12,000 barrels a day', '天然气厂投产；日产1.2万桶')],
  locs=[(5.72, 6.05, 'Kavana field, Delta State', '三角洲州Kavana油田'), (5.52, 5.58, 'Export route via existing trunk line', '经现有干线管道外输'),
        (6.45, 3.42, 'Head office, Lagos', '拉各斯总部')],
  card=('Sample page', '示例页面'))
IMAGES['kavana-oil'] = [('/assets/showcase/field-crew.jpg', 'Field operations', '现场作业'), ('/assets/showcase/gas-plant.jpg', 'Gas processing', '天然气处理'),
                        ('/assets/showcase/pipeline-run.jpg', 'Export pipeline', '外输管线')]
CHAIN['kavana-oil'] = ['upstream', 'gas']

RICH['kavana-oil'].update(status='exhibitor', video_with_gallery=True,
    videos=[('/assets/hero.mp4', '/assets/showcase/kavana-video-poster.jpg', 'Operations overview', '作业概览')],
    files=[('Company profile (PDF)', '公司简介（PDF）', '/assets/showcase/kavana-oil-company-profile.pdf')])
SAMPLE['own_photos'] = 'none'
SAMPLE['sources'] = []

out = page(SAMPLE, 0)
out = re.sub(r'<div class="crumbs mono">.*?</div>', '', out, count=1, flags=re.S)
out = re.sub(r'<nav class="pager">.*?</nav>', '', out, count=1, flags=re.S)
banner = ('<div class="samplebar"><div class="wrap"><span class="mono" data-zh="示例页面">Sample page</span>'
          '<p data-zh="卡瓦纳石油天然气有限公司为虚构企业，所有数据均为示例。本页展示您的企业页面效果。">'
          'Kavana Oil &amp; Gas is a fictional company and every figure here is an example. This page shows what your company page will look like.</p></div></div>')
out = out.replace('<header class="top">', banner + '\n<header class="top">', 1)
out = out.replace('</style>', """
  .samplebar{background:#f0cd86;color:#1a1306}
  .samplebar .wrap{display:flex;gap:16px;align-items:center;padding-top:10px;padding-bottom:10px;flex-wrap:wrap}
  .samplebar .mono{background:#1a1306;color:#f0cd86;padding:4px 8px}
  .samplebar p{margin:0;font-size:14.5px;line-height:1.4;flex:1;min-width:240px}
</style>""", 1)
assert '{{' not in out
open(os.path.join(OUT, 'kavana-oil.html'), 'w').write(out)
print('kavana-oil', len(out))
