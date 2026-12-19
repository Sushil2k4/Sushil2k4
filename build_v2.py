# Generates the NEW svgs (nav pills, section headers, dividers, footer) in your purple/pink style.
# Your existing assets (hero, dhruba, ranked, cinevora, stack, contact, ask, linkedin, repos) are NOT touched.
F = "font-family=\"Inter,'Segoe UI','Helvetica Neue',Arial,sans-serif\""
M = "font-family=\"'JetBrains Mono','Fira Code',Consolas,monospace\""
BG, LINE, PINK, PURP = "#0b0a10", "#25203a", "#FF369D", "#AA56FF"
def w(n, s): open(f"assets/{n}.svg", "w", encoding="utf-8").write(s)

DEFS = f'''<defs>
<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{PINK}"/><stop offset="1" stop-color="{PURP}"/></linearGradient>
<radialGradient id="glow" cx="1" cy="0.5" r="0.7"><stop offset="0" stop-color="#7928E8" stop-opacity=".35"/><stop offset="1" stop-color="#7928E8" stop-opacity="0"/></radialGradient>
</defs>'''

# nav pills
for key, label in [("work","Work"),("stack","Stack"),("activity","Activity"),("contact","Contact")]:
    wd = 60 + len(label)*11
    w(f"nav-{key}", f'''<svg xmlns="http://www.w3.org/2000/svg" width="{wd}" height="44" viewBox="0 0 {wd} 44" role="img" aria-label="{label}">{DEFS}
<rect x="1" y="1" width="{wd-2}" height="42" rx="21" fill="{BG}" stroke="{LINE}"/>
<circle cx="22" cy="22" r="4" fill="{PINK}"><animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/></circle>
<text x="38" y="27" {F} font-size="15" font-weight="600" fill="#ECE6F5">{label}</text></svg>''')

# numbered section headers
for key, num, title, sub in [("work","01","Selected work","Things I built and shipped."),
                             ("stack","02","Stack","What I build with."),
                             ("activity","03","Activity","Shipping, day by day."),
                             ("contact","04","Contact","Open to internships and good conversations.")]:
    w(f"sec-{key}", f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="96" viewBox="0 0 1200 96" role="img" aria-label="{num} {title}. {sub}">{DEFS}
<rect width="1200" height="96" rx="14" fill="{BG}"/><rect width="1200" height="96" rx="14" fill="url(#glow)"/>
<rect x="0.5" y="0.5" width="1199" height="95" rx="14" fill="none" stroke="{LINE}"/>
<text x="40" y="56" {M} font-size="20" font-weight="700" fill="{PINK}">{num} /</text>
<text x="104" y="58" {F} font-size="38" font-weight="800" fill="#F7F3FF">{title}</text>
<text x="1160" y="56" text-anchor="end" {M} font-size="14" fill="#8F86A8">{sub}</text>
<rect x="40" y="76" width="60" height="3" rx="1.5" fill="url(#g)"><animate attributeName="width" values="60;220;60" dur="5s" repeatCount="indefinite"/></rect>
</svg>''')

# dividers
w("divider-glow", f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="28" viewBox="0 0 1200 28" role="presentation">
<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{PURP}" stop-opacity="0"/><stop offset=".5" stop-color="{PINK}"/><stop offset="1" stop-color="{PURP}" stop-opacity="0"/></linearGradient></defs>
<rect x="0" y="13" width="1200" height="2" fill="url(#l)" opacity=".6"/>
<path d="M0 -8 L4 0 L0 8 L-4 0Z" fill="#fff" transform="translate(0,14)"><animateTransform attributeName="transform" type="translate" values="0,14;1200,14" dur="5s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" dur="5s" repeatCount="indefinite"/></path>
</svg>''')
dots = "".join(f'<circle cx="{40+i*30}" cy="12" r="3" fill="{PINK if i%3==0 else PURP}"><animate attributeName="opacity" values=".15;1;.15" dur="2.4s" begin="{i*0.08:.2f}s" repeatCount="indefinite"/></circle>' for i in range(39))
w("divider-dots", f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24" role="presentation">{dots}</svg>')

# footer
w("footer", f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="220" viewBox="0 0 1200 220" role="img" aria-label="Thanks for stopping by. Sushil Kumar Mishra.">{DEFS}
<rect width="1200" height="220" rx="14" fill="{BG}"/>
<path d="M0 120 C 200 60, 400 180, 600 120 S 1000 60, 1200 120 V220 H0Z" fill="url(#g)" opacity=".18"><animate attributeName="d" dur="8s" repeatCount="indefinite" values="M0 120 C 200 60, 400 180, 600 120 S 1000 60, 1200 120 V220 H0Z;M0 120 C 200 180, 400 60, 600 120 S 1000 180, 1200 120 V220 H0Z;M0 120 C 200 60, 400 180, 600 120 S 1000 60, 1200 120 V220 H0Z"/></path>
<path d="M0 140 C 250 90, 450 190, 700 140 S 1050 100, 1200 140 V220 H0Z" fill="{PURP}" opacity=".12"><animate attributeName="d" dur="11s" repeatCount="indefinite" values="M0 140 C 250 90, 450 190, 700 140 S 1050 100, 1200 140 V220 H0Z;M0 140 C 250 190, 450 90, 700 140 S 1050 180, 1200 140 V220 H0Z;M0 140 C 250 90, 450 190, 700 140 S 1050 100, 1200 140 V220 H0Z"/></path>
<text x="600" y="78" text-anchor="middle" {F} font-size="36" font-weight="800" fill="#F7F3FF">Thanks for stopping by.</text>
<text x="600" y="112" text-anchor="middle" {M} font-size="15" fill="#8F86A8">SUSHIL KUMAR MISHRA  /  CHENNAI  /  CLASS OF 2027</text>
</svg>''')
print("ok")
