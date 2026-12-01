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
STATUS['sample'] = ('Sample exhibitor page', '示例参展企业页面')

def guide(en, zh, light=False):
    return f'<div class="guide{" light" if light else ""}"><b data-zh="您需提供">You provide</b><span data-zh="{E(zh)}">{E(en)}</span></div>'

out = page(SAMPLE, 0)
# exhibitor wording, not "featured"
out = out.replace('{{', '{{')
banner = ('<div class="samplebar"><div class="wrap"><span class="mono" data-zh="示例页面">Sample page</span>'
          '<p data-zh="卡瓦纳石油天然气有限公司为虚构企业，所有数据均为示例。本页展示您的企业页面效果，以及我们需要您提供的资料。">'
          'Kavana Oil &amp; Gas is a fictional company and every figure here is an example. This page shows what your company page will look like, and what we need from you to build it.</p>'
          '<button type="button" id="gtoggle" data-zh="隐藏说明">Hide the guide</button></div></div>')
out = out.replace('<header class="top">', banner + '\n<header class="top">', 1)
# no showcase crumbs/pager on the sample
out = re.sub(r'<div class="crumbs mono">.*?</div>', '', out, count=1, flags=re.S)
out = re.sub(r'<nav class="pager">.*?</nav>', '', out, count=1, flags=re.S)
# annotations
out = out.replace('<h1>', guide('Company name in English (we add the Chinese name), a one-line description and your sector.',
                                '英文企业名称（中文名称由我们翻译）、一句话简介及所属行业。', True) + '<h1>', 1)
out = out.replace('<div class="statsband"><div class="wrap">', '<div class="statsband"><div class="wrap" style="display:block;padding-top:14px">' +
                  guide('Three or four headline figures: production, capacity, reserves, the amount you are raising.',
                        '三至四个关键数据：产量、产能、储量、融资规模。', True) + '</div><div class="wrap">', 1)
out = out.replace('<div class="gallery">\n  <div class="wrap">', '<div class="gallery">\n  <div class="wrap">' +
                  guide('Three to six recent photographs of your sites, plant or people, at least 1600 pixels wide. A short video is welcome.',
                        '三至六张近期现场、设施或团队照片，宽度不少于1600像素。欢迎提供短视频。', True), 1)
out = out.replace('<h2 data-zh="企业与项目">The company and its project</h2>', '<h2 data-zh="企业与项目">The company and its project</h2>' +
                  guide('Two or three paragraphs on the company and the project, 150 to 300 words. We edit and translate them.',
                        '两至三段企业及项目介绍，150至300词。我们负责编辑和翻译。'), 1)
out = out.replace('<dl class="facts">', guide('Key facts: asset, licence and interest, reserves, production, status, the people in charge, offices.',
                                              '关键信息：资产、许可证及权益、储量、产量、现状、负责人、办公地点。') + '<dl class="facts">', 1)
out = out.replace('<span class="label mono" data-zh="位置">Where</span>', guide('Where your assets are: field, plant, office. A town or coordinates is enough.',
                                                                              '资产位置：油田、工厂、办公室。提供城镇名称或坐标即可。') + '<span class="label mono" data-zh="位置">Where</span>', 1)
out = out.replace('<span class="label mono" data-zh="时间线">When</span>', guide('Four to six milestones: past achievements and the dates you are aiming for.',
                                                                               '四至六个里程碑：已取得的成果及目标时间。') + '<span class="label mono" data-zh="时间线">When</span>', 1)
out = out.replace('<span class="label mono" data-zh="合作需求">Looking for</span>', guide('The partners you want to meet in Beijing: investors, contractors, suppliers, buyers.',
                                                                                         '您希望在北京会见的合作伙伴：投资者、承包商、供应商、买家。') + '<span class="label mono" data-zh="合作需求">Looking for</span>', 1)
out = out.replace('<div class="docs">', guide('Documents delegates can request: company profile, licences, development plan, accounts, investor deck. These stay with the secretariat and are not published.',
                                              '代表可索取的文件：公司简介、许可证、开发方案、财务报表、投资者演示。文件由秘书处保管，不公开发布。') + '<div class="docs">', 1)
# what-we-need section before the CTA
need = [('Logo', '标志', 'Vector or high-resolution PNG.', '矢量图或高分辨率PNG。'),
        ('Company overview', '企业介绍', '150 to 300 words on the company and the project.', '150至300词的企业及项目介绍。'),
        ('Key facts', '关键信息', 'Asset, licence, reserves, production, status, management, offices.', '资产、许可证、储量、产量、现状、管理层、办公地点。'),
        ('Headline figures', '关键数据', 'Three or four numbers that show scale.', '三至四个体现规模的数据。'),
        ('Photographs and video', '照片与视频', 'Three to six photographs; an optional video of up to two minutes.', '三至六张照片；可选两分钟以内的视频。'),
        ('Locations and milestones', '位置与里程碑', 'Where your assets are, and four to six dates.', '资产位置及四至六个时间节点。'),
        ('Partners sought', '寻求的合作伙伴', 'Who you want to meet, and for what.', '您希望会见的对象及合作内容。'),
        ('Contact person', '联系人', 'Name, title, email and phone for meeting requests.', '负责会谈请求的联系人姓名、职务、邮箱和电话。')]
cells = ''.join(f'<li><b>{i+1:02d}</b><div><h3 data-zh="{E(hz)}">{E(he)}</h3><p data-zh="{E(dz)}">{E(de)}</p></div></li>' for i, (he, hz, de, dz) in enumerate(need))
steps = [('Send your material', '提交资料', 'Reply to the secretariat with the items below. Send what you have; we will tell you what is missing.', '将下列资料发送至秘书处。可先提交已有资料，我们会告知缺漏。'),
         ('We build the page', '我们制作页面', 'We write and design the page in English and Chinese and send it to you for approval.', '我们以中英文撰写并设计页面，发送给您审核。'),
         ('Investors reach you', '投资者与您联系', 'Once approved it goes live. Meeting requests from delegates come to you through the secretariat.', '审核通过后上线。参会代表的会谈请求将经秘书处转交给您。')]
stepc = ''.join(f'<div class="step reveal"><span>{i+1}</span><h3 data-zh="{E(hz)}">{E(he)}</h3><p data-zh="{E(dz)}">{E(de)}</p></div>' for i, (he, hz, de, dz) in enumerate(steps))
needsec = (f'<section class="needsec" id="what-we-need"><div class="wrap"><span class="label mono" data-zh="所需资料">What we need</span>'
           f'<h2 data-zh="制作您的页面需要什么">What we need to build your page</h2><div class="steps">{stepc}</div>'
           f'<ol class="need">{cells}</ol></div></section>')
out = out.replace('<section style="border-bottom:0">', needsec + '\n<section style="border-bottom:0">', 1)
# CTA aimed at prospective exhibitors
subj = urllib.parse.quote('Exhibitor pack request')
body = urllib.parse.quote('Please send me the exhibitor pack for the RMAFC Oil & Gas Investment Summit.\n\nName:\nCompany:\nPhone:\n')
mail = f'mailto:{MAIL}?subject={subj}&amp;body={body}'
out = re.sub(r'mailto:[^"]+', mail, out)
out = out.replace('data-zh="预约会谈">Request a meeting</a>', 'data-zh="索取参展资料包">Request the exhibitor pack</a>')
out = out.replace('<h2 data-zh="在北京会面">Meet them in Beijing</h2>', '<h2 data-zh="在北京展示您的企业">Put your company in front of Beijing</h2>')
out = out.replace('2027年2月24–25日，北京中国大饭店。会谈请求由峰会秘书处转达。', '2027年2月24–25日，北京中国大饭店。索取参展资料包，了解参展方案及条款。')
out = out.replace('24–25 February 2027, China World Hotel, Beijing. Meeting requests are passed on by the summit secretariat.',
                  '24–25 February 2027, China World Hotel, Beijing. Ask for the exhibitor pack to see the packages and terms.')
out = out.replace('<p class="illus" data-zh="示意图片。企业提供实景照片后将予以替换。">Illustrative images. They will be replaced with the company\'s own photographs once supplied.</p>',
                  '<p class="illus" data-zh="示例图片。您的页面将使用贵公司自己的照片。">Example images. Your page uses your own photographs.</p>')
out = out.replace('Information on this page was provided by the company and, where noted, drawn from public records.',
                  'This is a sample. Kavana Oil &amp; Gas is fictional and the figures are examples.')
out = out.replace('本页信息由企业提供，部分来自公开记录，', '本页为示例，卡瓦纳石油天然气有限公司为虚构企业，数据均为示例，')
out = out.replace('<title>Kavana Oil &amp; Gas Limited · Sample exhibitor page', '<title>Sample exhibitor page · Kavana Oil &amp; Gas (fictional)')
css = r"""
  .samplebar{background:#f0cd86;color:#1a1306}
  .samplebar .wrap{display:flex;gap:16px;align-items:center;padding-top:10px;padding-bottom:10px;flex-wrap:wrap}
  .samplebar .mono{background:#1a1306;color:#f0cd86;padding:4px 8px}
  .samplebar p{margin:0;font-size:14.5px;line-height:1.4;flex:1;min-width:240px}
  .samplebar button{border:1px solid #1a1306;background:transparent;font:600 12px 'IBM Plex Mono',monospace;letter-spacing:.08em;text-transform:uppercase;padding:7px 12px;cursor:pointer;color:#1a1306}
  .guide{display:flex;gap:10px;align-items:flex-start;border:1.5px dashed #c99a3b;background:rgba(240,205,134,.16);padding:9px 12px;margin:0 0 14px;font-size:14px;line-height:1.4;color:var(--ink);max-width:720px}
  .guide.light{color:#f2f4f1;background:rgba(240,205,134,.1)}
  .guide b{flex:none;background:#c99a3b;color:#1a1306;font:700 10px 'IBM Plex Mono',monospace;letter-spacing:.1em;text-transform:uppercase;padding:3px 6px;margin-top:1px}
  body.noguide .guide{display:none}
  .tag.sample{border-color:#c99a3b;color:#f0cd86}
  .needsec{background:var(--surface)}
  .steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:8px 0 30px}
  .step{border-top:3px solid var(--accent);padding:16px 0 0}
  .step span{font:600 34px Oswald,sans-serif;color:var(--accent)}
  .step h3{font-size:19px;margin:6px 0 8px}
  .step p{margin:0;color:var(--muted);font-size:15.5px}
  ol.need{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}
  ol.need li{display:flex;gap:14px;background:var(--bg);border:1px solid var(--line);padding:16px}
  ol.need li b{font:600 13px 'IBM Plex Mono',monospace;color:var(--accent);padding-top:3px}
  ol.need h3{font-size:16px;margin:0 0 4px}
  ol.need p{margin:0;font-size:14.5px;color:var(--muted);line-height:1.4}
  @media (max-width:860px){.steps{grid-template-columns:1fr}}
"""
out = out.replace('</style>', css + '</style>', 1)
js = """
var gt=document.getElementById('gtoggle');
if(gt)gt.addEventListener('click',function(){var off=document.body.classList.toggle('noguide');
  gt.setAttribute('data-zh',off?'显示说明':'隐藏说明');gt.__en=off?'Show the guide':'Hide the guide';
  gt.innerHTML=document.documentElement.lang==='zh-CN'?gt.getAttribute('data-zh'):gt.__en;});
"""
out = out.replace('  render();\n})();', js + '  render();\n})();', 1)
assert '{{' not in out
open(os.path.join(OUT, 'kavana-oil.html'), 'w').write(out)
print('sample', len(out))
