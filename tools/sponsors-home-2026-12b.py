# Home: show the confirmed summit sponsors (ACE Energy Group, Bauchi State Government)
# above the government partners.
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
  + '          </div>\n'
  f'          <div style="{LBL}">GOVERNMENT PARTNERS</div>\n'
  '          <div data-r="g4"')
s = s.replace(anchor, esc(BLOCK), 1)
s = s.replace('<div>SPONSORS, STRATEGIC, MEDIA &amp; GOVERNMENT PARTNERS</div> <div>NUPRC',
              '<div>SPONSORS, STRATEGIC, MEDIA &amp; GOVERNMENT PARTNERS</div> <div>Summit sponsors: <a href="/ace-energy">ACE Energy Group · Platinum sponsor</a> <a href="/bauchi-state">Bauchi State Government · Sponsor</a></div> <div>NUPRC', 1)
open('index.html', 'w').write(s)

# Sinopec removed 24 Dec 2026 pending clarification (sino mark kept for reuse).
print('ok')
