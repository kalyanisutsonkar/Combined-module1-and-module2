"""Module 1 overview and launch page."""

from urllib.parse import quote

from components.helpers import render_html


def render():
    launch_href = f'?nav={quote("An Evolving Initiative", safe="")}&amp;launch=1'
    render_html(f"""
    <style>
      .module1-page {{ max-width:1120px; margin:0 auto; padding:20px 18px 30px; color:#17352f; }}
      .module1-hero {{ padding:clamp(28px,5vw,58px); border:1px solid #dcebe2; border-radius:22px; background:linear-gradient(120deg,#f3faf5,#e4f2ec); box-shadow:0 8px 24px rgba(10,70,51,.07); }}
      .module1-eyebrow {{ color:#16734c; font-size:.78rem; font-weight:800; letter-spacing:.08em; text-transform:uppercase; }}
      .module1-hero h1 {{ margin:12px 0 !important; color:#123b2d !important; font-size:clamp(30px,4vw,48px) !important; line-height:1.1 !important; }}
      .module1-hero p {{ max-width:760px; color:#40584c; font-size:1.04rem; line-height:1.7; }}
      .module1-launch {{ display:inline-block; margin-top:14px; padding:12px 20px; border-radius:10px; background:#087443; color:white !important; font-weight:750; text-decoration:none !important; }}
      .module1-launch:hover {{ background:#065b35; }}
      .module1-details {{ margin-top:18px; padding:24px 28px; border:1px solid #e4e9e5; border-radius:18px; background:white; line-height:1.7; }}
      .module1-details h2 {{ color:#174b38 !important; font-size:1.15rem !important; }}
    </style>
    <main class="module1-page">
      <section class="module1-hero">
        <div class="module1-eyebrow">CRISP · Module 1</div>
        <h1>Human Health Risk Assessment</h1>
        <p>Assess potential non-carcinogenic and carcinogenic risks from site investigation data using configured exposure pathways, contaminant concentrations, and scientific reference values.</p>
        <a class="module1-launch" href="{launch_href}">Open Module 1 →</a>
      </section>
      <section class="module1-details">
        <h2>What Module 1 provides</h2>
        <p>Configure a site and its exposure scenario, calculate Hazard Quotients (HQ), Hazard Indices (HI), and incremental Lifetime Carcinogenic Risk (CR), and review deterministic or uncertainty-based results with a downloadable report.</p>
        <p>Results support screening and professional review. They depend on supplied data, selected exposure assumptions, and model limitations.</p>
      </section>
    </main>
    """)
