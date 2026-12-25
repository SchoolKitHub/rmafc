# Asiko Hydrocarbon confirmed as Gold Sponsor (25 Dec 2026): relabel the page tag, keep the exhibitor styling.
_p = os.path.join(OUT, 'asiko.html'); _s = open(_p).read()
_a = 'data-zh="参展企业 · 天然气 · 燃除气与压缩天然气">Exhibitor · Gas · Flare gas and CNG'
assert _s.count(_a) >= 1
_s = _s.replace(_a, 'data-zh="黄金赞助商 · 天然气 · 燃除气与压缩天然气">Gold Sponsor · Gas · Flare gas and CNG')
open(_p, 'w').write(_s)
