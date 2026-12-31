# SUPERSEDED (31 Dec 2026): the home consultants band is TopCo only, linked to topcoevents.com; Jayz appears under "Created by" in the footer. Do not rerun.
# Puts both summit consultants (Jayz Consult, Topco) in prominent bands:
#  - home: a band directly under the hero
#  - every SPA page: a band right above the footer (replaces the small footer strip)
import sys
def tiles(h):
    return f'''<div class="cs-row">
          <figure style="margin: 0; display: flex; flex-direction: column; align-items: center; gap: 10px;">
            <img src="/assets/partners/jayz-consult-logo.png" alt="Jayz Consult" style="height: {h}px; width: auto; display: block;">
            <figcaption style="font-family: 'IBM Plex Mono', monospace; font-size: 10px; letter-spacing: .16em; color: #6b7385;">ABUJA</figcaption>
          </figure>
          <span class="cs-sep" aria-hidden="true"></span>
          <figure style="margin: 0; display: flex; flex-direction: column; align-items: center; gap: 10px;">
            <img src="/assets/partners/topco-lockup.png" alt="Topco — The Oriental Pro-Energy Consulting Organization" style="height: {h}px; width: auto; max-width: 100%; display: block;">
            <figcaption style="font-family: 'IBM Plex Mono', monospace; font-size: 10px; letter-spacing: .16em; color: #6b7385;">BEIJING</figcaption>
          </figure>
        </div>'''
HOME = f'''      <section aria-label="Summit consultants" style="background: #ffffff; border-top: 1px solid #e4e6e0; border-bottom: 1px solid #e4e6e0;">
        <div style="max-width: 1240px; margin: 0 auto; padding: 34px 32px 30px; text-align: center;">
          <div style="font-family: 'IBM Plex Mono', monospace; font-size: 11px; letter-spacing: .2em; color: #0d7a4f; margin-bottom: 22px;">SUMMIT CONSULTANTS</div>
        {tiles(58)}
        </div>
      </section>

'''
BAND = f'''  <section aria-label="Summit consultants" style="background: #ffffff; border-top: 1px solid #e4e6e0;">
    <div style="max-width: 1240px; margin: 0 auto; padding: 40px 32px 36px; text-align: center;">
      <div style="font-family: 'IBM Plex Mono', monospace; font-size: 11px; letter-spacing: .2em; color: #0d7a4f; margin-bottom: 8px;">SUMMIT CONSULTANTS</div>
      <div style="font-size: 14px; color: #5b6472; margin-bottom: 24px;">The summit is organised by RMAFC with its consultants in Abuja and Beijing.</div>
      {tiles(52)}
    </div>
  </section>

'''
ZH = ("'SUMMIT CONSULTANTS': '峰会顾问机构', 'ABUJA': '阿布贾', 'BEIJING': '北京', "
      "'The summit is organised by RMAFC with its consultants in Abuja and Beijing.': '峰会由RMAFC主办，并由其在阿布贾和北京的顾问机构协助筹办。', ")
def esc(t): return t.replace('"', '\\"').replace('</', '<\\u002F').replace('\n', '\\n')
TICKER = '      <section style=\\"background: var(--hero); border-top: 1px solid var(--hero-line); overflow: hidden;\\">'
FOOTER = '  <footer style=\\"border-top'
POLICY = '    <div style=\\"max-width: 1240px; margin: 0 auto; padding: 0 32px 32px;\\">\\n      <div id=\\"data-policy\\"'
for f in sys.argv[1:]:
    s = open(f).read()
    if 'topco-lockup' in s: print(f, 'already'); continue
    # drop the old small footer strip
    i = s.find('SUMMIT CONSULTANT<')
    if i > 0:
        a = s.rfind('    <div style=\\"max-width: 1240px; margin: 0 auto; padding: 0 32px 32px;\\">', 0, i)
        b = s.find(POLICY, i)
        assert 0 < a < i < b, f
        s = s[:a] + s[b:]
    assert s.count(TICKER) == 1 and s.count(FOOTER) == 1, f
    s = s.replace(TICKER, esc(HOME) + TICKER).replace(FOOTER, esc(BAND) + FOOTER)
    s = s.replace("'SUMMIT CONSULTANT': '峰会顾问', ", '')
    s = s.replace('var X = { ', 'var X = { ' + ZH, 1)
    open(f, 'w').write(s); print(f, 'ok')
