# Home: show the confirmed summit sponsors (ACE Energy Group, Bauchi State Government, Sinopec)
# above the government partners. Partners page: add Sinopec to "Summit sponsors".
def esc(t): return t.replace('"', '\\"').replace('</', '<\\u002F').replace('\n', '\\n')
s = open('index.html').read()
anchor = esc('''SPONSORS, STRATEGIC, MEDIA &amp; GOVERNMENT PARTNERS</div>
          <div data-r="g4"''')
assert s.count(anchor) == 1, s.count(anchor)
LBL = "font-family: 'IBM Plex Mono', monospace; font-size: 10px; letter-spacing: .18em; color: #8a6a1c; margin-bottom: 14px;"
def card(href, logo, tier, name, ext=False):
    tgt = ' target="_blank" rel="noopener"' if ext else ''
    return f'''            <a href="{href}"{tgt} style="display: flex; align-items: center; gap: 22px; padding: 22px 26px; background: #ffffff; border: 1px solid var(--line); text-decoration: none; color: #0b1526;">
              {logo}
              <span style="display: flex; flex-direction: column; gap: 8px;">
                <span style="font-family: 'IBM Plex Mono', monospace; font-size: 10px; letter-spacing: .18em; color: #8a6a1c;">{tier}</span>
                <span style="font-family: Oswald, sans-serif; font-weight: 500; font-size: 20px; text-transform: uppercase; letter-spacing: .02em; color: #0b1526;">{name}</span>
              </span>
            </a>
'''
img = lambda src, alt, h: f'<img src="{src}" alt="{alt}" style="height: {h}px; width: auto; max-width: 170px; display: block; flex: none;">'
sino = '<span style="display: flex; align-items: center; justify-content: center; height: 52px; min-width: 96px; padding: 0 14px; background: #c8102e; color: #ffffff; font-family: Oswald, sans-serif; font-weight: 600; font-size: 18px; letter-spacing: .08em; flex: none;">SINOPEC</span>'
BLOCK = ('SPONSORS, STRATEGIC, MEDIA &amp; GOVERNMENT PARTNERS</div>\n'
  f'          <div style="{LBL}">SUMMIT SPONSORS</div>\n'
  '          <div data-r="g2" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px; margin-bottom: 40px;">\n'
  + card('/ace-energy', img('/assets/partners/ace-energy-logo.png', 'ACE Energy Group', 44), 'PLATINUM SPONSOR', 'ACE Energy Group')
  + card('/bauchi-state', img('/assets/partners/bauchi-state-logo.png', 'Bauchi State Government', 64), 'SPONSOR', 'Bauchi State Government')
  + card('http://www.sinopec.com/', sino, 'SPONSOR', 'Sinopec', ext=True)
  + '          </div>\n'
  f'          <div style="{LBL}">GOVERNMENT PARTNERS</div>\n'
  '          <div data-r="g4"')
s = s.replace(anchor, esc(BLOCK), 1)
s = s.replace('<div>SPONSORS, STRATEGIC, MEDIA &amp; GOVERNMENT PARTNERS</div> <div>NUPRC',
              '<div>SPONSORS, STRATEGIC, MEDIA &amp; GOVERNMENT PARTNERS</div> <div>Summit sponsors: <a href="/ace-energy">ACE Energy Group · Platinum sponsor</a> <a href="/bauchi-state">Bauchi State Government · Sponsor</a> <a href="http://www.sinopec.com/">Sinopec · Sponsor</a></div> <div>NUPRC', 1)
if "'Sinopec': '中国石化'" not in s:
    s = s.replace('var X = { ', "var X = { 'Sinopec': '中国石化', ", 1)
open('index.html', 'w').write(s)

p = open('partners.html').read()
if 'sinopec.com' not in p:
    k = p.find('<a class="dp" href="/bauchi-state"'); e = p.find('</a>', k) + 4
    SIN = '''
      <a class="dp" href="http://www.sinopec.com/" target="_blank" rel="noopener" style="text-decoration:none;color:inherit">
        <div class="logo" style="padding:0;border:none;background:none"><span style="display:flex;align-items:center;justify-content:center;height:84px;min-width:150px;padding:0 20px;background:#c8102e;color:#fff;font-family:Oswald,sans-serif;font-weight:600;font-size:26px;letter-spacing:.08em;border-radius:6px">SINOPEC</span></div>
        <span class="role" data-zh="赞助商">Sponsor</span>
        <h3 data-zh="中国石化">Sinopec</h3>
        <p data-zh="中国石油化工股份有限公司，中国最大的一体化能源化工企业之一，也是全球领先的炼油企业。">China Petroleum &amp; Chemical Corporation, one of China's largest integrated energy and chemical companies and a leading refiner worldwide.</p>
      </a>'''
    p = p[:e] + SIN + p[e:]
    open('partners.html', 'w').write(p)
print('ok')
