# Adds the summit partner logos (Jayz Consult, TopCo) to the footer of the six SPA pages.
import sys
FOOT = '''    <div style="max-width: 1240px; margin: 0 auto; padding: 0 32px 32px;">
      <div style="border-top: 1px solid var(--line); padding-top: 28px;">
        <div style="font-family: 'IBM Plex Mono', monospace; font-size: 10px; letter-spacing: .16em; color: var(--muted); margin-bottom: 16px;">SUMMIT PARTNERS</div>
        <div style="display: flex; flex-wrap: wrap; gap: 16px;">
          <div style="display: flex; flex-direction: column; gap: 10px; text-decoration: none; background: #fff; border: 1px solid var(--line); border-radius: 6px; padding: 18px 22px; min-width: 220px;">
            <img src="/assets/partners/jayz-consult-logo.png" alt="Jayz Consult" loading="lazy" style="height: 46px; width: auto; align-self: flex-start;">
            <span style="font-family: 'IBM Plex Mono', monospace; font-size: 10px; letter-spacing: .12em; color: #5b6472;">Summit consultant · Abuja</span>
          </div>
          <a href="http://www.topcoevents.com/" target="_blank" rel="noopener" style="display: flex; flex-direction: column; gap: 10px; text-decoration: none; background: #fff; border: 1px solid var(--line); border-radius: 6px; padding: 18px 22px; min-width: 220px;">
            <img src="/assets/partners/topco-logo.svg" alt="Topco — The Oriental Pro-Energy Consulting Organization" loading="lazy" style="height: 46px; width: auto; align-self: flex-start;">
            <span style="font-family: 'IBM Plex Mono', monospace; font-size: 10px; letter-spacing: .12em; color: #5b6472;">China partner · Beijing</span>
          </a>
        </div>
      </div>
    </div>
'''
ZH = "'SUMMIT PARTNERS': '峰会合作伙伴', 'Summit consultant · Abuja': '峰会顾问 · 阿布贾', 'China partner · Beijing': '中国合作伙伴 · 北京', "
ANCHOR = '    <div style=\\"max-width: 1240px; margin: 0 auto; padding: 0 32px 32px;\\">\\n      <div id=\\"data-policy\\"'
def esc(t): return t.replace('"', '\\"').replace('</', '<\\u002F').replace('\n', '\\n')
for f in sys.argv[1:]:
    s = open(f).read()
    if 'assets/partners/topco-logo' in s: print(f, 'already'); continue
    assert s.count(ANCHOR) == 1, f
    s = s.replace(ANCHOR, esc(FOOT) + ANCHOR)
    s = s.replace('var X = { ', 'var X = { ' + ZH, 1)
    open(f, 'w').write(s); print(f, 'ok')
