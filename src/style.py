"""Design of the app: CSS, colors and small HTML components."""
import html

import streamlit as st

# chart colors (validated colorblind-safe palette)
BLUE = "#257de0"
ORANGE = "#f47230"
AQUA = "#00b894"
NAVY = "#14213d"
MUTED = "#64748b"
CATEGORICAL = [BLUE, ORANGE, AQUA]

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], .stMarkdown, .stButton button, .stTextInput input { font-family: 'Inter', sans-serif; }
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1250px; }
h1, h2, h3 { letter-spacing: -0.02em; color: #14213d; }

/* sidebar */
section[data-testid="stSidebar"] { background: linear-gradient(180deg, #14213d 0%, #1d2d50 100%); }
section[data-testid="stSidebar"] * { color: #e8edf5 !important; }
section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"] { border-radius: 10px; margin: 2px 0; }
section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"]:hover { background: rgba(255,255,255,0.08); }
section[data-testid="stSidebar"] a[aria-current="page"] { background: rgba(244,114,48,0.22) !important; }
.sb-brand { display:flex; align-items:center; gap:.6rem; padding:.3rem 0 1rem 0; }
.sb-logo { width:40px; height:40px; border-radius:12px; background:#f47230; display:flex; align-items:center;
           justify-content:center; font-size:22px; box-shadow:0 6px 16px rgba(244,114,48,.35); }
.sb-title { font-weight:800; font-size:1.05rem; line-height:1.1; }
.sb-sub { font-size:.75rem; opacity:.7; }
.sb-foot { font-size:.75rem; opacity:.65; margin-top:1rem; line-height:1.5; }

/* hero */
.hero { position:relative; overflow:hidden; border-radius:22px; padding:2.4rem 2.6rem; color:#fff;
        background: radial-gradient(circle at 85% 20%, rgba(244,114,48,.55) 0%, rgba(244,114,48,0) 45%),
                    linear-gradient(135deg, #14213d 0%, #233a6b 60%, #257de0 130%);
        box-shadow: 0 18px 40px rgba(20,33,61,.25); margin-bottom: 1.6rem; }
.hero h1 { color:#fff; font-size:2.35rem; font-weight:800; margin:0 0 .4rem 0; }
.hero p { font-size:1.05rem; opacity:.88; max-width:720px; margin:0; }
.hero .eyebrow { display:inline-block; font-size:.72rem; font-weight:700; letter-spacing:.12em; text-transform:uppercase;
                 background:rgba(255,255,255,.14); padding:.3rem .7rem; border-radius:999px; margin-bottom:.9rem; }
.hero .car { position:absolute; right:2.2rem; bottom:.6rem; font-size:6.5rem; opacity:.18; transform:scaleX(-1); }

/* page header */
.page-head { margin: .2rem 0 1.4rem 0; }
.page-head .icon { display:inline-flex; width:46px; height:46px; border-radius:14px; align-items:center; justify-content:center;
                   font-size:24px; background:#fff; box-shadow:0 4px 14px rgba(20,33,61,.08); margin-right:.8rem; vertical-align:middle; }
.page-head .title { font-size:2rem; font-weight:800; vertical-align:middle; color:#14213d; letter-spacing:-0.02em; }
div[data-testid="stPlotlyChart"] { background:#fff; border:1px solid #e6ebf2; border-radius:16px; padding:.4rem .5rem; box-shadow:0 4px 16px rgba(20,33,61,.05); }
.page-head p { color:#64748b; margin:.6rem 0 0 0; font-size:1rem; }

/* cards */
.card { background:#fff; border-radius:18px; padding:1.3rem 1.4rem; border:1px solid #e6ebf2; min-height:240px;
        box-shadow:0 6px 22px rgba(20,33,61,.06); transition: transform .15s ease, box-shadow .15s ease; }
.card:hover { transform: translateY(-3px); box-shadow:0 12px 28px rgba(20,33,61,.12); }
[data-testid="stPageLink"] a { font-weight:600; color:#f47230 !important; }
[data-testid="stLogo"] { height: 3rem !important; max-width: 15rem; }
header[data-testid="stHeader"] { background: transparent; }
.card h3 { font-size:1.08rem; margin:.5rem 0 .35rem 0; font-weight:700; }
.card p { color:#64748b; font-size:.92rem; margin:0; line-height:1.5; }
.card .ic { width:42px; height:42px; border-radius:12px; display:flex; align-items:center; justify-content:center; font-size:21px; }
.ic-blue { background:#e8f1fc; } .ic-orange { background:#fdeee6; } .ic-aqua { background:#e0f7f1; } .ic-navy { background:#e8ebf2; }

/* KPI */
.kpi { background:#fff; border-radius:16px; padding:1rem 1.15rem; border:1px solid #e6ebf2; box-shadow:0 4px 16px rgba(20,33,61,.05); }
.kpi .lbl { color:#64748b; font-size:.78rem; font-weight:600; text-transform:uppercase; letter-spacing:.06em; }
.kpi .val { color:#14213d; font-size:1.65rem; font-weight:800; margin-top:.15rem; white-space:nowrap; }
.kpi .sub { color:#94a3b8; font-size:.78rem; margin-top:.1rem; }
.kpi.accent { border-top:4px solid #f47230; }

/* chips, steps, badges */
.chip { display:inline-block; background:#eef3fb; color:#1d4f91; border-radius:999px; padding:.18rem .62rem; font-size:.78rem;
        font-weight:600; margin:.15rem .2rem .15rem 0; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
.step { display:flex; gap:.9rem; align-items:flex-start; margin:.2rem 0 .9rem 0; }
.step .num { flex:0 0 32px; height:32px; border-radius:50%; background:#14213d; color:#fff; display:flex; align-items:center;
             justify-content:center; font-weight:700; font-size:.9rem; }
.step b { color:#14213d; } .step span { color:#64748b; font-size:.92rem; }
.badge { display:inline-block; padding:.2rem .6rem; border-radius:999px; font-size:.75rem; font-weight:700; }
.badge-ok { background:#e0f7f1; color:#006b56; } .badge-warn { background:#fff4e0; color:#8a5a00; }
.section-title { font-size:1.2rem; font-weight:800; color:#14213d; margin:1.6rem 0 .8rem 0; }

/* native widgets */
div.stButton > button, div.stDownloadButton > button, a[data-testid="stBaseLinkButton-primary"], a[data-testid="stBaseLinkButton-secondary"] {
    border-radius:12px; font-weight:600; padding:.55rem 1.1rem; }
div[data-testid="stMetric"] { background:#fff; border:1px solid #e6ebf2; border-radius:16px; padding:.9rem 1.1rem; }
div[data-testid="stExpander"] { background:#fff; border-radius:14px; }
div[data-testid="stTabs"] button[role="tab"] p { font-weight:600; }
@media (max-width: 640px) { .card { min-height: 0; } .hero { padding: 1.6rem 1.4rem; } .hero h1 { font-size: 1.8rem; } .hero .car { display:none; } }
.footer { text-align:center; color:#94a3b8; font-size:.8rem; margin-top:3rem; }
</style>
"""


def apply_style():
    st.markdown(CSS, unsafe_allow_html=True)


def esc(text):
    return html.escape(str(text))


def hero(eyebrow, title, text):
    st.markdown(f"""<div class="hero"><div class="eyebrow">{esc(eyebrow)}</div>
        <h1>{esc(title)}</h1><p>{esc(text)}</p><div class="car">🚗</div></div>""", unsafe_allow_html=True)


def page_header(icon, title, text):
    st.markdown(f"""<div class="page-head"><span class="icon">{icon}</span><span class="title">{esc(title)}</span>
        <p>{esc(text)}</p></div>""", unsafe_allow_html=True)


def card(icon, title, text, color="blue"):
    st.markdown(f"""<div class="card"><div class="ic ic-{color}">{icon}</div>
        <h3>{esc(title)}</h3><p>{esc(text)}</p></div>""", unsafe_allow_html=True)


def kpi(label, value, sub="", accent=False):
    st.markdown(f"""<div class="kpi{' accent' if accent else ''}"><div class="lbl">{esc(label)}</div>
        <div class="val">{esc(value)}</div><div class="sub">{esc(sub)}</div></div>""", unsafe_allow_html=True)


def chips(items):
    st.markdown("".join(f'<span class="chip">{esc(i)}</span>' for i in items), unsafe_allow_html=True)


def step(num, title, text):
    st.markdown(f"""<div class="step"><div class="num">{num}</div><div><b>{esc(title)}</b><br>
        <span>{esc(text)}</span></div></div>""", unsafe_allow_html=True)


def section(title):
    st.markdown(f'<div class="section-title">{esc(title)}</div>', unsafe_allow_html=True)


def footer():
    st.markdown('<div class="footer">Data Collection exam project · Web scraping with Selenium & Web Scraper · '
                'SQLite · Streamlit</div>', unsafe_allow_html=True)


def fcfa(value):
    """5500000 -> '5.5 M FCFA'"""
    if value is None or value != value:
        return "–"
    if value >= 1_000_000_000:
        return f"{value / 1_000_000_000:.1f} B FCFA"
    if value >= 1_000_000:
        return f"{value / 1_000_000:.1f} M FCFA"
    return f"{value:,.0f} FCFA".replace(",", " ")


def number(value):
    if value is None or value != value:
        return "–"
    return f"{value:,.0f}".replace(",", " ")
