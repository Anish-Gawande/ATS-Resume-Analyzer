import streamlit as st
import pdfplumber
import docx2txt
import re
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="ATS Resume Scorer", page_icon="📄")

st.title("📄 ATS Resume Scorer")
st.write("Upload your resume and paste the job description to get your ATS score and suggestions.")

# ── HELPERS ──────────────────────────────────────────────────────────────────

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def extract_text_from_docx(file):
    return docx2txt.process(file)

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s+#.-]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_keywords(text, top_n=40):
    stop_words = {
        'the','and','is','in','it','of','to','a','an','that','this','for',
        'on','are','was','with','as','at','be','by','from','or','have',
        'had','has','but','not','they','we','you','i','your','our','their',
        'will','would','can','could','should','may','might','shall','do',
        'did','does','been','being','am','were','he','she','him','her',
        'his','its','my','me','us','them','who','which','what','when',
        'where','how','all','each','both','more','also','than','then',
        'so','if','no','up','out','about','over','after','before','into',
        'through','between','during','other','such','these','those','some',
        'any','most','well','just','very','use','used','using','per','etc'
    }
    words = re.findall(r'\b[a-z][a-z0-9+#.-]{1,}\b', text.lower())
    filtered = [w for w in words if w not in stop_words and len(w) > 2]
    freq = Counter(filtered)
    return [kw for kw, _ in freq.most_common(top_n)]

def calculate_ats_score(resume_text, jd_text):
    resume_clean = clean_text(resume_text)
    jd_clean = clean_text(jd_text)

    # Cosine similarity
    vectorizer = TfidfVectorizer()
    try:
        tfidf_matrix = vectorizer.fit_transform([jd_clean, resume_clean])
        cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    except Exception:
        cosine_sim = 0.0

    # Keyword matching
    jd_keywords = extract_keywords(jd_clean, 40)
    resume_keywords = set(extract_keywords(resume_clean, 80))

    matched = [kw for kw in jd_keywords if kw in resume_keywords]
    missing = [kw for kw in jd_keywords if kw not in resume_keywords]

    keyword_score = len(matched) / len(jd_keywords) if jd_keywords else 0

    # Section detection
    sections = {
        "Contact Info":      bool(re.search(r'(email|phone|linkedin|github|@)', resume_clean)),
        "Work Experience":   bool(re.search(r'(experience|work|employment|job|intern)', resume_clean)),
        "Education":         bool(re.search(r'(education|degree|university|college|bachelor|master|phd)', resume_clean)),
        "Skills":            bool(re.search(r'(skill|proficient|expertise|competency)', resume_clean)),
        "Projects":          bool(re.search(r'(project|built|developed|created|implemented)', resume_clean)),
        "Certifications":    bool(re.search(r'(certif|certified|certificate|license)', resume_clean)),
        "Summary/Objective": bool(re.search(r'(summary|objective|profile|about)', resume_clean)),
    }
    section_score = sum(sections.values()) / len(sections)

    # Length score (fixed for 400-800 range)
    word_count = len(resume_clean.split())
    if word_count < 400:
        length_score = min(1.0, word_count / 400)
    elif word_count <= 800:
        length_score = 1.0
    else:
        length_score = max(0.6, 1 - (word_count - 800) / 2000)

    # Weighted final score
    final_score = (
        cosine_sim     * 0.40 +
        keyword_score  * 0.35 +
        section_score  * 0.15 +
        length_score   * 0.10
    ) * 100

    return {
        "final_score":       round(final_score, 1),
        "cosine_sim":        round(cosine_sim * 100, 1),
        "keyword_score":     round(keyword_score * 100, 1),
        "section_score":     round(section_score * 100, 1),
        "length_score":      round(length_score * 100, 1),
        "matched_keywords":  matched,
        "missing_keywords":  missing,
        "sections":          sections,
        "word_count":        word_count,
        "jd_keywords":       jd_keywords,
    }

def get_score_label(score):
    if score >= 80: return "Excellent Match 🎯"
    if score >= 60: return "Good Match ✅"
    if score >= 40: return "Average Match ⚠️"
    return "Needs Improvement ❌"

def generate_suggestions(results):
    suggestions = []
    if results["keyword_score"] < 60:
        top_missing = results["missing_keywords"][:8]
        if top_missing:
            suggestions.append(f"Add missing keywords: {', '.join(top_missing)}")
    if not results["sections"]["Skills"]:
        suggestions.append("Add a Skills section listing your technical and soft skills.")
    if not results["sections"]["Summary/Objective"]:
        suggestions.append("Add a Professional Summary (3–4 lines) at the top of your resume.")
    if not results["sections"]["Projects"]:
        suggestions.append("Add a Projects section with quantifiable outcomes.")
    if not results["sections"]["Certifications"]:
        suggestions.append("List any relevant certifications you hold.")
    if results["word_count"] < 300:
        suggestions.append(f"Your resume has only {results['word_count']} words — aim for 400–600.")
    if results["word_count"] > 900:
        suggestions.append(f"Your resume is {results['word_count']} words — trim it to 1–2 pages.")
    if results["cosine_sim"] < 50:
        suggestions.append("Tailor your language to more closely match the job description's wording.")
    if not suggestions:
        suggestions.append("Great work! Your resume is well-optimised for this job description.")
    return suggestions

# ── UI ───────────────────────────────────────────────────────────────────────

uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])
jd_text = st.text_area("Paste Job Description", height=180,
                        placeholder="Copy and paste the full job description here...")

if st.button("Analyse", type="primary"):
    if not uploaded_file:
        st.error("Please upload a resume file.")
    elif not jd_text.strip():
        st.error("Please paste a job description.")
    else:
        # File size check (5 MB limit)
        if uploaded_file.size > 5 * 1024 * 1024:
            st.error("File too large. Please upload a file under 5 MB.")
            st.stop()

        with st.spinner("Analysing..."):
            if uploaded_file.name.endswith(".pdf"):
                resume_text = extract_text_from_pdf(uploaded_file)
            else:
                resume_text = extract_text_from_docx(uploaded_file)

        if not resume_text.strip():
            st.error("Could not extract text. Make sure the file is not a scanned image.")
            st.stop()

        results = calculate_ats_score(resume_text, jd_text)

        st.markdown("---")

        # ── SCORE ──────────────────────────────────────────────────────────
        st.subheader("ATS Score")
        st.metric("Overall Score", f"{results['final_score']} / 100",
                  delta=get_score_label(results['final_score']))

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Keyword Match",    f"{results['keyword_score']}%")
        col2.metric("Semantic Match",   f"{results['cosine_sim']}%")
        col3.metric("Section Coverage", f"{results['section_score']}%")
        col4.metric("Length Score",     f"{results['length_score']}%")

        st.markdown("---")

        # ── KEYWORDS ───────────────────────────────────────────────────────
        st.subheader("Keywords")
        k1, k2 = st.columns(2)
        with k1:
            st.write(f"**Matched ({len(results['matched_keywords'])}):**")
            st.write(", ".join(results["matched_keywords"]) if results["matched_keywords"] else "None")
        with k2:
            st.write(f"**Missing ({len(results['missing_keywords'])}):**")
            st.write(", ".join(results["missing_keywords"]) if results["missing_keywords"] else "None")

        st.markdown("---")

        # ── SECTIONS ───────────────────────────────────────────────────────
        st.subheader("Resume Sections")
        for section, present in results["sections"].items():
            status = "✅" if present else "❌"
            st.write(f"{status} {section}")

        st.markdown("---")

        # ── SUGGESTIONS ────────────────────────────────────────────────────
        st.subheader("Suggestions")
        for i, s in enumerate(generate_suggestions(results), 1):
            st.write(f"{i}. {s}")

        st.markdown("---")
        st.caption(f"Word count: {results['word_count']} | JD keywords analysed: {len(results['jd_keywords'])}")
