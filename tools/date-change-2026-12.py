# Sets the summit date to 23–24 March 2027 everywhere (replacing "February–March 2027").
import re, sys, subprocess
R = [
    ('holding in February–March 2027', 'holding on March 23–24, 2027'),
    ('Beijing, in February–March 2027', 'Beijing, on March 23–24, 2027'),
    ('Beijing in February–March 2027', 'Beijing on March 23–24, 2027'),
    ('February–March 2027', 'March 23–24, 2027'),
    ('FEBRUARY–MARCH 2027', 'MARCH 23–24, 2027'),
    ('Feb–Mar 2027', 'Mar 23–24, 2027'),
    ('FEB–MAR 2027', 'MAR 23–24, 2027'),
    ('2027年2月至3月', '2027年3月23日至24日'),
    ('2027年2–3月', '2027年3月23–24日'),
    ('2027-02-24T09:00:00+08:00', '2027-03-23T09:00:00+08:00'),
    ('"startDate": "2027-02"', '"startDate": "2027-03-23"'), ('"endDate": "2027-03"', '"endDate": "2027-03-24"'),
    ('\\"startDate\\": \\"2027-02\\"', '\\"startDate\\": \\"2027-03-23\\"'), ('\\"endDate\\": \\"2027-03\\"', '\\"endDate\\": \\"2027-03-24\\"'),
]
files = subprocess.check_output(['git', 'ls-files']).decode().split()
for f in files:
    if not re.search(r'\.(html|js|mjs|py|tpl|json|xml|txt|md)$', f) or f.endswith('date-change-2026-12.py'): continue
    s = open(f, encoding='utf-8').read(); o = s
    for a, b in R: s = s.replace(a, b)
    if s != o: open(f, 'w', encoding='utf-8').write(s); print('updated', f)
