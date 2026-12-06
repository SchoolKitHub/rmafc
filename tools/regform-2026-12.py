# Streamlines the registration form on the SPA bundle pages and aligns it with
# the TopCo (Beijing) registration form. Run from the repo root:
#   python3 /home/claude/work/regform.py
import sys

PAGES = ['index.html', 'about.html', 'news.html', 'opportunities.html', 'programme.html', 'register.html']


def esc(s):
    return s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('</', '<\\u002F')


def sub(s, old, new, label, count=1):
    n = s.count(old)
    if n != count:
        sys.exit(f'{label}: expected {count} match(es), found {n}')
    return s.replace(old, new)


LBL = 'display: flex; flex-direction: column; gap: 8px;'
SPAN = 'font-size: 13px; color: var(--muted);'
INP = 'padding: 13px 14px; border: 1px solid var(--line); background: var(--surface); font-size: 16px;'
REQ = ' <b style="color: var(--accent); font-weight: 600;">*</b>'


def head(text, first=False):
    margin = 'margin-bottom: 18px;' if first else 'margin: 48px 0 18px;'
    return (f'<div style="font-family: \'IBM Plex Mono\', monospace; font-size: 11px; letter-spacing: .16em; '
            f'color: var(--muted); {margin}">{text}</div>')


def field(label, value, handler, ph, full=False, req=False):
    col = ' grid-column: 1 / -1;' if full else ''
    return (f'<label style="{LBL}{col}">\n'
            f'  <span style="{SPAN}">{label}{REQ if req else ""}</span>\n'
            f'  <input value="{{{{ {value} }}}}" sc-camel-on-change="{{{{ {handler} }}}}" placeholder="{ph}" style="{INP}">\n'
            f'</label>')


def chips(lst, count):
    return (f'<div style="display: flex; flex-wrap: wrap; gap: 8px;">\n'
            f'  <sc-for list="{{{{ {lst} }}}}" as="c" hint-placeholder-count="{count}">\n'
            f'    <span sc-camel-on-click="{{{{ c.pick }}}}" style="padding: 10px 16px; font-size: 14px; cursor: pointer; '
            f'border: 1px solid {{{{ c.border }}}}; background: {{{{ c.bg }}}}; color: {{{{ c.fg }}}};">{{{{ c.label }}}}</span>\n'
            f'  </sc-for>\n</div>')


def grid(*items, top=False):
    mt = ' margin-top: 20px;' if top else ''
    return (f'<div data-r="g2" style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;{mt}">\n'
            + '\n'.join(items) + '\n</div>')


def note(text):
    return f'<div style="font-size: 14px; color: var(--muted); margin: -8px 0 16px; line-height: 1.5;">{text}</div>'


def sublabel(text, top=True):
    mt = '24px' if top else '0'
    return f'<div style="{SPAN} margin: {mt} 0 10px;">{text}</div>'


TEXTAREA = 'padding: 13px 14px; border: 1px solid var(--line); background: var(--surface); font-size: 16px; resize: vertical; font-family: inherit;'

NEW_FORM = '\n'.join([
    head('01 · COMPANY', first=True),
    grid(
        field('Company name', 'f.company', 'onCompany', 'Registered company or organization name', req=True),
        field('Company website', 'f.website', 'onWebsite', 'www.example.com'),
        field('Address', 'f.address', 'onAddress', 'Street, city, country', full=True),
    ),
    sublabel('Business type (choose all that apply)'),
    chips('businessTypes', 10),
    f'<label style="{LBL} margin-top: 20px;">\n'
    f'  <span style="{SPAN}">Main products &amp; services</span>\n'
    f'  <textarea value="{{{{ f.products }}}}" sc-camel-on-change="{{{{ onProducts }}}}" rows="2" '
    f'placeholder="Business scope and what your company offers" style="{TEXTAREA}"></textarea>\n</label>',

    head('02 · CONTACT PERSON'),
    grid(
        field('Full name', 'f.fullName', 'onFullName', 'Given and family name', req=True),
        field('Title', 'f.position', 'onPosition', 'Job title'),
        field('Email', 'f.email', 'onEmail', 'name@company.com', req=True),
        field('Mobile', 'f.phone', 'onPhone', 'Including country code', req=True),
    ),
    sublabel('Legal representative (if different from the contact person)'),
    grid(
        field('Name', 'f.legalRep', 'onLegalRep', 'Name of legal representative'),
        field('Mobile', 'f.legalRepMobile', 'onLegalRepMobile', 'Including country code'),
    ),

    head('03 · DELEGATES'),
    note('Add the people who will attend, up to 3. Skip this if the contact person is attending alone.'),
    '<sc-for list="{{ delegateRows }}" as="d" hint-placeholder-count="1">\n'
    '  <div style="border: 1px solid var(--line); background: var(--surface); padding: 18px; margin-bottom: 12px;">\n'
    '    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px;">\n'
    '      <span style="font-family: \'IBM Plex Mono\', monospace; font-size: 11px; letter-spacing: .14em; color: var(--accent);">{{ d.label }}</span>\n'
    '      <span sc-camel-on-click="{{ d.remove }}" style="font-size: 11px; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); cursor: pointer;" style-hover="color: #c0392b;">Remove</span>\n'
    '    </div>\n'
    + grid(
        field('Name', 'd.name', 'd.onName', 'Given and family name'),
        field('Position', 'd.position', 'd.onPosition', 'Job title'),
        field('Mobile', 'd.mobile', 'd.onMobile', 'Including country code'),
        field('Email', 'd.email', 'd.onEmail', 'name@company.com'),
    ) + '\n  </div>\n</sc-for>',
    '<sc-if value="{{ canAddDelegate }}" hint-placeholder-val="{{ true }}">\n'
    '  <span sc-camel-on-click="{{ addDelegate }}" style="display: inline-block; border: 1px dashed var(--line); padding: 12px 20px; font-size: 13px; letter-spacing: .1em; text-transform: uppercase; cursor: pointer;" style-hover="border-color: var(--accent); color: var(--accent);">+ Add a delegate</span>\n'
    '</sc-if>',

    head('04 · PARTICIPATION'),
    sublabel('How would you like to take part? (choose all that apply)', top=False),
    chips('participationOptions', 4),
    '<sc-if value="{{ wantsBooth }}" hint-placeholder-val="{{ false }}">\n'
    f'  <label style="{LBL} margin-top: 20px; max-width: 360px;">\n'
    f'    <span style="{SPAN}">Preferred booth number (optional)</span>\n'
    f'    <input value="{{{{ f.booth }}}}" sc-camel-on-change="{{{{ onBooth }}}}" placeholder="e.g. A05 or T02" style="{INP}">\n'
    '    <a href="/exhibition#floor" style="font-size: 13px; color: var(--accent);">See the floor plan →</a>\n'
    '  </label>\n</sc-if>',
    sublabel('Would you like to connect with the Nigerian government and learn about projects and investment policies?'),
    chips('govOptions', 2),
    f'<label style="{LBL} margin-top: 24px;">\n'
    f'  <span style="{SPAN}">Anything else? (optional)</span>\n'
    f'  <textarea value="{{{{ f.other }}}}" sc-camel-on-change="{{{{ onOther }}}}" rows="3" '
    f'placeholder="Projects you want to present, dietary needs, or anything the secretariat should know" style="{TEXTAREA}"></textarea>\n</label>',
    '',
])

# ---------- JS ----------
OLD_STATE = "form: { category: 'Investor', fullName: '', company: '', address: '', position: '', country: '', email: '', phone: '', interest: '', dietary: '', investment: '', fundraise: '', investible: '', stage: '', partnership: '', asset: '', location: '', capacity: '', other: '' },"
EMPTY_FORM = "{ category: '', company: '', website: '', address: '', businessType: [], products: '', fullName: '', position: '', email: '', phone: '', legalRep: '', legalRepMobile: '', participation: ['Attend as delegate'], booth: '', govConnect: '', other: '' }"
NEW_STATE = f"form: {EMPTY_FORM},\n    delegates: [],"

OLD_CATS_INIT = ("      const CATS = { exhibitor: 'Exhibitor', sponsor: 'Sponsor', investor: 'Investor', partner: 'Partner', media: 'Media', government: 'Government Representative', company: 'Oil & Gas Company' };\n"
                 "      const cat = CATS[(sp.get('category') || '').toLowerCase()];\n"
                 "      if (cat) this.setState(s => ({ form: { ...s.form, category: cat } }));\n")
NEW_CATS_INIT = ("      const PRE = { exhibitor: { participation: 'Exhibition booth' }, sponsor: { participation: 'Sponsorship' }, advertiser: { participation: 'Journal advertisement' },\n"
                 "        investor: { businessType: 'Investor' }, government: { businessType: 'Government Agency' }, company: { businessType: 'Operator' },\n"
                 "        media: { category: 'Media' }, partner: { category: 'Partner' } };\n"
                 "      const pre = PRE[(sp.get('category') || '').toLowerCase()];\n"
                 "      if (pre) this.setState(s => {\n"
                 "        const form = { ...s.form };\n"
                 "        if (pre.participation && !form.participation.includes(pre.participation)) form.participation = [...form.participation, pre.participation];\n"
                 "        if (pre.businessType) form.businessType = [pre.businessType];\n"
                 "        if (pre.category) form.category = pre.category;\n"
                 "        return { form };\n"
                 "      });\n")

OLD_CATEGORIES = """    const categories = ['Investor', 'Government Representative', 'Oil & Gas Company', 'Sponsor', 'Exhibitor', 'Media', 'Partner', 'Other'].map(label => ({
      label, pick: () => this.setState(st => ({ form: { ...st.form, category: label } })),
      bg: f.category === label ? 'var(--accent-soft)' : 'var(--surface)',
      fg: f.category === label ? 'var(--ink)' : 'var(--muted)',
      border: f.category === label ? accent : 'var(--line)'
    }));
"""
NEW_CATEGORIES = """    // Choice chips. Options match the TopCo (Beijing) registration form.
    const chip = (label, on, pick) => ({
      label, pick,
      bg: on ? 'var(--accent-soft)' : 'var(--surface)',
      fg: on ? 'var(--ink)' : 'var(--muted)',
      border: on ? accent : 'var(--line)'
    });
    const toggle = (key, label) => () => this.setState(st => {
      const cur = st.form[key] || [];
      return { form: { ...st.form, [key]: cur.includes(label) ? cur.filter(x => x !== label) : [...cur, label] } };
    });
    const businessTypes = ['Government Agency', 'Industry Association', 'Service Supplier', 'Operator', 'Contractor', 'Trader', 'Agent', 'Vendor', 'Manufacturer', 'Investor']
      .map(label => chip(label, f.businessType.includes(label), toggle('businessType', label)));
    const participationOptions = ['Attend as delegate', 'Exhibition booth', 'Journal advertisement', 'Sponsorship']
      .map(label => chip(label, f.participation.includes(label), toggle('participation', label)));
    const govOptions = ['Yes', 'No']
      .map(label => chip(label, f.govConnect === label, () => this.setState(st => ({ form: { ...st.form, govConnect: st.form.govConnect === label ? '' : label } }))));
    const setDelegate = (id, k) => e => { const v = e.target.value; this.setState(st => ({ delegates: st.delegates.map(x => x.id === id ? { ...x, [k]: v } : x) })); };
    const delegateRows = this.state.delegates.map((x, i) => ({
      ...x, label: 'Delegate ' + (i + 1),
      onName: setDelegate(x.id, 'name'), onPosition: setDelegate(x.id, 'position'),
      onMobile: setDelegate(x.id, 'mobile'), onEmail: setDelegate(x.id, 'email'),
      remove: () => this.setState(st => ({ delegates: st.delegates.filter(y => y.id !== x.id) }))
    }));
    const categoryFor = form => {
      if (form.category === 'Media' || form.category === 'Partner') return form.category;
      if (form.participation.includes('Exhibition booth')) return 'Exhibitor';
      if (form.participation.includes('Sponsorship') || form.participation.includes('Journal advertisement')) return 'Sponsor';
      if (form.businessType.includes('Investor')) return 'Investor';
      if (form.businessType.includes('Government Agency')) return 'Government Representative';
      if (form.businessType.includes('Operator')) return 'Oil & Gas Company';
      return 'Delegate';
    };
"""

OLD_RETURN_CATS = "      categories, f,\n"
NEW_RETURN_CATS = ("      f, businessTypes, participationOptions, govOptions, delegateRows,\n"
                   "      canAddDelegate: this.state.delegates.length < 3,\n"
                   "      addDelegate: () => this.setState(st => st.delegates.length >= 3 ? null : ({ delegates: [...st.delegates, { id: Date.now() + Math.random(), name: '', position: '', mobile: '', email: '' }] })),\n"
                   "      wantsBooth: f.participation.includes('Exhibition booth'),\n"
                   "      sideLabel: f.participation.length ? f.participation.join(' · ') : '—',\n")

OLD_HANDLERS_START = "      onFullName: this.field('fullName'), onCompany: this.field('company'),"
OLD_HANDLERS_END = "onCapacity: this.field('capacity'),\n"
NEW_HANDLERS = ("      onFullName: this.field('fullName'), onCompany: this.field('company'), onWebsite: this.field('website'),\n"
                "      onAddress: this.field('address'), onProducts: this.field('products'), onPosition: this.field('position'),\n"
                "      onEmail: this.field('email'), onPhone: this.field('phone'), onLegalRep: this.field('legalRep'),\n"
                "      onLegalRepMobile: this.field('legalRepMobile'), onBooth: this.field('booth'), onOther: this.field('other'),\n")

OLD_VALIDATE = """        if (!f.fullName.trim() || !f.email.includes('@')) {
          this.setState({ note: 'A full name and a valid email address are required.', err: true });
          return;
        }"""
NEW_VALIDATE = """        if (!f.company.trim() || !f.fullName.trim() || !f.email.includes('@') || !f.phone.trim()) {
          this.setState({ note: 'Please fill in the company name, contact person, email and mobile number.', err: true });
          return;
        }"""

OLD_BODY = "body: JSON.stringify({ ...this.state.form, attachments, source: this.src || '' })"
NEW_BODY = ("body: JSON.stringify({ ...f, category: categoryFor(f), businessType: f.businessType.join(', '), participation: f.participation.join(', '),\n"
            "              delegates: this.state.delegates.filter(x => x.name || x.email || x.mobile).map(({ name, position, mobile, email }) => ({ name, position, mobile, email })),\n"
            "              attachments, source: this.src || '' })")

OLD_TRACK = "this.track('generate_lead', { registration_category: this.state.form.category, area_of_interest: this.state.form.interest, country: this.state.form.country, language: this.isZh() ? 'zh' : 'en' });"
NEW_TRACK = "this.track('generate_lead', { registration_category: categoryFor(f), participation: f.participation.join(', '), business_type: f.businessType.join(', '), delegates: this.state.delegates.length, language: this.isZh() ? 'zh' : 'en' });"

OLD_RESET_FORM = "        form: { category: 'Investor', fullName: '', company: '', address: '', position: '', country: '', email: '', phone: '', interest: '', dietary: '', investment: '', fundraise: '', investible: '', stage: '', partnership: '', asset: '', location: '', capacity: '', other: '' }\n"
NEW_RESET_FORM = f"        form: {EMPTY_FORM}, delegates: []\n"

ZH = {
    'Company name': '公司名称', 'Registered company or organization name': '公司或机构注册名称',
    'Company website': '公司网址', 'Address': '地址',
    'Business type (choose all that apply)': '业务类型（可多选）',
    'Government Agency': '政府机构', 'Industry Association': '行业协会', 'Service Supplier': '服务供应商',
    'Operator': '运营商', 'Contractor': '承包商', 'Trader': '贸易商', 'Agent': '代理商', 'Vendor': '供应商',
    'Manufacturer': '制造商', 'Investor': '投资者',
    'Main products & services': '主要产品与服务', 'Business scope and what your company offers': '经营范围及公司提供的产品与服务',
    '01 · COMPANY': '01 · 公司信息', '02 · CONTACT PERSON': '02 · 联系人', '03 · DELEGATES': '03 · 参会代表',
    '04 · PARTICIPATION': '04 · 参与方式', '05 · SUPPORTING DOCUMENTS (OPTIONAL)': '05 · 证明文件（选填）',
    'Full name': '姓名', 'Title': '职务', 'Email': '电子邮箱', 'Mobile': '手机', 'Name': '姓名', 'Position': '职位',
    'Job title': '职务', 'Including country code': '含国家代码', 'Given and family name': '名和姓',
    'Legal representative (if different from the contact person)': '法定代表人（如与联系人不同）',
    'Name of legal representative': '法定代表人姓名',
    'Add the people who will attend, up to 3. Skip this if the contact person is attending alone.': '请填写参会人员，最多3位。如仅联系人本人参会，可跳过此项。',
    'Delegate 1': '代表 1', 'Delegate 2': '代表 2', 'Delegate 3': '代表 3', 'Remove': '删除', '+ Add a delegate': '+ 添加参会代表',
    'How would you like to take part? (choose all that apply)': '您希望以何种方式参与？（可多选）',
    'Attend as delegate': '作为代表参会', 'Exhibition booth': '展位', 'Journal advertisement': '会刊广告', 'Sponsorship': '赞助',
    'Preferred booth number (optional)': '意向展位号（选填）', 'e.g. A05 or T02': '例如：A05 或 T02', 'See the floor plan →': '查看平面图 →',
    'Would you like to connect with the Nigerian government and learn about projects and investment policies?': '是否希望对接尼日利亚政府，了解相关项目及投资政策？',
    'Yes': '是', 'No': '否', 'Anything else? (optional)': '其他信息（选填）',
    'Projects you want to present, dietary needs, or anything the secretariat should know': '希望推介的项目、饮食需求或需要秘书处了解的其他事项',
    'TAKING PART AS': '参与方式',
    'Please fill in the company name, contact person, email and mobile number.': '请填写公司名称、联系人、电子邮箱和手机号码。',
}

SNAP_OLD_START = '<div>01 · REGISTRATION CATEGORY</div>'
SNAP_OLD_END = '<div>04 · SUPPORTING DOCUMENTS &amp; MEDIA</div>'
SNAP_NEW = ('<div>01 · COMPANY</div> <div>Company name Company website Address</div> <div>Business type: Government Agency, Industry Association, '
            'Service Supplier, Operator, Contractor, Trader, Agent, Vendor, Manufacturer, Investor</div> Main products &amp; services '
            '<div>02 · CONTACT PERSON</div> <div>Full name Title Email Mobile</div> Legal representative '
            '<div>03 · DELEGATES</div> <div>Up to 3 delegates: name, position, mobile, email</div> '
            '<div>04 · PARTICIPATION</div> <div>Attend as delegate Exhibition booth Journal advertisement Sponsorship</div> '
            'Connect with the Nigerian government and learn about projects and investment policies ')


def js_dict_entry(k, v):
    return "'" + k.replace("\\", "\\\\").replace("'", "\\'") + "': '" + v.replace("'", "\\'") + "'"


for page in PAGES:
    s = open(page, encoding='utf-8').read()

    # 1. Form markup: everything from heading 01 up to the documents heading.
    a = s.index(esc('<div style="font-family: \'IBM Plex Mono\', monospace; font-size: 11px; letter-spacing: .16em; color: var(--muted); margin-bottom: 18px;">01 · REGISTRATION CATEGORY'))
    b = s.index(esc('<div style="font-family: \'IBM Plex Mono\', monospace; font-size: 11px; letter-spacing: .16em; color: var(--muted); margin: 48px 0 18px;">04 · SUPPORTING DOCUMENTS &amp; MEDIA'))
    indent = '\n            '
    s = s[:a] + esc(NEW_FORM.replace('\n', indent)) + s[b:]
    s = sub(s, '04 · SUPPORTING DOCUMENTS &amp; MEDIA<\\u002Fdiv>', '05 · SUPPORTING DOCUMENTS (OPTIONAL)<\\u002Fdiv>', page + ' docs heading')

    # 2. Sidebar
    s = sub(s, esc('SELECTED CATEGORY</div>\n              <div style="font-family: Oswald, sans-serif; font-size: 24px; text-transform: uppercase;">{{ f.category }}</div>'),
            esc('TAKING PART AS</div>\n              <div style="font-family: Oswald, sans-serif; font-size: 19px; line-height: 1.3; text-transform: uppercase;">{{ sideLabel }}</div>'),
            page + ' sidebar')

    # 3. Script
    for old, new, lbl in [(OLD_STATE, NEW_STATE, 'state'), (OLD_CATS_INIT, NEW_CATS_INIT, 'deep link'),
                          (OLD_CATEGORIES, NEW_CATEGORIES, 'categories'), (OLD_RETURN_CATS, NEW_RETURN_CATS, 'return'),
                          (OLD_VALIDATE, NEW_VALIDATE, 'validate'), (OLD_BODY, NEW_BODY, 'body'), (OLD_TRACK, NEW_TRACK, 'track'),
                          (OLD_RESET_FORM, NEW_RESET_FORM, 'reset')]:
        s = sub(s, esc(old), esc(new), f'{page} {lbl}')
    hs = s.index(esc(OLD_HANDLERS_START)); he = s.index(esc(OLD_HANDLERS_END), hs) + len(esc(OLD_HANDLERS_END))
    s = s[:hs] + esc(NEW_HANDLERS) + s[he:]
    # Option lists the new form no longer uses.
    for key in ['interestOptions', 'fundraiseOptions', 'stageOptions', 'partnershipOptions', 'dietaryOptions']:
        i = s.index('      ' + key + ': [')
        j = s.index('],\\n', i) + len('],\\n')
        s = s[:i] + s[j:]

    # 4. zh dictionary
    marker = "  var X = { "
    entries = ', '.join(js_dict_entry(k, v) for k, v in ZH.items()) + ', '
    s = sub(s, marker, marker + entries, page + ' zh')

    # 5. Static snapshot for crawlers (register page content block)
    if SNAP_OLD_START in s:
        i = s.index(SNAP_OLD_START); j = s.index(SNAP_OLD_END, i)
        s = s[:i] + SNAP_NEW + '<div>05 · SUPPORTING DOCUMENTS (OPTIONAL)</div>' + s[j + len(SNAP_OLD_END):]
        s = s.replace('<div>SELECTED CATEGORY</div> <div>Investor</div>', '<div>TAKING PART AS</div> <div>Attend as delegate</div>')

    for gone in ['onFundraise', 'fundraiseOptions', 'onInterest', 'REGISTRATION CATEGORY', 'f.category']:
        if gone in s[s.index('<script type="__bundler') if '<script type="__bundler' in s else 0:]:
            print('note: still present in', page, gone)
    open(page, 'w', encoding='utf-8').write(s)
    print('ok', page)
