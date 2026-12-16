# Home: drop the "Summit sponsors" band; replace the six placeholder partner tiles
# with the two confirmed sponsors (ACE Energy Group, Bauchi State Government).
# Partners page: add Bauchi beside ACE in "Summit sponsors".
import re
def esc(t): return t.replace('"', '\\"').replace('</', '<\\u002F').replace('\n', '\\n')
s = open('index.html').read()
# 1. remove the band added by sponsor-ace-2026-12.py
a = s.find(esc('      <section aria-label="Summit sponsors"'))
if a >= 0:
    b = s.find(esc('</section>\n\n'), a) + len(esc('</section>\n\n'))
    s = s[:a] + s[b:]
# 2. replace placeholder grid
OLD_START = esc('          <div data-r="g6" style="display: grid; grid-template-columns: repeat(6, 1fr); gap: 16px;">\n            <sc-for list="{{ partnerSlots }}"')
i = s.find(OLD_START); assert i >= 0, 'grid not found'
end_marker = esc('          </div>\n          <div style="margin-top: 28px;')
j = s.find(end_marker, i); assert j > i
def card(href, img, alt, tier, name, hpx):
    return f'''            <a href="{href}" style="display: flex; align-items: center; gap: 22px; padding: 22px 26px; background: #ffffff; border: 1px solid var(--line); text-decoration: none; color: #0b1526;">
              <img src="{img}" alt="{alt}" style="height: {hpx}px; width: auto; max-width: 190px; display: block; flex: none;">
              <span style="display: flex; flex-direction: column; gap: 8px;">
                <span style="font-family: 'IBM Plex Mono', monospace; font-size: 10px; letter-spacing: .18em; color: #8a6a1c;">{tier}</span>
                <span style="font-family: Oswald, sans-serif; font-weight: 500; font-size: 20px; text-transform: uppercase; letter-spacing: .02em; color: #0b1526;">{name}</span>
              </span>
            </a>
'''
NEW = ('          <div data-r="g2" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 16px; max-width: 900px;">\n'
       + card('/ace-energy', '/assets/partners/ace-energy-logo.png', 'ACE Energy Group', 'PLATINUM SPONSOR', 'ACE Energy Group', 48)
       + card('/bauchi-state', '/assets/partners/bauchi-state-logo.png', 'Bauchi State Government', 'SPONSOR', 'Bauchi State Government', 72))
s = s[:i] + esc(NEW) + s[j:]
# prerender (no-JS) text
s = s.replace('<div>SPONSORS, STRATEGIC, MEDIA &amp; GOVERNMENT PARTNERS</div> <div>Company logos',
              '<div>SPONSORS, STRATEGIC, MEDIA &amp; GOVERNMENT PARTNERS</div> <div><a href="/ace-energy">ACE Energy Group · Platinum sponsor</a> <a href="/bauchi-state">Bauchi State Government · Sponsor</a></div> <div>Company logos', 1)
ZH = "'SPONSOR': '赞助商', 'ACE Energy Group': 'ACE能源集团', 'Bauchi State Government': '鲍奇州政府', "
if "'SPONSOR': '赞助商'" not in s:
    s = s.replace('var X = { ', 'var X = { ' + ZH, 1)
open('index.html', 'w').write(s)

p = open('partners.html').read()
if 'bauchi-state-logo' not in p:
    p = p.replace('<div class="delivery" style="max-width:620px">', '<div class="delivery" style="max-width:1000px">', 1)
    k = p.find('<a class="dp" href="/ace-energy"'); e = p.find('</a>', k) + 4
    BAU = '''
      <a class="dp" href="/bauchi-state" style="text-decoration:none;color:inherit">
        <div class="logo"><img src="/assets/partners/bauchi-state-logo.png" alt="Bauchi State Government"></div>
        <span class="role" data-zh="赞助商">Sponsor</span>
        <h3 data-zh="鲍奇州政府">Bauchi State Government</h3>
        <p data-zh="尼日利亚北部首个商业性油气产区科尔马尼的所在州，推动阿尔卡莱里—吉加瓦—卡诺管道、科尔马尼工业园区、前沿勘探及油气学院。">Home of Kolmani, Northern Nigeria's first commercial oil and gas field, promoting the Alkaleri–Jigawa–Kano pipeline, the Kolmani Industrial Hub, frontier exploration and an oil and gas academy.</p>
      </a>'''
    p = p[:e] + BAU + p[e:]
    open('partners.html', 'w').write(p)
print('ok')
