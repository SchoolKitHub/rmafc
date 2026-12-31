# Logo -> official website, with an arrow badge. Runs LAST from gen.py, over pages already written to OUT.
# House rule (Dec 2026): on every company, sponsor, state and institution page, the logo links to the
# organisation's official website and carries a visible "Official website ↗" marker.
# To add a page: put its slug here. Use the organisation's own domain only (never a directory or news site).
# Pages with no logo in the hero get one inserted from ADD_LOGO.
import re as _re

OFFICIAL = {
    'abia-state':        'https://abiastate.gov.ng/',
    'akwa-ibom-state':   'https://akwaibomstate.gov.ng/',
    'bauchi-state':      'https://www.bauchistate.gov.ng/',
    'asiko':             'https://asikoenergy.com/',
    'transit-oil':       'https://www.transitoil.com.ng/',
    'santacc-energy':    'https://www.santacc.com/',
    'dexin-steel-pipe':  'http://www.dexintube.com/',
    'sinopec':           'http://ssc.sinopec.com/',
    'nipc':              'https://nipc.gov.ng/',
    'ace-energy':        'https://ace-site-combined.vercel.app/#projects',
    'nuprc':             'https://www.nuprc.gov.ng/',
    'nmdpra':            'https://www.nmdpra.gov.ng/',
    'ncdmb':             'https://ncdmb.gov.ng/',
    'ogfza':             'https://ogfza.gov.ng/',
    # awaiting the official address: 'authentic-pipe-fitting'
}
ADD_LOGO = {  # slug: (logo, alt, height) for pages whose hero has no logo yet
    'ace-energy': ('/assets/partners/ace-energy-logo.png', 'ACE Energy Group logo', 60),
    'asiko':      ('/assets/partners/asiko-logo.png', 'Asiko Hydrocarbon logo', 56),
}
OFF_CSS = '''<style>
  .offlogo{display:inline-flex;align-items:center;gap:12px;flex-wrap:wrap;text-decoration:none;color:inherit;margin:4px 0 16px}
  .offlogo>div{margin:0!important;transition:transform .15s,box-shadow .15s}
  .offlogo:hover>div{transform:translateY(-2px);box-shadow:0 6px 18px rgba(0,0,0,.25)}
  .offarr{display:inline-flex;align-items:center;gap:6px;font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:.12em;text-transform:uppercase;
          color:#fff;border:1px solid rgba(255,255,255,.55);border-radius:999px;padding:6px 12px;background:rgba(255,255,255,.08)}
  .offarr i{font-style:normal;font-size:15px;line-height:1;transition:transform .15s}
  .offlogo:hover .offarr{background:#fff;color:#0f1a2e}.offlogo:hover .offarr i{transform:translate(2px,-2px)}
  .offarr small{font-size:10px;letter-spacing:.04em;text-transform:none;opacity:.8}
</style>'''
_LOGO_DIV = _re.compile(r'<div style="display:inline-block;background:#fff;padding:[^"]*margin:4px 0 16px">(?:<img [^>]*>|<b [^>]*>[^<]*</b>)</div>')

def _host(u):
    return _re.sub(r'^https?://(www\.)?', '', u).split('#')[0].rstrip('/')

def _wrap(slug, html):
    url = OFFICIAL.get(slug)
    hero = html.find('<div class="hero">')
    if hero < 0:
        return html, 'no hero'
    if slug in ADD_LOGO and not _LOGO_DIV.search(html, hero):
        src, alt, h = ADD_LOGO[slug]
        logo = f'<div style="display:inline-block;background:#fff;padding:10px 14px;border-radius:6px;margin:4px 0 16px"><img src="{src}" alt="{alt}" style="height:{h}px;width:auto;display:block"></div><br>'
        i = html.index('<span class="tag mono', hero)
        html = html[:i] + logo + html[i:]
    m = _LOGO_DIV.search(html, hero)
    if not m or not url:
        return html, 'logo only' if m else 'no logo'
    badge = (f'<span class="offarr" data-zh="官方网站 <i>↗</i> <small>{_host(url)}</small>">Official website <i>↗</i> <small>{_host(url)}</small></span>')
    a = (f'<a class="offlogo" href="{url}" target="_blank" rel="noopener" title="Official website: {_host(url)}" '
         f'aria-label="Official website (opens in a new tab)">{m.group(0)}{badge}</a>')
    html = html[:m.start()] + a + html[m.end():]
    html = html.replace('</head>', OFF_CSS + '</head>', 1)
    return html, 'linked ' + _host(url)

for _slug in sorted(set(OFFICIAL) | set(ADD_LOGO)):
    _p = os.path.join(OUT, _slug + '.html')
    if not os.path.exists(_p):
        print('   official-link: missing page', _slug); continue
    _h, _st = _wrap(_slug, open(_p).read())
    open(_p, 'w').write(_h)
    print(f'   official-link {_slug}: {_st}')
