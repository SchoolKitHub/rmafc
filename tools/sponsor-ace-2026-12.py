# Adds ACE Energy Group as the first confirmed (Platinum) sponsor:
#  - home: a sponsors band under the consultants band
#  - partners.html: a "Summit sponsors" section before institutional partners
import sys
LOGO = '/assets/partners/ace-energy-logo.png'
HOME = '''      <section aria-label="Summit sponsors" style="background: #ffffff; border-bottom: 1px solid #e4e6e0;">
        <div style="max-width: 1240px; margin: 0 auto; padding: 30px 32px 34px; text-align: center;">
          <div style="font-family: 'IBM Plex Mono', monospace; font-size: 11px; letter-spacing: .2em; color: #0d7a4f; margin-bottom: 20px;">SUMMIT SPONSORS</div>
          <a href="/ace-energy" style="display: inline-flex; flex-direction: column; align-items: center; gap: 12px; text-decoration: none;">
            <img src="''' + LOGO + '''" alt="ACE Energy Group" style="height: 60px; width: auto; display: block;">
            <span style="font-family: 'IBM Plex Mono', monospace; font-size: 10px; letter-spacing: .18em; color: #8a6a1c; border: 1px solid #d9c58f; background: #fbf6e8; padding: 5px 10px;">PLATINUM SPONSOR</span>
          </a>
        </div>
      </section>

'''
ZH = "'SUMMIT SPONSORS': '峰会赞助商', 'PLATINUM SPONSOR': '白金赞助商', "
def esc(t): return t.replace('"', '\\"').replace('</', '<\\u002F').replace('\n', '\\n')
TICKER = '      <section style=\\"background: var(--hero); border-top: 1px solid var(--hero-line); overflow: hidden;\\">'
s = open('index.html').read()
if 'ace-energy-logo' not in s:
    assert s.count(TICKER) == 1
    s = s.replace(TICKER, esc(HOME) + TICKER).replace('var X = { ', 'var X = { ' + ZH, 1)
    open('index.html', 'w').write(s); print('index ok')
PART = '''<section>
  <div class="wrap">
    <div class="sec-head">
      <span class="mono" data-zh="峰会赞助商">Summit sponsors</span>
      <h2 data-zh="支持峰会的企业">Companies sponsoring the summit</h2>
    </div>
    <div class="delivery">
      <a class="dp" href="/ace-energy" style="text-decoration:none;color:inherit">
        <div class="logo"><img src="''' + LOGO + '''" alt="ACE Energy Group"></div>
        <span class="role" data-zh="白金赞助商">Platinum sponsor</span>
        <h3>ACE Energy Group</h3>
        <p data-zh="尼日利亚综合能源集团，项目涵盖埃斯克拉沃斯近海300万吨/年浮式液化天然气、布鲁图综合能源枢纽、拉各斯伊乔拉500兆瓦发电驳船以及尼日尔三角洲上游资产。">A Nigerian integrated energy group developing the 3 MTPA ACE FLNG offshore Escravos, the Burutu Integrated Energy Hub, the 500 MW Ijora Power Barge in Lagos and upstream assets in the Niger Delta.</p>
      </a>
    </div>
  </div>
</section>

'''
p = open('partners.html').read()
KEY = '<section>\n  <div class="wrap">\n    <div class="sec-head">\n      <span class="mono" data-zh="机构合作伙伴">'
if 'ace-energy-logo' not in p:
    assert p.count(KEY) == 1
    p = p.replace(KEY, PART + KEY); open('partners.html', 'w').write(p); print('partners ok')
