# Rebuilds the ACE Energy Group showcase page around its four focus areas.
# Run from the repo root: python3 /home/claude/work/ace_update.py
import re, sys

def sub(s, old, new, label):
    if s.count(old) != 1:
        sys.exit(f'{label}: found {s.count(old)}')
    return s.replace(old, new)

# ---------- 1. template: focus section + styles ----------
p = 'tools/exhibitors/page.tpl'
t = open(p).read()
css = """  .focus{display:grid;grid-template-columns:1fr 1fr;gap:20px}
  .fcard{background:var(--surface);border:1px solid var(--line);border-top:3px solid var(--accent);padding:26px 26px 22px;display:flex;flex-direction:column}
  .fcard .fn{font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
  .fcard h3{font-size:24px;line-height:1.2;margin:8px 0 10px}
  .fcard p.fd{color:var(--muted);font-size:16px;line-height:1.5;margin:0 0 16px}
  .fcard dl{margin:0 0 16px;border-top:1px solid var(--ink)}
  .fcard dl div{display:grid;grid-template-columns:120px 1fr;gap:14px;padding:9px 0;border-bottom:1px solid var(--line)}
  .fcard dt{font:500 10.5px 'IBM Plex Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);padding-top:3px}
  .fcard dd{margin:0;font-size:15px;line-height:1.45}
  .fcard .fs{margin-top:auto;background:var(--accent-soft);padding:12px 14px;font-size:14.5px;line-height:1.45}
  .fcard .fs b{font:600 10.5px 'IBM Plex Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);display:block;margin-bottom:3px}
  @media (max-width:860px){.focus{grid-template-columns:1fr}.fcard dl div{grid-template-columns:1fr;gap:2px}}
"""
t = sub(t, '</style>', css + '</style>', 'css')
t = sub(t, '{{GALLERYNOTE}}\n  </div>\n</div>\n', '{{GALLERYNOTE}}\n  </div>\n</div>\n{{FOCUS}}\n', 'focus slot')
open(p, 'w').write(t)

# ---------- 2. generator: render focus ----------
p = 'tools/exhibitors/gen.py'
g = open(p).read()
render = '''    fx = R.get('focus', [])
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
'''
g = sub(g, "    stats = ('<div class=\"statsband\">", render + "    stats = ('<div class=\"statsband\">", 'render')
g = sub(g, "'{{STATS}}': stats,", "'{{STATS}}': stats, '{{FOCUS}}': focus,", 'placeholder')
open(p, 'w').write(g)

# ---------- 3. ACE content ----------
c = open('tools/exhibitors/gen.py').read()
a = c.index(" dict(slug='ace-energy'")
b = c.index("]),\n", c.index("sources=[", a)) + len("]),\n")
ACE = r""" dict(slug='ace-energy', name='ACE Energy Group', zh='ACE能源集团',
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
  seeking=[('Development partners taking project-level equity alongside ACE and NNPC','与ACE及NNPC共同持有项目层面股权的开发合作伙伴'),
           ('Pre-development financing through FEED, environmental studies and financial close','覆盖FEED、环境研究至融资关闭阶段的前期开发融资'),
           ('Senior project finance, standby letters of credit and bank guarantees','优先级项目融资、备用信用证及银行保函'),
           ('Long-term offtake for LNG, methanol and refined products, including buyers in China','液化天然气、甲醇及成品油的长期承购，包括中国买家'),
           ('EPC, fabrication and FPSO partners for the gas, power and upstream developments','天然气、电力及上游开发的EPC、制造及FPSO合作伙伴')],
  docs=[('ACE Energy Group investor pack (October 2026)','ACE能源集团投资者资料（2026年10月）'),
        ('3 MTPA ACE FLNG project brief (under NDA)','300万吨/年ACE FLNG项目简报（需签署保密协议）'),
        ('Ijora Power Barge Programme presentation (October 2026)','伊乔拉发电驳船项目介绍（2026年10月）'),
        ('Niger Delta upstream evacuation strategy (under NDA)','尼日尔三角洲上游外输方案（需签署保密协议）'),
        ('ACE Energy Group corporate profile','ACE能源集团公司简介')],
  sources=[('Gas Processing & LNG: Wison New Energies and Ace Gas & FLNG sign FEED contract','https://www.gasprocessingnews.com/news/2024/12/wison-new-energies-ace-gas-flng-sign-feed-contract-for-nigeria-flng-project/'),
           ('Global Energy Monitor: Ace Gas Nigeria FLNG Terminal','https://gem.wiki/Ace_Gas_Nigeria_FLNG_Terminal')]),
"""
c = c[:a] + ACE + c[b:]
open('tools/exhibitors/gen.py','w').write(c)
p = 'tools/exhibitors/companies2.py'
c = open(p).read()

r0 = c.index(" 'ace-energy': dict(status='exhibitor'")
r1 = c.index("\n 'hilltop-global':", r0)
RICH = r""" 'ace-energy': dict(status='exhibitor', seg='gas', order=3,
   stats=[(dict(n=3, suf=' MTPA'), 'ACE FLNG, offshore Escravos', 'ACE FLNG，埃斯克拉沃斯近海'), (dict(n=100000), 'bpd refinery at the Burutu hub', '布鲁图枢纽炼油厂（桶/日）'), (dict(n=500, suf=' MW'), 'Ijora power barge, Lagos', '拉各斯伊乔拉发电驳船'), (dict(n=25000), 'bopd upstream plateau, Phase 1', '上游一期稳产（桶/日）')],
   focus=[
    dict(place=('Offshore Escravos, Delta State', '三角洲州埃斯克拉沃斯近海'),
         title=('3 MTPA ACE FLNG', '300万吨/年ACE浮式液化天然气'),
         desc=('A floating LNG facility moored less than 10 km offshore, with a 235 MW combined-cycle power barge, turning western Niger Delta gas into LNG, condensate, LPG and power.',
               '一座系泊于离岸不到10公里处的浮式液化天然气设施，配套235兆瓦联合循环发电驳船，将尼日尔三角洲西部天然气转化为液化天然气、凝析油、液化石油气和电力。'),
         rows=[('Output', '产出', '3 MTPA LNG · 25,000 bopd condensate · 700 t/day LPG · 350 t/day propane', '液化天然气300万吨/年 · 凝析油2.5万桶/日 · 液化石油气700吨/日 · 丙烷350吨/日'),
               ('Feed gas', '原料气', '550 MMscf/d through four gathering manifolds from NNPC, Chevron-operated and third-party fields', '经四个集输汇管输送5.5亿立方英尺/日，来自NNPC、雪佛龙作业及第三方油气田'),
               ('Power', '电力', 'About 100 MW exported to the national grid', '约100兆瓦送入国家电网'),
               ('Partners', '合作伙伴', 'Wison New Energies (FEED), Chart, Baker Hughes, Siemens Energy; Worley as owner\'s engineer', '惠生新能源（FEED）、Chart、贝克休斯、西门子能源；Worley担任业主工程师')],
         status=('MOU and terms of reference with NNPC; FEED under way; Afreximbank mandate executed. Final investment decision targeted 2027, first gas Q2 2030.',
                 '已与NNPC签署谅解备忘录及任务书；FEED进行中；已签署非洲进出口银行融资委托书。目标2027年最终投资决定，2030年第二季度首气。')),
    dict(place=('Burutu, Delta State', '三角洲州布鲁图'),
         title=('Burutu Integrated Energy Hub', '布鲁图综合能源枢纽'),
         desc=('Refining, LNG, methanol and power on one free-zone site of about 1,000 hectares beside Burutu Port, sharing one marine interface and one set of utilities.',
               '炼油、液化天然气、甲醇和电力集中于布鲁图港旁约1,000公顷的自由区场地，共用一个海运接口和一套公用工程。'),
         rows=[('Refinery', '炼油厂', '100,000 bpd full-conversion refinery producing Euro-V fuels', '日加工10万桶全转化炼油厂，生产欧五标准燃料'),
               ('LNG', '液化天然气', '2 MTPA in two trains', '200万吨/年，两条生产线'),
               ('Methanol', '甲醇', '2 MTPA gas-to-methanol, with Air Liquide', '200万吨/年天然气制甲醇，合作方液化空气集团'),
               ('Power', '电力', '450–500 MW', '450–500兆瓦'),
               ('Feedstock', '原料', 'NNPC gas and equity crude; terms of reference executed 22 July 2026', 'NNPC天然气及权益原油；任务书已于2026年7月22日签署')],
         status=('Pre-development. The products hub, marine base, free zone and port follow in phases.',
                 '前期开发阶段。成品油中心、海事基地、自由区及港口将分期建设。')),
    dict(place=('Ijora, Lagos State', '拉各斯州伊乔拉'),
         title=('500 MW Ijora Power Barge', '500兆瓦伊乔拉发电驳船'),
         desc=('Two 250 MW combined-cycle barges moored at Ijora Wharf, next to the Ijora 132 kV transmission station inside the Lagos load centre. Lagos State, which now runs its own electricity market, is the intended offtaker.',
               '两艘250兆瓦联合循环发电驳船系泊于伊乔拉码头，紧邻拉各斯负荷中心内的伊乔拉132千伏变电站。已自主管理电力市场的拉各斯州为拟定购电方。'),
         rows=[('Each barge', '每艘驳船', 'Three Siemens Energy SGT-800 gas turbines and one steam turbine, about 54% efficient', '三台西门子能源SGT-800燃气轮机及一台汽轮机，效率约54%'),
               ('Gas', '燃气', 'Pipeline gas from the Lagos network', '来自拉各斯管网的管道天然气'),
               ('Grid', '并网', 'Two N-1 secure 132 kV circuits per barge to Ijora transmission station', '每艘驳船经两回N-1安全132千伏线路接入伊乔拉变电站'),
               ('Delivery', '交付', 'Wison New Energies and Siemens Energy (EPC); ILF (project management)', '惠生新能源及西门子能源（EPC）；ILF（项目管理）')],
         status=('Power purchase, gas and grid term sheets targeted Q2 2027; final investment decision Q4 2027; 250 MW by Q4 2029 and 500 MW by Q4 2032.',
                 '目标2027年第二季度完成购电、供气及并网条款书；2027年第四季度最终投资决定；2029年第四季度投运250兆瓦，2032年第四季度达到500兆瓦。')),
    dict(place=('Bayelsa and Delta States', '巴耶尔萨州及三角洲州'),
         title=('Upstream oil: near-term production', '上游原油：近期产量'),
         desc=('Swamp and shallow-water fields developed for early cash flow, with barge evacuation first and an own FPSO export terminal.',
               '沼泽及浅水油田以尽早产生现金流为目标开发，先期采用驳船外输，并配备自有FPSO外输终端。'),
         rows=[('Phase 1', '一期', 'Three fields including Osuopele SW, ramping to 25,000 bopd within 24 months of sanction', '包括Osuopele SW在内的三个油田，批准后24个月内上产至2.5万桶/日'),
               ('First oil', '首油', 'By barge, 9–12 months after sanction', '经驳船外输，批准后9–12个月'),
               ('Export', '外输', 'Own FPSO terminal and a planned pipeline to Brass, with barging kept as backup', '自有FPSO终端及规划中通往布拉斯的管线，驳船作为备用'),
               ('Phase 2', '二期', 'About 40,000 bopd more from Bita, Bilabri (OML 122) and OPL 289, with partner Zenith Guild', '来自Bita、Bilabri（OML 122）及OPL 289约4万桶/日新增产量，合作方Zenith Guild'),
               ('Partners', '合作伙伴', 'Baker Hughes, Halliburton and SLB', '贝克休斯、哈里伯顿及斯伦贝谢')],
         status=('Phase 1 evacuation and development plan prepared; Phase 2 assets production-tested or appraised.',
                 '一期外输及开发方案已编制；二期资产已完成产能测试或评价。')),
   ],
   timeline=[('2023','Licence to Establish for ACE FLNG (February)','ACE FLNG获得建设许可（2月）'),('2024','FEED contract signed with Wison New Energies (December)','与惠生新能源签署FEED合同（12月）'),('2026','NNPC feedstock terms of reference signed for the Burutu hub (July)','与NNPC签署布鲁图枢纽原料气任务书（7月）'),('2027','FLNG FEED close (Q2); final investment decisions for the FLNG and Ijora Phase 1','FLNG完成FEED（第二季度）；FLNG及伊乔拉一期最终投资决定'),('2029','Ijora Phase 1: 250 MW in operation (Q4)','伊乔拉一期：250兆瓦投运（第四季度）'),('2030','ACE FLNG first gas targeted (Q2)','ACE FLNG目标首气（第二季度）'),('2032','Ijora Phase 2: 500 MW in operation (Q4)','伊乔拉二期：500兆瓦投运（第四季度）')],
   locs=[(5.55,5.05,'3 MTPA ACE FLNG, offshore Escravos','300万吨/年ACE FLNG，埃斯克拉沃斯近海'),(5.35,5.51,'Burutu Integrated Energy Hub','布鲁图综合能源枢纽'),(6.46,3.37,'500 MW Ijora Power Barge, Lagos','拉各斯500兆瓦伊乔拉发电驳船'),(4.95,6.0,'Upstream fields, Bayelsa and Delta States','巴耶尔萨州及三角洲州上游油田')],
   card=('FLNG, Burutu hub, Ijora power and upstream oil','浮式液化天然气、布鲁图枢纽、伊乔拉电力及上游原油')),"""
c = c[:r0] + RICH + c[r1:]
open(p, 'w').write(c)
print('ok')
