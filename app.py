"""
Streamlit Web UI for the GenAI RAID Log & Risk Analyzer.

Run with:
    streamlit run app.py
"""

import io
import json
import os

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="GenAI RAID Analyzer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .main { background-color: #0F1117; }

    .block-container { padding-top: 2rem; padding-bottom: 2rem; }

    .hero-title {
        font-size: 2.6rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.2rem;
    }
    .hero-sub {
        font-size: 1rem;
        color: #9CA3AF;
        margin-bottom: 2rem;
    }

    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin: 2px;
    }
    .badge-risk       { background: #FFCDD2; color: #B71C1C; }
    .badge-assumption { background: #FFF9C4; color: #F57F17; }
    .badge-issue      { background: #FFCCBC; color: #BF360C; }
    .badge-dependency { background: #B3E5FC; color: #01579B; }

    .badge-high   { background: #EF5350; color: white; }
    .badge-medium { background: #FFA726; color: white; }
    .badge-low    { background: #66BB6A; color: white; }

    .stTextArea textarea {
        background-color: #1E2130;
        color: #E5E7EB;
        border: 1px solid #374151;
        border-radius: 8px;
        font-family: 'Inter', sans-serif;
    }

    .metric-card {
        background: linear-gradient(135deg, #1E2130, #252836);
        border: 1px solid #374151;
        border-radius: 12px;
        padding: 1.2rem;
        text-align: center;
    }
    .metric-number { font-size: 2rem; font-weight: 700; }
    .metric-label  { font-size: 0.8rem; color: #9CA3AF; margin-top: 4px; }

    .summary-box {
        background: linear-gradient(135deg, #1a1f3a, #1e2642);
        border: 1px solid #3B4A7C;
        border-left: 4px solid #667eea;
        border-radius: 8px;
        padding: 1.2rem 1.5rem;
        color: #CBD5E1;
        font-style: italic;
        margin-bottom: 1.5rem;
    }

    div[data-testid="stExpander"] {
        background: #1E2130;
        border: 1px solid #374151;
        border-radius: 10px;
        margin-bottom: 0.6rem;
    }
</style>
""", unsafe_allow_html=True)


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Configuration")

    provider = st.selectbox(
        "AI Provider",
        options=["openai", "gemini"],
        format_func=lambda x: "🤖 OpenAI (GPT)" if x == "openai" else "✨ Google Gemini",
    )

    if provider == "openai":
        model = st.selectbox("Model", ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"])
        api_key_env = "OPENAI_API_KEY"
    else:
        model = st.selectbox("Model", ["gemini-1.5-flash", "gemini-1.5-pro"])
        api_key_env = "GOOGLE_API_KEY"

    api_key_input = st.text_input(
        f"API Key (optional — overrides .env)",
        type="password",
        placeholder=f"Paste {api_key_env} here...",
    )
    if api_key_input:
        os.environ[api_key_env] = api_key_input

    project_name = st.text_input("Project Name", value="My Project", placeholder="e.g. Project Alpha")

    generate_summary = st.toggle("Generate Executive Summary", value=True)

    st.markdown("---")
    st.markdown("### 📖 About")
    st.markdown(
        "Paste meeting notes → AI extracts **Risks, Assumptions, Issues & Dependencies** "
        "→ Download as **Excel or CSV**."
    )
    st.markdown("Built with **LangChain**, **Streamlit**, and **openpyxl**.")


# ── Main ──────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">🔍 GenAI RAID Log Analyzer</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-sub">Paste meeting notes or project updates — AI auto-extracts your full RAID log in seconds.</div>',
    unsafe_allow_html=True,
)

# Load sample notes
sample_path = os.path.join(os.path.dirname(__file__), "examples", "sample_meeting_notes.txt")
sample_text = ""
if os.path.exists(sample_path):
    with open(sample_path, "r") as f:
        sample_text = f.read()

col_input, col_tip = st.columns([3, 1])
with col_input:
    input_text = st.text_area(
        "📋 Paste your text here",
        height=280,
        placeholder="Paste meeting notes, project status update, email thread, retrospective notes...",
    )

with col_tip:
    st.markdown("#### 💡 Tips")
    st.markdown("""
- Include **names** for better owner detection
- Mention **urgency** words (critical, urgent, blocked) for priority
- Any format works: bullets, paragraphs, emails
    """)
    if st.button("📂 Load Sample Notes", use_container_width=True):
        st.session_state["load_sample"] = True

if st.session_state.get("load_sample"):
    input_text = sample_text
    st.session_state["load_sample"] = False

analyze_btn = st.button("🚀 Analyze & Extract RAID Log", type="primary", use_container_width=True)

# ── Analysis ──────────────────────────────────────────────────────────────────
if analyze_btn:
    if not input_text.strip():
        st.warning("⚠️ Please paste some text first.")
        st.stop()

    with st.spinner(f"🤖 Analyzing with {'GPT' if provider == 'openai' else 'Gemini'}... this may take 10-20 seconds"):
        try:
            from raid_analyzer.extractor import extract_raid_items, generate_summary as gen_summary
            raid_items = extract_raid_items(input_text, provider=provider, model=model)
            st.session_state["raid_items"] = raid_items
            st.session_state["project_name"] = project_name

            if generate_summary and raid_items:
                summary = gen_summary(raid_items, provider=provider, model=model)
                st.session_state["summary"] = summary
            else:
                st.session_state["summary"] = ""

        except Exception as e:
            st.error(f"❌ Error during analysis: {e}")
            st.stop()

# ── Results ───────────────────────────────────────────────────────────────────
if "raid_items" in st.session_state and st.session_state["raid_items"]:
    raid_items = st.session_state["raid_items"]
    summary = st.session_state.get("summary", "")
    proj = st.session_state.get("project_name", "My Project")

    st.markdown("---")
    st.markdown(f"## 📊 Results — {proj}")

    # Summary
    if summary:
        st.markdown(f'<div class="summary-box">📋 <strong>Executive Summary:</strong> {summary}</div>', unsafe_allow_html=True)

    # Metrics
    cats = ["RISK", "ASSUMPTION", "ISSUE", "DEPENDENCY"]
    emojis = {"RISK": "🔴", "ASSUMPTION": "🟡", "ISSUE": "🟠", "DEPENDENCY": "🔵"}
    colors = {"RISK": "#EF5350", "ASSUMPTION": "#FDD835", "ISSUE": "#FF7043", "DEPENDENCY": "#42A5F5"}

    metric_cols = st.columns(5)
    with metric_cols[0]:
        st.markdown(
            f'<div class="metric-card"><div class="metric-number" style="color:#667eea">{len(raid_items)}</div>'
            f'<div class="metric-label">Total Items</div></div>', unsafe_allow_html=True
        )
    for i, cat in enumerate(cats):
        count = sum(1 for r in raid_items if r["category"] == cat)
        with metric_cols[i + 1]:
            st.markdown(
                f'<div class="metric-card"><div class="metric-number" style="color:{colors[cat]}">{count}</div>'
                f'<div class="metric-label">{emojis[cat]} {cat.title()}s</div></div>',
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    # Filter controls
    filter_cols = st.columns([2, 2, 1])
    with filter_cols[0]:
        filter_cat = st.multiselect("Filter by Category", cats, default=cats)
    with filter_cols[1]:
        filter_pri = st.multiselect("Filter by Priority", ["HIGH", "MEDIUM", "LOW"], default=["HIGH", "MEDIUM", "LOW"])
    with filter_cols[2]:
        st.markdown("<br>", unsafe_allow_html=True)
        show_all = st.checkbox("Show all", value=True)

    filtered = [
        r for r in raid_items
        if r["category"] in filter_cat and r["priority"] in filter_pri
    ]

    # RAID cards
    for item in filtered:
        cat = item["category"]
        pri = item["priority"]
        cat_class = f"badge-{cat.lower()}"
        pri_class = f"badge-{pri.lower()}"

        with st.expander(f"{emojis.get(cat,'•')} **{item['title']}**", expanded=False):
            c1, c2, c3, c4 = st.columns([2, 2, 1, 1])
            with c1:
                st.markdown(f"**Owner:** {item['owner']}")
            with c2:
                st.markdown(f"**Status:** {item['status'].title()}")
            with c3:
                st.markdown(
                    f'<span class="badge {cat_class}">{cat}</span>',
                    unsafe_allow_html=True,
                )
            with c4:
                st.markdown(
                    f'<span class="badge {pri_class}">{pri}</span>',
                    unsafe_allow_html=True,
                )
            st.markdown(f"**Description:** {item['description']}")
            if item.get("mitigation_or_action"):
                st.markdown(f"**Mitigation / Action:** {item['mitigation_or_action']}")

    # ── Downloads ─────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### 📥 Export RAID Log")

    dl_cols = st.columns(3)

    with dl_cols[0]:
        from raid_analyzer.exporter import export_to_bytes_excel
        excel_bytes = export_to_bytes_excel(raid_items, project_name=proj, summary=summary)
        st.download_button(
            label="📊 Download Excel (.xlsx)",
            data=excel_bytes,
            file_name=f"raid_log_{proj.replace(' ', '_').lower()}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

    with dl_cols[1]:
        import csv, io as _io
        from raid_analyzer.exporter import _build_rows, COLUMN_HEADERS
        csv_buf = _io.StringIO()
        writer = csv.writer(csv_buf)
        writer.writerow(COLUMN_HEADERS)
        writer.writerows(_build_rows(raid_items))
        st.download_button(
            label="📄 Download CSV",
            data=csv_buf.getvalue(),
            file_name=f"raid_log_{proj.replace(' ', '_').lower()}.csv",
            mime="text/csv",
            use_container_width=True,
        )

    with dl_cols[2]:
        st.download_button(
            label="🗂️ Download JSON",
            data=json.dumps(raid_items, indent=2),
            file_name=f"raid_log_{proj.replace(' ', '_').lower()}.json",
            mime="application/json",
            use_container_width=True,
        )
