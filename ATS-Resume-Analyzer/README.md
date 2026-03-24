# 📄 ATS Resume Analyser & Scorer

A powerful Applicant Tracking System (ATS) resume scoring tool built with Streamlit that analyses resume–job description compatibility using TF-IDF, cosine similarity, keyword matching, and section detection.

---

## 📁 Project Structure

```
ats_project/
│
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── resume_analyser.ipynb     # Jupyter Notebook (EDA & model walkthrough)
├── ATS_Scorer_Report.docx    # Project report (Word document)
└── ATS_Scorer_Presentation.pptx  # PowerPoint presentation
```

---

## ⚙️ Features

- ✅ Upload resume in **PDF** or **DOCX** format
- ✅ Paste any **Job Description**
- ✅ Get an **ATS Score (0–100)** with breakdown
- ✅ **Keyword Match Analysis** — matched vs. missing keywords
- ✅ **Section Detection** — Contact, Experience, Education, Skills, Projects, etc.
- ✅ **Semantic Similarity** using TF-IDF + Cosine Similarity
- ✅ **Interactive Charts** — Gauge, Radar, Bar, Pie via Plotly
- ✅ **Personalised Suggestions** to improve your resume
- ✅ Word count and resume statistics

---

## 🚀 Local Setup & Run

### Step 1 — Clone / Download the project
```bash
git clone https://github.com/yourusername/ats-resume-scorer.git
cd ats-resume-scorer
```

### Step 2 — Create virtual environment (recommended)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the app
```bash
streamlit run app.py
```

The app opens at **http://localhost:8501**

---

## ☁️ Deploy on Streamlit Cloud (Free)

### Step 1 — Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit - ATS Resume Scorer"
git branch -M main
git remote add origin https://github.com/yourusername/ats-resume-scorer.git
git push -u origin main
```

### Step 2 — Go to Streamlit Cloud
1. Visit [https://share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click **"New app"**

### Step 3 — Configure deployment
| Setting | Value |
|---|---|
| Repository | `yourusername/ats-resume-scorer` |
| Branch | `main` |
| Main file path | `app.py` |

### Step 4 — Deploy
- Click **"Deploy!"**
- Streamlit will install requirements and launch your app
- Your app URL will be: `https://yourusername-ats-resume-scorer-app-xxxx.streamlit.app`

---

## 🏗️ How the Scoring Works

| Component | Weight | Method |
|---|---|---|
| Keyword Match | 35% | Frequency-based overlap of top JD keywords in resume |
| Semantic Similarity | 40% | TF-IDF vectorisation + Cosine Similarity |
| Section Coverage | 15% | Regex detection of 7 key resume sections |
| Length/Formatting | 10% | Optimal word count (400–800 words = full marks) |

**Final ATS Score = weighted average × 100**

### Score Interpretation
| Score | Rating |
|---|---|
| 80–100 | 🎯 Excellent Match |
| 60–79 | ✅ Good Match |
| 40–59 | ⚠️ Average Match |
| 0–39 | ❌ Needs Improvement |

---

## 🛠️ Tech Stack

| Library | Purpose |
|---|---|
| `streamlit` | Web UI framework |
| `pdfplumber` | PDF text extraction |
| `docx2txt` | DOCX text extraction |
| `scikit-learn` | TF-IDF vectorization & cosine similarity |
| `plotly` | Interactive charts (gauge, radar, bar, pie) |
| `pandas` | Data manipulation |
| `re` / `collections` | Keyword extraction |

---

## 📊 Screenshots

1. **Upload & Input** — Resume upload + JD paste area
2. **Score Dashboard** — ATS score gauge, metric cards
3. **Keywords Tab** — Matched (green) and missing (red) keywords
4. **Sections Tab** — Section detection table and pie chart
5. **Suggestions Tab** — Personalised improvement tips

---

## 🔧 Troubleshooting

| Issue | Fix |
|---|---|
| "Could not extract text from file" | Ensure PDF is not a scanned image; use a text-based PDF |
| Low score on a matching resume | Ensure JD is pasted in full (not just the title) |
| ModuleNotFoundError | Re-run `pip install -r requirements.txt` |
| Streamlit not found | Activate virtual environment first |

---

## 📜 License

MIT License — free to use, modify, and distribute with attribution.

---

## 👤 Author

Built as a final-year / academic project for demonstrating NLP-based resume analysis using Python and Streamlit.
