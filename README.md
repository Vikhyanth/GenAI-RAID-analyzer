# 🔍 GenAI RAID Log & Risk Analyzer

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.3-1C3C3C?style=for-the-badge&logo=chainlink)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-412991?style=for-the-badge&logo=openai&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![CI](https://github.com/YOUR_USERNAME/genai-raid-analyzer/actions/workflows/ci.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)

**Paste meeting notes → AI extracts your full RAID log → Download as Excel, CSV, or JSON in seconds.**

[🚀 Quick Start](#-quick-start) • [🧰 Stack](#-stack) • [🖥️ Usage](#️-usage) • [🤝 Contributing](#-contributing)

</div>

---

## 🎯 The Problem

Every Project Manager spends hours manually piecing together RAID logs from messy meeting notes, Slack threads, and status emails. This tool automates that entirely with AI.

**Paste any text → the LLM extracts and structures:**

| Category | What it finds |
|---|---|
| 🔴 **Risk** | Potential future events that could negatively impact the project |
| 🟡 **Assumption** | Things taken for granted without confirmed evidence |
| 🟠 **Issue** | Active blockers or problems affecting the project right now |
| 🔵 **Dependency** | Items relying on another team, system, or external party |

Each item is automatically tagged with **owner**, **priority** (HIGH/MEDIUM/LOW), **status**, and a **mitigation recommendation**.

---

## ✨ Features

- 🤖 **Dual LLM support** — Switch between OpenAI GPT-4o and Google Gemini 1.5 in the UI
- 📋 **Executive summary** generated alongside the full RAID log
- 🎨 **Color-coded interactive UI** — Filter cards by category and priority
- 📊 **Excel export** with color-coded rows, legend sheet, frozen headers, and auto-IDs (R01, I01...)
- 📄 **CSV & JSON export** for downstream tooling
- 🔌 **Python API** — use `extract_raid_items()` in your own pipelines

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- An OpenAI API key **or** a Google Gemini API key (free tier available)

### Installation

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/genai-raid-analyzer.git
cd genai-raid-analyzer

# 2. Create & activate virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up your API key
cp .env.example .env
# Open .env and paste your OPENAI_API_KEY or GOOGLE_API_KEY

# 5. Launch the app
streamlit run app.py
```

Open **http://localhost:8501** — paste your notes, click Analyze. 🎉

---

## 🧰 Stack

| Layer | Technology | Purpose |
|---|---|---|
| AI Orchestration | [LangChain 0.3](https://python.langchain.com/) | Prompt chaining & model abstraction |
| LLM (Option A) | [OpenAI GPT-4o](https://platform.openai.com/) | RAID extraction + summary |
| LLM (Option B) | [Google Gemini 1.5](https://aistudio.google.com/) | Free-tier alternative |
| Web UI | [Streamlit](https://streamlit.io/) | Rapid data app framework |
| Excel Export | [openpyxl](https://openpyxl.readthedocs.io/) | Formatted `.xlsx` with styling |
| Env Management | [python-dotenv](https://github.com/theskumar/python-dotenv) | Secure API key handling |

---

## 📁 Project Structure

```
genai-raid-analyzer/
├── app.py                         ← Streamlit web UI
├── requirements.txt
├── .env.example                   ← API key template (safe to commit)
├── .gitignore
├── LICENSE
├── CONTRIBUTING.md
├── .github/
│   ├── workflows/ci.yml           ← GitHub Actions CI (lint + import check)
│   └── ISSUE_TEMPLATE/            ← Bug report & feature request forms
├── raid_analyzer/
│   ├── __init__.py
│   ├── prompts.py                 ← LangChain prompt templates
│   ├── extractor.py               ← Dual-provider extraction logic
│   └── exporter.py                ← Excel / CSV / JSON export
└── examples/
    └── sample_meeting_notes.txt   ← Ready-to-use demo input
```

---

## 🖥️ Usage

### Web UI (recommended)
1. Run `streamlit run app.py`
2. Choose your **AI provider** and **model** in the sidebar
3. Paste meeting notes (or click **Load Sample Notes** to try the demo)
4. Click **🚀 Analyze & Extract RAID Log**
5. Browse color-coded results, filter by category/priority, and download

### Python API

Use the extractor directly in your own scripts or pipelines:

```python
from raid_analyzer.extractor import extract_raid_items, generate_summary
from raid_analyzer.exporter import export_to_excel

text = """
We're behind on the mobile checkout flow. The backend is blocked because the Payments
team hasn't provided the API contract. We're assuming client approval arrives this week.
Three key engineers will be on PTO during the final sprint in April.
"""

# Extract and export
items = extract_raid_items(text, provider="openai", model="gpt-4o-mini")
summary = generate_summary(items, provider="openai")
export_to_excel(items, "raid_log.xlsx", project_name="Project Alpha", summary=summary)
```

---

## 📊 Excel Output

The generated `.xlsx` includes:

- 🎨 Color-coded rows per RAID category
- 🚦 Color-coded priority badges (red/orange/green)
- 📋 Executive summary in the header area
- 🔒 Frozen header row for easy scrolling
- 📖 Legend sheet explaining each category
- 🔢 Auto-generated IDs: R01, A01, I01, D01...

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a PR.

- 🐛 [Report a Bug](../../issues/new?template=bug_report.yml)
- ✨ [Request a Feature](../../issues/new?template=feature_request.yml)

---

## 💡 Roadmap

- [ ] Upload PDF / DOCX files as input
- [ ] Jira / Azure DevOps ticket creation from Issues
- [ ] RAID trend dashboard over multiple sprints
- [ ] Slack / Teams bot integration
- [ ] Google Sheets export via API

---

## 📄 License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

<div align="center">
Made with ❤️ for the PM community · Star ⭐ if you find it useful!
</div>
