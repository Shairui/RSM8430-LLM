import streamlit as st
import pandas as pd
import streamlit.components.v1 as components
import textwrap

# -----------------------------
# Page setup
# -----------------------------
st.set_page_config(
    page_title="Xuezhu (Sherry) Liu | Interactive Resume",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# Color scheme (from your palette image)
# -----------------------------
PALLADIAN = "#EEE9DF"
OATMEAL = "#C9C1B1"
BLUE_FANTASTIC = "#2C3B4D"
ABYSSAL = "#1B2632"
BURNING_FLAME = "#FFB162"
TRUFFLE = "#A35139"
WHITE = "#FFFFFF"

# -----------------------------
# Global CSS
# -----------------------------
GLOBAL_CSS = f"""
<style>
[data-testid="stAppViewContainer"] {{
    background: {PALLADIAN};
}}
[data-testid="stHeader"] {{
    background: rgba(0,0,0,0);
}}
.block-container {{
    padding-top: 1.15rem;
    padding-bottom: 1.15rem;
}}
section[data-testid="stSidebar"] {{
    background: {WHITE};
    border-right: 1px solid {OATMEAL};
}}
h1, h2, h3 {{
    color: {BLUE_FANTASTIC};
    letter-spacing: -0.02em;
}}
.section-title {{
    font-size: 1.35rem;
    font-weight: 850;
    margin: 0.2rem 0 0.6rem 0;
    color: {BLUE_FANTASTIC};
}}

/* Cards */
.card {{
    border: 1px solid {OATMEAL};
    border-radius: 16px;
    padding: 16px 18px;
    background: {WHITE};
    box-shadow: 0 1px 0 rgba(0,0,0,0.03);
    margin-bottom: 12px;
}}
.card-title {{
    font-size: 0.80rem;
    color: {BLUE_FANTASTIC};
    opacity: 0.75;
    margin-bottom: 6px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}}
.card-value {{
    font-size: 1.42rem;
    font-weight: 780;
    color: {ABYSSAL};
    line-height: 1.15;
    margin: 0;
}}
.card-sub {{
    font-size: 0.95rem;
    color: {ABYSSAL};
    margin-top: 10px;
    line-height: 1.35;
}}

/* Chips */
.chip {{
    display: inline-block;
    border: 1px solid {OATMEAL};
    border-radius: 999px;
    padding: 6px 10px;
    margin: 6px 6px 0 0;
    font-size: 0.92rem;
    color: {ABYSSAL};
    background: {WHITE};
    white-space: nowrap;
}}
.chip-soft {{
    background: {PALLADIAN};
}}
.chip-accent {{
    border-color: {BURNING_FLAME};
    box-shadow: 0 0 0 2px rgba(255,177,98,0.15) inset;
}}
</style>
"""


st.markdown(textwrap.dedent(GLOBAL_CSS), unsafe_allow_html=True)

# -----------------------------
# Data
# -----------------------------
PROFILE = {
    "name": "Xuezhu (Sherry) Liu",
    "title": "Rotman MMA (STEM) | Finance Analytics | Capital Markets",
    "location": "Toronto, ON",
    "phone": "(226)-868-6276",
    "email": "lxzml1202@outlook.com",
    "linkedin": "www.linkedin.com/in/xuezhu-sherry-liu",
    "summary": (
        "Three years of Capital Markets experience with knowledge of trading systems, workflows, and operational controls. "
        "Strong accounting foundation and comfortable with fast-paced deadlines. "
        "Passed CFA Level I and FRM Part I."
    )}

TECH_SKILLS_10 = [
    "Python", "VBA", "SQL", "R", "MATLAB",
    "Power BI", "Excel", "SQL Server", "Bloomberg", "Streamlit"
]

SOFT_SKILLS_10 = [
    "Stakeholder communication",
    "Cross-team collaboration",
    "Attention to detail",
    "Working under pressure",
    "Ownership and reliability",
    "Process improvement",
    "Problem solving",
    "Analytical thinking",
    "Quality control mindset",
    "Training and support"
]

SKILLS = pd.DataFrame([
    {"Skill": "Excel", "Category": "Tech", "Level": 28},
    {"Skill": "VBA", "Category": "Tech", "Level": 27},
    {"Skill": "SQL", "Category": "Tech", "Level": 25},
    {"Skill": "Python", "Category": "Tech", "Level": 24},
    {"Skill": "Power BI", "Category": "Tech", "Level": 23},
    {"Skill": "Power Query", "Category": "Tech", "Level": 21},
    {"Skill": "SQL Server", "Category": "Tech", "Level": 20},
    {"Skill": "Streamlit", "Category": "Tech", "Level": 20},
    {"Skill": "Bloomberg", "Category": "Tech", "Level": 18},
    {"Skill": "GitHub", "Category": "Tech", "Level": 18},
    {"Skill": "R", "Category": "Tech", "Level": 16},
    {"Skill": "Jira", "Category": "Tech", "Level": 15},
    {"Skill": "MATLAB", "Category": "Tech", "Level": 14},
])

WORK = pd.DataFrame([
    {
        "Company": "RBC Capital Markets (Global Equities)",
        "Role": "Product Control Manager",
        "Location": "Toronto, ON",
        "Start": "2023-12",
        "End": "2025-06",
        "Impact": (
            "Managed Front Office requests to deliver Index Arbitrage and GELP P&L. "
            "Improved dividend and TEB entry workflow efficiency. "
            "Validated corporate actions and adjusted ACB. "
            "Automated trade reconciliations, reduced processing time about 70%."
        ),
        "Tags": "P&L, Controls, Automation"
    },
    {
        "Company": "RBC Capital Markets (Investor Services)",
        "Role": "Product Control Analyst",
        "Location": "Toronto, ON",
        "Start": "2022-04",
        "End": "2023-12",
        "Impact": (
            "Automated accrual, variance analysis, and reconciliation processes with VBA, reduced over 67% monthly workflow. "
            "Partnered with Front Office and Controls teams to deliver Core-Fees reporting. "
            "Supported system upgrades through Front Office testing and process validation."
        ),
        "Tags": "Reporting, VBA, Testing"
    },
    {
        "Company": "Assa Abloy Investment Company Limited",
        "Role": "FP&A Associate",
        "Location": "Shanghai, China",
        "Start": "2021-05",
        "End": "2021-12",
        "Impact": (
            "Automated SG&A analysis and data maintenance with VBA, saved 5 to 6 hours during month-end closing. "
            "Built Power BI dashboards for SG&A cost drivers and trends."
        ),
        "Tags": "FP&A, Power BI, VBA"
    },
    {
        "Company": "Henkel",
        "Role": "Sales Strategy Analyst",
        "Location": "Mississauga, ON",
        "Start": "2020-01",
        "End": "2020-04",
        "Impact": (
            "Conducted P&L, ROI, and customer profitability analysis. "
            "Identified risks and opportunities for the sales team."
        ),
        "Tags": "P&L, ROI, Analysis"
    },
    {
        "Company": "Manulife Financial",
        "Role": "BI Data Visualization Analyst",
        "Location": "Kitchener, ON",
        "Start": "2019-05",
        "End": "2019-08",
        "Impact": (
            "Built Power BI dashboards to monitor KPIs. "
            "Used SQL-based data mining to find risks and root causes."
        ),
        "Tags": "Power BI, SQL, KPIs"
    },
    {
        "Company": "University of Waterloo",
        "Role": "CS 116 Instructional Support Assistant",
        "Location": "Waterloo, ON",
        "Start": "2018-09",
        "End": "2018-12",
        "Impact": (
            "Developed marking schemes and automated tests. "
            "Updated course website programming in Python and HTML. "
            "Taught tutorials and office hours."
        ),
        "Tags": "Teaching, Python"
    },
])

EDU = pd.DataFrame([
    {
        "School": "University of Toronto, Rotman School of Management",
        "Program": "Master of Management Analytics (STEM)",
        "Dates": "Aug 2025 to Jun 2026",
        "Notes": "Entrance Scholarship (2025)."
    },
    {
        "School": "University of Waterloo",
        "Program": "Bachelor of Mathematics (FARM, Statistics Minor, Co-op)",
        "Dates": "Sep 2017 to Apr 2022",
        "Notes": "President's Scholarship of Distinction; President's International Experience Award."
    },
])

PROJECTS = pd.DataFrame([
    {"Project": "SummerStay AI Recommender (Streamlit)", "Type": "Product + ML", "Tools": "Streamlit, recommender, LLM", "What": "Built a recommender app and interactive UI."},
    {"Project": "eBay Auction Classifier", "Type": "ML", "Tools": "EDA, KNN, Decision Trees", "What": "Built a classifier and report with visuals."},
    {"Project": "Valuation of Cedar Fair", "Type": "Finance", "Tools": "Excel modeling, sensitivity, ratios", "What": "Built a valuation model and compared metrics."},
])

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.markdown("## Filters")

focus = st.sidebar.selectbox(
    "Focus view",
    ["All", "Finance + Product Control", "Analytics + Engineering"]
)

min_skill = st.sidebar.slider(
    "Minimum skill level",
    min_value=0,
    max_value=30,
    value=10
)

show_contact = st.sidebar.checkbox("Show contact", value=True)
show_summary = st.sidebar.checkbox("Show summary", value=True)
show_details = st.sidebar.checkbox("Show detailed bullets", value=True)

st.sidebar.divider()
section = st.sidebar.radio(
    "Go to",
    ["Overview", "Experience Timeline", "Work Experience", "Skills", "Education", "Projects"]
)

# -----------------------------
# Filters
# -----------------------------
def filter_work(df: pd.DataFrame, focus_choice: str) -> pd.DataFrame:
    if focus_choice == "Finance + Product Control":
        keep = df["Company"].str.contains("RBC|Henkel|Assa", case=False, regex=True)
        return df[keep].copy()
    if focus_choice == "Analytics + Engineering":
        keep = df["Tags"].str.contains("SQL|Power BI|Python|Automation|Teaching|Testing", case=False, regex=True)
        return df[keep].copy()
    return df.copy()

WORK_VIEW = filter_work(WORK, focus)

# -----------------------------
# Helpers
# -----------------------------
def card(title: str, value: str, sub: str = ""):
    sub_html = f"<div class='card-sub'>{sub}</div>" if sub else ""
    html = f"""
<div class="card">
  <div class="card-title">{title}</div>
  <div class="card-value">{value}</div>
  {sub_html}
</div>
"""
    st.markdown(textwrap.dedent(html), unsafe_allow_html=True)

# -----------------------------
# Header HERO (fixed forever: dedent)
# -----------------------------
def render_hero(profile: dict, show_contact_flag: bool, show_summary_flag: bool):
    certs_line = ", ".join(profile.get("certs", []))

    contact_html = ""
    if show_contact_flag:
        contact_html = f"""
<div style="margin-top:10px;">
  <div style="font-size:0.78rem; text-transform:uppercase; letter-spacing:0.08em; color:{BLUE_FANTASTIC}; opacity:0.75; margin-bottom:6px;">
    <span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:{BURNING_FLAME};margin-right:8px;box-shadow:0 0 0 3px rgba(255,177,98,0.18);"></span>
    Contact
  </div>
  <div style="color:{ABYSSAL}; font-size:0.96rem; line-height:1.35;">
    <div><b>Phone:</b> {profile['phone']}</div>
    <div><b>Email:</b> {profile['email']}</div>
    <div><b>LinkedIn:</b> {profile['linkedin']}</div>
 

"""

    summary_html = ""
    if show_summary_flag:
        summary_html = f"""
<div style="color:{ABYSSAL}; font-size:0.98rem; line-height:1.4; margin-top:8px;">
  {profile['summary']}
</div>
"""

    hero_html = f"""
<div style="border:1px solid {OATMEAL}; border-radius:18px; padding:18px 20px; background:{WHITE};
            box-shadow:0 2px 0 rgba(0,0,0,0.03); margin-bottom:12px;">
  <div style="font-size:2.05rem; font-weight:850; color:{ABYSSAL}; letter-spacing:-0.03em; line-height:1.1;">
    {profile['name']}
  </div>
  <div style="font-size:1.05rem; font-weight:650; color:{BLUE_FANTASTIC}; margin-top:8px; margin-bottom:6px;">
    {profile['title']}
  </div>
  <div style="color:{BLUE_FANTASTIC}; opacity:0.75; font-size:0.95rem;">
    {profile['location']}
  </div>

  <div style="height:1px; background:{OATMEAL}; margin:14px 0;"></div>

  <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px;">
    <div>
      <div style="font-size:0.78rem; text-transform:uppercase; letter-spacing:0.08em; color:{BLUE_FANTASTIC}; opacity:0.75; margin-bottom:6px;">
        <span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:{BURNING_FLAME};margin-right:8px;box-shadow:0 0 0 3px rgba(255,177,98,0.18);"></span>
        Profile
      </div>
      <div style="color:{ABYSSAL}; font-size:0.96rem; line-height:1.35;">
        <b>Certifications:</b> {certs_line}
      </div>
      {summary_html}

      {contact_html}


</div>
"""
    st.markdown(textwrap.dedent(hero_html), unsafe_allow_html=True)

render_hero(PROFILE, show_contact, show_summary)

# -----------------------------
# Sections
# -----------------------------
if section == "Overview":
    st.markdown("<div class='section-title'>Overview</div>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        card("Domain", "Capital Markets", "Product Control, reporting, controls")
    with c2:
        card("Strength", "P&L + Controls + Automation", "Reconciliation, variance analysis, workflow improvement")
    with c3:
        card("School", "Rotman MMA", "Applied analytics and finance")

    st.markdown("### Quick highlights")
    st.write("- Product Control experience in Global Equities and Investor Services.")
    st.write("- Automation with VBA and Python to reduce manual work.")
    st.write("- Reporting mindset, variance analysis, and reconciliation discipline.")

elif section == "Skills":
    st.markdown("<div class='section-title'>Skills</div>", unsafe_allow_html=True)

    left, right = st.columns(2)
    with left:
        st.markdown("### Tech skills (10)")
        chips = "".join([f"<span class='chip chip-accent'>{s}</span>" for s in TECH_SKILLS_10])
        st.markdown(textwrap.dedent(chips), unsafe_allow_html=True)

    with right:
        st.markdown("### Soft skills (10)")
        chips = "".join([f"<span class='chip chip-soft'>{s}</span>" for s in SOFT_SKILLS_10])
        st.markdown(textwrap.dedent(chips), unsafe_allow_html=True)

    st.markdown("### Skill table (filtered)")
    view = SKILLS[SKILLS["Level"] >= min_skill].copy().sort_values("Level", ascending=False)
    st.dataframe(view, use_container_width=True)

    st.markdown("### Skill chart (filtered)")
    if len(view) == 0:
        st.warning("No skills match the filter. Lower the minimum skill level.")
    else:
        st.bar_chart(view.set_index("Skill")["Level"])

elif section == "Work Experience":
    st.markdown("<div class='section-title'>Work Experience</div>", unsafe_allow_html=True)

    st.markdown("### Work history table")
    show_cols = ["Company", "Role", "Location", "Start", "End", "Tags"]
    st.dataframe(WORK_VIEW[show_cols], use_container_width=True)

    if show_details:
        st.markdown("### Details (cards)")
        for _, row in WORK_VIEW.iterrows():
            detail_html = f"""
<div class="card">
  <div style="font-weight:850; font-size:1.05rem; color:{ABYSSAL};">
    {row['Role']} <span style="color:{BLUE_FANTASTIC}; opacity:0.75; font-weight:650;">| {row['Company']}</span>
  </div>
  <div style="color:{BLUE_FANTASTIC}; opacity:0.75; font-size:0.92rem; margin-top:4px;">
    {row['Location']} | {row['Start']} to {row['End']}
  </div>
  <div style="margin-top:10px; color:{ABYSSAL}; line-height:1.35;">
    {row['Impact']}
  </div>
</div>
"""
            st.markdown(textwrap.dedent(detail_html), unsafe_allow_html=True)

elif section == "Education":
    st.markdown("<div class='section-title'>Education</div>", unsafe_allow_html=True)
    st.dataframe(EDU, use_container_width=True)

elif section == "Projects":
    st.markdown("<div class='section-title'>Projects</div>", unsafe_allow_html=True)
    st.dataframe(PROJECTS, use_container_width=True)

    st.markdown("### Project cards")
    for _, p in PROJECTS.iterrows():
        proj_html = f"""
<div class="card">
  <div style="font-weight:850; font-size:1.05rem; color:{ABYSSAL};">
    {p['Project']} <span style="color:{BLUE_FANTASTIC}; opacity:0.75; font-weight:650;">[{p['Type']}]</span>
  </div>
  <div style="color:{BLUE_FANTASTIC}; opacity:0.75; font-size:0.92rem; margin-top:6px;">
    Tools: {p['Tools']}
  </div>
  <div style="margin-top:10px; color:{ABYSSAL}; line-height:1.35;">
    {p['What']}
  </div>
</div>
"""
        st.markdown(textwrap.dedent(proj_html), unsafe_allow_html=True)

elif section == "Experience Timeline":
    st.markdown("<div class='section-title'>Experience Timeline</div>", unsafe_allow_html=True)

    temp = WORK_VIEW.copy()
    temp["StartYear"] = temp["Start"].str.slice(0, 4).astype(int)
    temp = temp.sort_values("StartYear").reset_index(drop=True)

    st.markdown("### Timeline table")
    st.dataframe(
        temp[["StartYear", "Role", "Company"]].rename(columns={"StartYear": "Year"}),
        use_container_width=True
    )

    items = []
    for _, r in temp.iterrows():
        items.append(f"""
<div class="timeline-item">
  <div class="tl-title">{r['Role']}</div>
  <div class="tl-meta">{r['Company']} | {r['Location']}</div>
  <div class="tl-meta">{r['Start']} to {r['End']}</div>
  <div class="tl-desc">{r['Impact']}</div>
</div>
""")

    timeline_inner = f"""
<style>
  .wrap {{
    border: 1px solid {OATMEAL};
    border-radius: 16px;
    background: {WHITE};
    padding: 18px;
  }}
  .timeline-item {{
    position: relative;
    padding-left: 28px;
    margin: 0 0 18px 0;
  }}
  .timeline-item:before {{
    content: "";
    position: absolute;
    left: 9px;
    top: 2px;
    width: 11px;
    height: 11px;
    background: {BURNING_FLAME};
    border-radius: 50%;
    box-shadow: 0 0 0 3px rgba(255,177,98,0.18);
  }}
  .timeline-item:after {{
    content: "";
    position: absolute;
    left: 14px;
    top: 18px;
    width: 2px;
    height: calc(100% + 6px);
    background: {OATMEAL};
  }}
  .timeline-item:last-child:after {{
    display: none;
  }}
  .tl-title {{
    font-weight: 820;
    color: {ABYSSAL};
    font-size: 1.03rem;
    line-height: 1.25;
    margin: 0;
  }}
  .tl-meta {{
    color: {BLUE_FANTASTIC};
    opacity: 0.75;
    font-size: 0.92rem;
    margin-top: 4px;
  }}
  .tl-desc {{
    color: {ABYSSAL};
    font-size: 0.95rem;
    margin-top: 8px;
    line-height: 1.35;
  }}
</style>

<div class="wrap">
  {''.join(items)}
</div>
"""

    st.markdown("### Timeline (visual)")
    components.html(textwrap.dedent(timeline_inner), height=700, scrolling=True)

# -----------------------------
# Footer
# -----------------------------
st.divider()
st.caption("Built with Streamlit. Resume content is based on the uploaded PDF.")