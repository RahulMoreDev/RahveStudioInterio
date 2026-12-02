"""
inject_navbar.py
Replaces the old hamburger-only navbar in every subpage with the new
desktop horizontal navbar (matching index.html).
Run: python inject_navbar.py
"""

import re, os

BASE = os.path.dirname(os.path.abspath(__file__))

# ── NEW NAVBAR CSS ────────────────────────────────────────────────────────────
NEW_NAV_CSS = """
    /* ===== NEW NAVBAR ===== */
    html,body{overflow-x:hidden}
    .header{position:fixed;z-index:100;inset:0 0 auto;height:78px;display:flex;align-items:center;justify-content:space-between;padding:0 clamp(18px,5vw,72px);background:var(--sage);transition:height .3s ease,box-shadow .3s ease}
    .header.scrolled{height:66px;box-shadow:0 6px 20px rgba(23,24,22,.08)}
    .brand{display:inline-flex;flex-direction:column;align-items:center;color:var(--ink);text-decoration:none}
    .brand-sig{font-family:'Allura','Cormorant Garamond',cursive;font-size:34px;line-height:.85;font-weight:400}
    .brand-sub{font-family:'DM Sans',sans-serif;font-size:7px;font-weight:500;letter-spacing:.38em;text-transform:uppercase;margin-top:2px}
    .desktop-nav{display:flex;align-items:center;gap:clamp(14px,1.8vw,24px)}
    .desktop-nav>a,.nav-dropdown-btn{display:inline-flex;align-items:center;gap:3px;font-family:'DM Sans',sans-serif;font-size:11px;font-weight:500;line-height:1.2;letter-spacing:.18em;text-transform:uppercase;color:var(--ink);background:transparent;border:0;cursor:pointer;padding:6px 0;position:relative;white-space:nowrap;transition:color .2s ease;text-decoration:none}
    .desktop-nav>a:hover,.nav-dropdown-btn:hover,.desktop-nav>a.active,.nav-dropdown-btn.active{color:#9d5147}
    .desktop-nav>a.active::after{content:'';position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--ink)}
    .nav-dropdown{position:relative;display:inline-flex;align-items:center}
    .nav-dropdown-btn::after{content:'▾';font-size:9px;line-height:1}
    .nav-dropdown-menu{position:absolute;top:100%;left:50%;transform:translateX(-50%) translateY(8px);min-width:200px;background:#fff;box-shadow:0 12px 30px rgba(23,24,22,.12);padding:8px 0;opacity:0;visibility:hidden;transition:.22s ease;z-index:120}
    .nav-dropdown.open .nav-dropdown-menu{opacity:1;visibility:visible;transform:translateX(-50%) translateY(0)}
    @media(hover:hover){
      .nav-dropdown:hover .nav-dropdown-menu{opacity:1;visibility:visible;transform:translateX(-50%) translateY(0)}
    }
    .nav-dropdown-menu a{display:block;padding:9px 18px;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink);white-space:nowrap;text-decoration:none}
    .nav-dropdown-menu a:hover{background:#f5f3ee;color:#9d5147}
    .menu-button,.menu-panel{display:none!important}
    @media(max-width:820px){
      .header,.header.scrolled{height:68px;padding:0 20px;justify-content:flex-start;gap:14px}
      .brand{flex:0 0 auto}
      .brand-sig{font-size:28px}
      .desktop-nav{flex:1;justify-content:center;gap:12px}
      .desktop-nav>a,.nav-dropdown-btn{font-size:10px;letter-spacing:.13em}
    }
    @media(max-width:680px){
      .header,.header.scrolled{height:auto;min-height:54px;width:100%;inset:0 0 auto;flex-direction:row;align-items:center;justify-content:flex-start;gap:10px;padding:7px 10px}
      .brand-sig{font-size:20px;line-height:.88}
      .brand-sub{font-size:5px;letter-spacing:.24em;margin-top:2px}
      .desktop-nav{flex:1;min-width:0;justify-content:center;flex-wrap:nowrap;gap:8px}
      .desktop-nav>a,.nav-dropdown-btn{font-size:8.2px;letter-spacing:.04em;padding:4px 0}
      .nav-dropdown-btn::after{font-size:7.5px}
      .nav-dropdown-menu{left:auto;right:0;transform:translateY(8px);min-width:185px}
      .nav-dropdown.open .nav-dropdown-menu{transform:translateY(0)}
      .nav-dropdown-menu a{padding:11px 16px}
      .about-hero,.banner,.contact-banner,.news-page{margin-top:54px}
      .hero{padding-top:54px}
    }
    @media(max-width:480px){
      .header,.header.scrolled{padding:7px 8px;gap:8px;min-height:50px}
      .brand-sig{font-size:18px}
      .brand-sub{font-size:4.5px;letter-spacing:.2em}
      .desktop-nav{justify-content:center;gap:7px}
      .desktop-nav>a,.nav-dropdown-btn{font-size:7.4px;letter-spacing:.02em}
      .nav-dropdown-btn::after{font-size:7px}
      .about-hero,.banner,.contact-banner,.news-page{margin-top:50px}
      .hero{padding-top:50px}
    }
    @media(max-width:350px){
      .desktop-nav{justify-content:center;gap:4px}
      .desktop-nav>a,.nav-dropdown-btn{font-size:6.6px;letter-spacing:0}
    }
    .footer{width:100%!important;display:flex!important;flex-direction:column!important;justify-content:space-between!important;padding:82px clamp(88px,9vw,140px) 36px!important;min-height:410px!important;text-align:left!important;overflow:hidden!important}
    .footer .lamp{width:clamp(64px,7.5vw,112px)!important;height:auto!important;max-height:185px!important}
    .footer .lamp.left{left:clamp(6px,1.5vw,20px)!important}
    .footer .lamp.right{right:clamp(6px,1.5vw,20px)!important}
    .footer-grid,.footer-main{position:relative;z-index:2;width:100%!important;max-width:none!important;margin:0!important;display:grid!important;grid-template-columns:1fr auto!important;gap:24px 48px!important;align-items:start!important}
    .footer .wordmark,.footer-brand-wordmark{display:inline-flex!important;flex-direction:column!important;align-items:flex-start!important;font-size:clamp(40px,4.5vw,56px)!important;line-height:.9!important;text-decoration:none!important}
    .footer .wordmark small,.footer-brand-wordmark small{font-size:8px!important;letter-spacing:.36em!important;margin-top:4px!important}
    .footer address,.footer-address{margin:14px 0 0!important;font-size:12.5px!important;line-height:1.85!important}
    .footer address>a,.footer-address>a{display:block!important;margin:0!important}
    .footer-socials{justify-content:flex-start!important;margin-top:10px!important}
    .footer-grid>div:last-child,.footer-pages{text-align:right!important}
    .footer h2{font-size:28px!important;margin:0 0 12px!important}
    .footer nav{display:grid!important;gap:10px!important;justify-items:end!important}
    .footer nav a{font-size:11px!important;letter-spacing:.14em!important;white-space:nowrap!important}
    .credit,.footer-credit{width:100%!important;max-width:none!important;margin:28px 0 0!important;padding-top:16px!important;font-size:11px!important;text-align:center!important}
    @media(min-width:1440px){
      .about-hero,.banner,.contact-banner,.news-hero,.hero-image{height:clamp(460px,38vw,560px)!important}
      .footer{padding:96px clamp(150px,13vw,200px) 44px!important;min-height:440px!important}
      .footer .lamp{width:108px!important;max-height:185px!important}
      .footer .wordmark,.footer-brand-wordmark{font-size:60px!important}
    }
    @media(min-width:1024px) and (max-width:1439px){
      .about-hero,.banner,.contact-banner,.news-hero,.hero-image{height:clamp(360px,40vw,460px)!important}
      .footer{padding:82px clamp(132px,13vw,168px) 36px!important;min-height:410px!important}
      .footer .lamp{width:90px!important;max-height:165px!important}
    }
    @media(min-width:601px) and (max-width:1023px){
      .about-hero,.banner,.contact-banner,.news-hero,.hero-image{height:clamp(270px,40vw,370px)!important}
      .footer{padding:84px clamp(56px,8vw,96px) 34px!important;min-height:480px!important}
      .footer .lamp{width:84px!important;max-height:150px!important}
    }
    @media(max-width:820px){
      .footer{padding:84px 24px 32px!important;min-height:480px!important;text-align:center!important}
      .footer-grid,.footer-main{grid-template-columns:1fr!important;gap:24px!important}
      .footer .wordmark,.footer-brand-wordmark{align-items:center!important;padding:0 36px!important}
      .footer-socials{justify-content:center!important}
      .footer-grid>div:last-child,.footer-pages{text-align:center!important}
      .footer nav{justify-items:center!important}
      .floating{width:36px!important;height:36px!important;right:10px!important;bottom:10px!important}
    }
    @media(max-width:600px){
      .about-hero,.banner,.contact-banner,.news-hero,.hero-image{height:clamp(190px,33vh,260px)!important}
      .footer{padding:120px 18px 34px!important;min-height:580px!important;text-align:center!important}
      .footer .lamp{width:68px!important;max-height:125px!important}
      .footer-grid,.footer-main{gap:28px!important}
      .footer .wordmark,.footer-brand-wordmark{font-size:46px!important}
      .footer address,.footer-address{font-size:12px!important;line-height:1.8!important}
      .footer h2{font-size:32px!important;margin-bottom:12px!important}
      .footer nav{gap:13px!important;justify-items:center!important}
      .footer nav a{font-size:11px!important;letter-spacing:.12em!important}
      .credit,.footer-credit{margin-top:28px!important;padding-top:16px!important;font-size:10.5px!important}
    }
    /* ===== END NEW NAVBAR ===== */"""

# ── NEW NAVBAR JS ─────────────────────────────────────────────────────────────
NEW_NAV_JS = """
    /* ===== NEW NAVBAR JS ===== */
    const header=document.querySelector('.header');
    addEventListener('scroll',()=>header.classList.toggle('scrolled',scrollY>24),{passive:true});
    document.querySelectorAll('.nav-dropdown').forEach(dd=>{
      const btn=dd.querySelector('.nav-dropdown-btn');
      if(!btn)return;
      btn.addEventListener('click',e=>{
        e.stopPropagation();
        const open=dd.classList.toggle('open');
        btn.setAttribute('aria-expanded',open);
      });
    });
    document.addEventListener('click',e=>{
      document.querySelectorAll('.nav-dropdown.open').forEach(dd=>{
        if(!dd.contains(e.target)){
          dd.classList.remove('open');
          dd.querySelector('.nav-dropdown-btn')?.setAttribute('aria-expanded','false');
        }
      });
    });
    /* ===== END NEW NAVBAR JS ===== */"""


def nav_html(active=''):
    """Return new navbar header + mobile drawer HTML."""
    home_cls    = ' class="active"' if active == 'home' else ''
    about_cls   = ' class="active"' if active == 'about' else ''
    proj_cls    = ' active' if active == 'projects' else ''
    news_cls    = ' class="active"' if active == 'news' else ''
    contact_cls = ' class="active"' if active == 'contact' else ''
    return f"""  <header class="header" id="header">
    <a class="brand" href="index.html" aria-label="CasaInterio home">
      <span class="brand-sig">CasaInterio</span>
      <span class="brand-sub">Architects</span>
    </a>
    <nav class="desktop-nav" aria-label="Primary navigation">
      <a href="index.html"{home_cls}>Home</a>
      <a href="about-us.html"{about_cls}>About Us</a>
      <div class="nav-dropdown">
        <button class="nav-dropdown-btn{proj_cls}" type="button" aria-expanded="false">Projects</button>
        <div class="nav-dropdown-menu">
          <a href="interior-design.html">Interior Design</a>
          <a href="architectural-design.html">Architectural Design</a>
          <a href="modular-kitchen.html">Modular Kitchen</a>
          <a href="bespoke-furnitures.html">Bespoke Furnitures</a>
        </div>
      </div>
      <a href="news-events.html"{news_cls}>News &amp; Events</a>
      <a href="contact-us.html"{contact_cls}>Contact Us</a>
    </nav>
    <button class="menu-button" type="button" aria-label="Open navigation" aria-expanded="false"><i></i><i></i><i></i></button>
  </header>
  <nav class="menu-panel" aria-label="Mobile navigation">
    <a class="menu-home" href="index.html">HOME</a>
    <a href="about-us.html">ABOUT US</a>
    <button class="projects-toggle" type="button" aria-expanded="false">PROJECTS &#9662;</button>
    <div class="menu-projects">
      <a href="interior-design.html">Interior Design</a>
      <a href="architectural-design.html">Architectural Design</a>
      <a href="modular-kitchen.html">Modular Kitchen</a>
      <a href="bespoke-furnitures.html">Bespoke Furnitures</a>
    </div>
    <a href="news-events.html">NEWS &amp; EVENTS</a>
    <a href="contact-us.html">CONTACT US</a>
  </nav>"""


# ── OLD CSS PATTERNS TO REMOVE ────────────────────────────────────────────────
OLD_CSS_PATTERNS = [
    # header + scrolled
    r'\.header\{[^}]+\}',
    r'\.header\.scrolled\{[^}]+\}',
    # wordmark
    r'\.wordmark\{[^}]+\}',
    r'\.wordmark small\{[^}]+\}',
    # menu-button (hamburger lines)
    r'\.menu-button\{[^}]+\}',
    r'\.menu-button i\{[^}]+\}',
    r'\.menu-button\.open[^}]+\}',
    # old menu dropdown
    r'\.menu\{[^}]+\}',
    r'\.menu\.open\{[^}]+\}',
    r'\.menu a,\.menu button\{[^}]+\}',
    r'\.menu \.home-link\{[^}]+\}',
    r'\.projects-toggle\{[^}]+\}',
    r'\.projects-toggle:after\{[^}]+\}',
    r'\.submenu\{[^}]+\}',
    r'\.submenu\.open\{[^}]+\}',
    r'\.submenu a\{[^}]+\}',
    # old nav active weight rule
    r"nav a\[href=\"about-us\.html\"\][^}]+\}",
    # old mobile overrides for header/menu
    r'\.header,\.header\.scrolled\{height:72px[^}]+\}\.menu\{[^}]*\}',
]

FONT_OLD = 'family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400;1,500;1,600&family=DM+Sans:wght@300;400;500;600;700&display=swap'
FONT_NEW = 'family=Allura&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400;1,500;1,600&family=DM+Sans:wght@300;400;500;600;700&display=swap'

# ── OLD HEADER HTML PATTERNS ──────────────────────────────────────────────────
# Matches the old <header …> … </header> <nav class="menu"…> … </nav> block
OLD_HEADER_RE = re.compile(
    r'<header class="header"[^>]*>.*?</header>\s*\n\s*<nav class="menu"[^>]*>.*?</nav>',
    re.DOTALL
)

# Also handles architectural-design.html where header spans multiple lines
OLD_HEADER_RE2 = re.compile(
    r'<header class="header"[^>]*>\s*\n.*?</header>\s*\n\s*<nav class="menu"[^>]*>.*?</nav>',
    re.DOTALL
)

# ── OLD SCRIPT BODY (nav JS only) ────────────────────────────────────────────
OLD_JS_RE = re.compile(
    r'const header=document\.querySelector\(\'\.header\'\),menu=document\.querySelector\(\'\.menu\'\).*?'
    r'addEventListener\(\'scroll\',\(\)=>header\.classList\.toggle\(\'scrolled\',scrollY>24\),\{passive:true\}\);',
    re.DOTALL
)

# ── OLD INLINE NAVBAR CSS (single-line pattern like about-us / contact-us) ───
# Remove .header{...} .header.scrolled{...} .wordmark{...} .wordmark small{...}
# .menu-button{...} .menu-button i{...} .menu-button.open ... .menu{...}
# These may appear as long single-line runs or multi-line blocks.

def strip_old_nav_css(css_block: str) -> str:
    """Remove old nav-related CSS rules from a <style> block."""
    rules_to_nuke = [
        r'\.header\s*\{[^}]*\}',
        r'\.header\.scrolled\s*\{[^}]*\}',
        r'\.wordmark\s*\{[^}]*\}',
        r'\.wordmark\s+small\s*\{[^}]*\}',
        r'\.menu-button\s*\{[^}]*\}',
        r'\.menu-button\s+i\s*\{[^}]*\}',
        r'\.menu-button\.open\s+i:first-child\s*\{[^}]*\}',
        r'\.menu-button\.open\s+i:nth-child\(2\)\s*\{[^}]*\}',
        r'\.menu-button\.open\s+i:last-child\s*\{[^}]*\}',
        # combined one-liner forms
        r'\.menu-button\.open i:first-child\{[^}]*\}\.menu-button\.open i:nth-child\(2\)\{[^}]*\}\.menu-button\.open i:last-child\{[^}]*\}',
        r'\.menu\s*\{[^}]*\}',
        r'\.menu\.open\s*\{[^}]*\}',
        r'\.menu\s+a,\.menu\s+button\s*\{[^}]*\}',
        r'\.menu\s+\.home-link\s*\{[^}]*\}',
        r'\.projects-toggle\s*\{[^}]*\}',
        r'\.projects-toggle:after\s*\{[^}]*\}',
        r'\.submenu\s*\{[^}]*\}',
        r'\.submenu\.open\s*\{[^}]*\}',
        r'\.submenu\s+a\s*\{[^}]*\}',
        r'nav\s+a\[href="about-us\.html"\][^}]*\}',
    ]
    for pat in rules_to_nuke:
        css_block = re.sub(pat, '', css_block)
    return css_block


def process_file(path: str, active_key: str):
    with open(path, encoding='utf-8') as f:
        html = f.read()

    # 1. Update Google Fonts link to include Allura
    html = html.replace(FONT_OLD, FONT_NEW)

    # 2. Strip any previous NEW NAVBAR CSS + old nav CSS from <style>...</style>
    def replace_style(m):
        inner = m.group(1)
        inner = re.sub(r'\s*/\* ===== NEW NAVBAR ===== \*/.*?/\* ===== END NEW NAVBAR ===== \*/', '', inner, flags=re.DOTALL)
        inner = re.sub(r'\.header,\.menu-panel\{[^}]+\}', '', inner)
        inner = strip_old_nav_css(inner)
        return f'<style>{inner.rstrip()}{NEW_NAV_CSS}\n  </style>'

    html = re.sub(r'<style>(.*?)</style>', replace_style, html, flags=re.DOTALL)

    # 3. Replace header+nav HTML block (supports both old and existing NEW NAVBAR markup)
    new_header = nav_html(active_key)
    replaced = re.sub(
        r'\s*<header class="header"[^>]*>.*?</header>\s*<nav class="(?:menu|menu-panel)"[^>]*>.*?</nav>',
        '\n' + new_header,
        html,
        count=1,
        flags=re.DOTALL
    )
    html = replaced

    # 4. Replace old nav JS in <script> block
    def replace_script(m):
        inner = m.group(1)
        inner = re.sub(
            r'\s*/\* ===== NEW NAVBAR JS ===== \*/.*?/\* ===== END NEW NAVBAR JS ===== \*/\s*(?:\}\);)?',
            '',
            inner,
            flags=re.DOTALL
        )
        inner = re.sub(
            r"\s*const header=document\.querySelector\('\.header'\).*?document\.querySelectorAll\('\.nav-dropdown'\)\.forEach\([^)]*\)\s*=>\s*\{.*?\}\);\s*",
            '\n',
            inner,
            flags=re.DOTALL
        )
        inner = re.sub(
            r"\s*menuButton\.addEventListener\(.*?projectsToggle\.setAttribute\('aria-expanded',open\);\s*\}\);\s*",
            '\n',
            inner,
            flags=re.DOTALL
        )
        inner = OLD_JS_RE.sub('', inner)
        inner = re.sub(r"addEventListener\('scroll',\(\)=>header\.classList\.toggle\('scrolled',scrollY>24\),\{passive:true\}\);", '', inner)
        inner = re.sub(r'const header=document\.querySelector\(\'\.header\'\)[^;]+;', '', inner)
        inner = re.sub(r'const menu=document\.querySelector\(\'\.menu\'\)[^;]+;', '', inner)
        inner = re.sub(r'const toggle=document\.querySelector\(\'\.menu-button\'\)[^;]+;', '', inner)
        inner = re.sub(r"toggle\.addEventListener\('click'[^;]+;", '', inner)
        inner = re.sub(r"const projectToggle=document\.querySelector\(\'\.projects-toggle\'\)[^;]+;", '', inner)
        inner = re.sub(r"const submenu=document\.querySelector\(\'\.submenu\'\)[^;]+;", '', inner)
        inner = re.sub(r"projectToggle\.addEventListener\('click'[^;]+;", '', inner)
        inner = re.sub(r"menu\.querySelectorAll\('a'\)[^;]+;", '', inner)
        return f'<script>{NEW_NAV_JS}\n{inner.lstrip()}</script>'

    html = re.sub(r'<script>(.*?)</script>', replace_script, html, flags=re.DOTALL)

    # 5. Update footer credit to Designed by Rahul More
    html = re.sub(
        r'Designed by\s*<a[^>]*kalashinfotech\.com[^>]*>\s*Kalash Infotech\s*</a>',
        'Designed by Rahul More',
        html,
        flags=re.IGNORECASE
    )

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'  DONE: {os.path.basename(path)}')


pages = [
    ('about-us.html',            'about'),
    ('architectural-design.html','projects'),
    ('bespoke-furnitures.html',  'projects'),
    ('contact-us.html',          'contact'),
    ('interior-design.html',     'projects'),
    ('modular-kitchen.html',     'projects'),
    ('news-events.html',         'news'),
    ('powai-project.html',       'projects'),
]

print('Injecting new navbar into all subpages...')
for filename, active in pages:
    path = os.path.join(BASE, filename)
    if os.path.exists(path):
        try:
            process_file(path, active)
        except Exception as e:
            print(f'  ERROR {filename}: {e}')
    else:
        print(f'  SKIP (not found): {filename}')

print('All done.')
