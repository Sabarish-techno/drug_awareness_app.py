import streamlit as st
import json
import hashlib
import time
from datetime import datetime

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="HopeGuide – Drug Awareness & Recovery",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
#  GLOBAL CSS
# ─────────────────────────────────────────────
GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500;600&display=swap');

:root {
  --teal:   #0d9488;
  --amber:  #f59e0b;
  --rose:   #f43f5e;
  --violet: #7c3aed;
  --sky:    #0ea5e9;
  --lime:   #84cc16;
  --bg:     #0f172a;
  --card:   #1e293b;
  --border: #334155;
  --text:   #e2e8f0;
  --muted:  #94a3b8;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
  background: var(--bg) !important;
  color: var(--text) !important;
  font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stHeader"] { display: none !important; }
[data-testid="stSidebar"] { display: none !important; }
footer { display: none !important; }
[data-testid="stToolbar"] { display: none !important; }

h1, h2, h3 { font-family: 'Playfair Display', serif !important; }

/* ── Animated background ── */
[data-testid="stAppViewContainer"]::before {
  content: '';
  position: fixed; inset: 0; z-index: -1;
  background:
    radial-gradient(ellipse 80% 60% at 10% 20%, #0d948833 0%, transparent 60%),
    radial-gradient(ellipse 60% 80% at 90% 80%, #7c3aed22 0%, transparent 60%),
    radial-gradient(ellipse 50% 50% at 50% 50%, #0f172a 0%, #0a0f1e 100%);
  animation: bgPulse 12s ease-in-out infinite alternate;
}
@keyframes bgPulse {
  0%   { opacity: 1; }
  100% { opacity: 0.85; }
}

/* ── Cards ── */
.card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 28px 32px;
  margin-bottom: 20px;
  box-shadow: 0 4px 32px #0008;
  transition: transform .2s, box-shadow .2s;
}
.card:hover { transform: translateY(-2px); box-shadow: 0 8px 40px #0d948844; }

/* ── Hero banner ── */
.hero {
  text-align: center;
  padding: 64px 24px 48px;
  background: linear-gradient(135deg, #0d948818 0%, #7c3aed18 100%);
  border-radius: 24px;
  margin-bottom: 32px;
  border: 1px solid #334155;
}
.hero h1 { font-size: clamp(2rem, 5vw, 3.5rem); color: #fff; line-height: 1.15; }
.hero .sub { font-size: 1.15rem; color: var(--muted); margin-top: 14px; max-width: 600px; margin-inline: auto; }
.hero .badge {
  display: inline-block;
  background: linear-gradient(90deg, var(--teal), var(--sky));
  color: #fff;
  font-size: .8rem;
  font-weight: 600;
  letter-spacing: .12em;
  text-transform: uppercase;
  padding: 4px 14px;
  border-radius: 99px;
  margin-bottom: 16px;
}

/* ── Buttons ── */
.stButton > button {
  background: linear-gradient(135deg, var(--teal), var(--sky)) !important;
  color: #fff !important;
  border: none !important;
  border-radius: 10px !important;
  padding: 12px 28px !important;
  font-size: 1rem !important;
  font-family: 'DM Sans', sans-serif !important;
  font-weight: 600 !important;
  cursor: pointer !important;
  transition: opacity .2s, transform .15s !important;
  width: 100% !important;
}
.stButton > button:hover { opacity: .88 !important; transform: translateY(-1px) !important; }

/* ── Inputs ── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div {
  background: #1e293b !important;
  border: 1px solid var(--border) !important;
  border-radius: 10px !important;
  color: var(--text) !important;
  font-family: 'DM Sans', sans-serif !important;
}

/* ── Radio buttons ── */
.stRadio > div { gap: 8px !important; }
.stRadio label { color: var(--text) !important; }

/* ── Progress ── */
.stProgress > div > div { background: var(--teal) !important; }

/* ── Metric ── */
[data-testid="stMetricValue"] { color: var(--teal) !important; font-size: 2rem !important; }

/* ── Nav ── */
.nav-bar {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
  padding: 12px 0;
  margin-bottom: 24px;
  border-bottom: 1px solid var(--border);
}
.nav-btn {
  background: transparent;
  border: 1px solid var(--border);
  color: var(--muted);
  border-radius: 8px;
  padding: 7px 16px;
  font-size: .88rem;
  cursor: pointer;
  font-family: 'DM Sans', sans-serif;
  transition: all .2s;
}
.nav-btn:hover, .nav-btn.active {
  background: var(--teal);
  border-color: var(--teal);
  color: #fff;
}

/* ── Risk badges ── */
.risk-low    { background: #16a34a22; border: 1px solid #16a34a; color: #4ade80; }
.risk-mod    { background: #d9770622; border: 1px solid #d97706; color: #fbbf24; }
.risk-high   { background: #dc262622; border: 1px solid #dc2626; color: #f87171; }
.risk-badge  { border-radius: 12px; padding: 6px 20px; font-weight: 700; font-size: 1.2rem; display: inline-block; }

/* ── Habit grid ── */
.habit-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 16px; }
.habit-card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 20px;
  text-align: center;
  transition: transform .2s;
}
.habit-card:hover { transform: scale(1.03); border-color: var(--teal); }
.habit-icon { font-size: 2.4rem; margin-bottom: 10px; }

/* ── Alert boxes ── */
.alert-success { background:#0d948822; border-left:4px solid var(--teal);   padding:16px 20px; border-radius:0 10px 10px 0; margin:12px 0; }
.alert-warn    { background:#f59e0b22; border-left:4px solid var(--amber);  padding:16px 20px; border-radius:0 10px 10px 0; margin:12px 0; }
.alert-danger  { background:#f43f5e22; border-left:4px solid var(--rose);   padding:16px 20px; border-radius:0 10px 10px 0; margin:12px 0; }
.alert-info    { background:#0ea5e922; border-left:4px solid var(--sky);    padding:16px 20px; border-radius:0 10px 10px 0; margin:12px 0; }

/* ── Helpline card ── */
.helpline-big {
  font-size: 3rem;
  font-weight: 900;
  font-family: 'Playfair Display', serif;
  background: linear-gradient(90deg, var(--teal), var(--sky));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  text-align: center;
  margin: 16px 0;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 99px; }

/* ── Streamlit overrides ── */
[data-testid="stVerticalBlock"] > div { gap: 0 !important; }
.block-container { padding: 2rem 1.5rem 4rem !important; max-width: 960px !important; margin: auto; }
label { color: var(--text) !important; }
</style>
"""
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SESSION STATE INIT
# ─────────────────────────────────────────────
def init_state():
    defaults = {
        "page": "login",
        "logged_in": False,
        "username": "",
        "users": {},          # {username: hashed_pw}
        "answers": {},
        "risk_level": None,
        "main_cause": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────
def hash_pw(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()

def nav(page: str):
    st.session_state.page = page
    st.rerun()

def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.page = "login"
    st.rerun()

# ─────────────────────────────────────────────
#  AI ANALYSIS ENGINE
# ─────────────────────────────────────────────
def analyze_answers(ans: dict) -> tuple[str, str, list]:
    """Return (risk_level, main_cause, tips)"""
    score = 0

    # Q1: duration
    dur_map = {"Less than 1 month": 1, "1–6 months": 2, "6–12 months": 3, "1–3 years": 4, "More than 3 years": 5}
    score += dur_map.get(ans.get("q1", ""), 0)

    # Q2: frequency
    freq_map = {"Rarely (once a month or less)": 1, "Sometimes (weekly)": 2,
                "Often (several times a week)": 3, "Daily": 4, "Multiple times a day": 5}
    score += freq_map.get(ans.get("q2", ""), 0)

    # Boolean questions – Yes=2, Sometimes=1, No=0
    bool_qs = ["q3","q4","q5","q6","q7","q8","q9","q10","q11","q12","q13","q14","q15"]
    for q in bool_qs:
        v = ans.get(q, "No")
        if v == "Yes":    score += 2
        elif v == "Sometimes": score += 1

    # Risk classification (max ~36 + 10 = 46)
    if score <= 14:
        risk = "Low Risk"
    elif score <= 27:
        risk = "Moderate Risk"
    else:
        risk = "High Risk"

    # Cause analysis
    cause_scores = {
        "Family Problems":    0,
        "Social Pressure":    0,
        "Stress & Mental Health": 0,
        "Financial / Work Issues": 0,
        "Peer Influence":     0,
    }
    if ans.get("q6") in ("Yes", "Sometimes"):  cause_scores["Family Problems"]   += 2
    if ans.get("q13") in ("Yes", "Sometimes"): cause_scores["Family Problems"]   += 2
    if ans.get("q7")  in ("Yes", "Sometimes"): cause_scores["Social Pressure"]   += 2
    if ans.get("q8")  in ("Yes", "Sometimes"): cause_scores["Peer Influence"]    += 2
    if ans.get("q14") in ("Yes", "Sometimes"): cause_scores["Peer Influence"]    += 2
    if ans.get("q3")  in ("Yes", "Sometimes"): cause_scores["Stress & Mental Health"] += 2
    if ans.get("q9")  in ("Yes", "Sometimes"): cause_scores["Stress & Mental Health"] += 2
    if ans.get("q10") in ("Yes", "Sometimes"): cause_scores["Stress & Mental Health"] += 2
    if ans.get("q11") in ("Yes", "Sometimes"): cause_scores["Financial / Work Issues"] += 2
    if ans.get("q12") in ("Yes", "Sometimes"): cause_scores["Financial / Work Issues"] += 2

    main_cause = max(cause_scores, key=cause_scores.get)

    # Tips
    tips = {
        "Family Problems": [
            "Talk openly with a trusted family member or counselor.",
            "Family therapy can rebuild broken relationships.",
            "Set healthy boundaries and communicate your feelings.",
        ],
        "Social Pressure": [
            "Distance yourself from environments that trigger drug use.",
            "Surround yourself with positive, supportive friends.",
            "Join community or volunteer groups for a fresh start.",
        ],
        "Stress & Mental Health": [
            "Practice daily meditation or mindfulness (10 min/day).",
            "Exercise regularly — even a 30-min walk reduces cravings.",
            "Speak with a mental health professional.",
        ],
        "Financial / Work Issues": [
            "Seek financial counseling or assistance programs.",
            "Focus on one achievable goal at a time.",
            "Contact social services for employment support.",
        ],
        "Peer Influence": [
            "Learn to say NO — rehearse it if needed.",
            "Build friendships around shared healthy hobbies.",
            "Talk to a counselor about peer pressure strategies.",
        ],
    }

    return risk, main_cause, tips.get(main_cause, [])

# ─────────────────────────────────────────────
#  NAVIGATION BAR
# ─────────────────────────────────────────────
PAGES = [
    ("🏠", "Home", "home"),
    ("📋", "Assessment", "assessment"),
    ("🔍", "Analysis", "analysis"),
    ("💡", "Solutions", "solutions"),
    ("⚠️", "Risk Level", "risk"),
    ("🌿", "Healthy Habits", "habits"),
    ("🥗", "Recovery Diet", "diet"),
    ("🏥", "Rehabilitation", "rehab"),
    ("📞", "Helpline", "helpline"),
]

def render_navbar():
    if not st.session_state.logged_in:
        return
    cur = st.session_state.page
    btns = " ".join(
        f'<button class="nav-btn {"active" if cur==p else ""}" '
        f'onclick="void(0)">{icon} {label}</button>'
        for icon, label, p in PAGES
    )
    st.markdown(f'<div class="nav-bar">{btns}</div>', unsafe_allow_html=True)

    cols = st.columns(len(PAGES) + 1)
    for i, (icon, label, p) in enumerate(PAGES):
        with cols[i]:
            if st.button(f"{icon} {label}", key=f"nav_{p}"):
                nav(p)
    with cols[-1]:
        if st.button("🚪 Logout", key="logout_btn"):
            logout()

# ─────────────────────────────────────────────
#  PAGES
# ─────────────────────────────────────────────

# ── LOGIN / SIGNUP ──────────────────────────
def page_login():
    st.markdown("""
    <div style="text-align:center; padding: 48px 0 24px;">
      <div style="font-size:3.5rem; margin-bottom:8px;">🌱</div>
      <h1 style="font-family:'Playfair Display',serif; font-size:2.8rem; color:#fff; margin-bottom:6px;">HopeGuide</h1>
      <p style="color:#94a3b8; font-size:1.1rem;">Drug Awareness · Cause Analysis · Recovery Support</p>
    </div>
    """, unsafe_allow_html=True)

    tab_login, tab_signup = st.tabs(["🔑 Login", "✨ Create Account"])

    with tab_login:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### Welcome back")
        uname = st.text_input("Username", key="li_user", placeholder="Enter your username")
        pw    = st.text_input("Password", key="li_pw", type="password", placeholder="Enter your password")
        if st.button("Login →", key="login_btn"):
            users = st.session_state.users
            if uname in users and users[uname] == hash_pw(pw):
                st.session_state.logged_in = True
                st.session_state.username  = uname
                nav("home")
            else:
                st.error("❌ Invalid username or password.")
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_signup:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### Create a free account")
        new_u  = st.text_input("Choose a Username", key="su_user", placeholder="e.g. hope_seeker")
        new_p  = st.text_input("Choose a Password", key="su_pw",   type="password", placeholder="At least 6 characters")
        new_p2 = st.text_input("Confirm Password",  key="su_pw2",  type="password", placeholder="Repeat password")
        if st.button("Create Account →", key="signup_btn"):
            if len(new_u) < 3:
                st.error("Username must be at least 3 characters.")
            elif new_u in st.session_state.users:
                st.error("Username already taken.")
            elif len(new_p) < 6:
                st.error("Password must be at least 6 characters.")
            elif new_p != new_p2:
                st.error("Passwords do not match.")
            else:
                st.session_state.users[new_u] = hash_pw(new_p)
                st.success("✅ Account created! Please login.")
        st.markdown('</div>', unsafe_allow_html=True)


# ── HOME ────────────────────────────────────
def page_home():
    st.markdown("""
    <div class="hero">
      <div class="badge">🌱 Free · Confidential · Supportive</div>
      <h1>You Deserve a Life<br>Free from Addiction</h1>
      <p class="sub">HopeGuide helps you understand drug addiction, discover what's driving it, and find a path to recovery — all in one place.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""<div class="card" style="border-top: 3px solid #0d9488;">
        <div style="font-size:2rem; margin-bottom:8px;">⚠️</div>
        <h3 style="color:#0d9488; margin-bottom:8px;">What is Drug Addiction?</h3>
        <p style="color:#94a3b8; font-size:.95rem;">Drug addiction is a chronic disease that changes brain chemistry, making it extremely difficult to stop even when you want to. It affects your health, relationships, work, and finances.</p>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""<div class="card" style="border-top: 3px solid #f43f5e;">
        <div style="font-size:2rem; margin-bottom:8px;">💔</div>
        <h3 style="color:#f43f5e; margin-bottom:8px;">Dangers of Addiction</h3>
        <p style="color:#94a3b8; font-size:.95rem;">Prolonged drug use can lead to liver failure, heart disease, mental illness, broken families, financial ruin, and even death. No one is immune — addiction can happen to anyone.</p>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""<div class="card" style="border-top: 3px solid #7c3aed;">
        <div style="font-size:2rem; margin-bottom:8px;">🌄</div>
        <h3 style="color:#7c3aed; margin-bottom:8px;">Recovery is Possible</h3>
        <p style="color:#94a3b8; font-size:.95rem;">Millions of people have overcome addiction and built fulfilling lives. With the right support, understanding your triggers, and professional help, you can recover too.</p>
        </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div class="alert-info">
      <strong style="color:#0ea5e9;">💡 Did you know?</strong>
      <p style="color:#e2e8f0; margin-top:6px;">According to the WHO, over 36 million people suffer from drug use disorders worldwide. Early intervention increases recovery success rates by up to 60%.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🚀 Take the First Step")
    st.markdown('<p style="color:#94a3b8;">Our confidential self-assessment takes about 5 minutes and helps identify your risk level and the causes behind addiction.</p>', unsafe_allow_html=True)
    if st.button("📋 Start Drug Addiction Assessment →"):
        nav("assessment")


# ── ASSESSMENT ──────────────────────────────
def page_assessment():
    st.markdown('<div class="hero" style="padding:32px 24px 24px;"><h1 style="font-size:2.2rem;">Drug Addiction Self-Assessment</h1><p class="sub">Answer honestly. All responses are private and confidential.</p></div>', unsafe_allow_html=True)

    with st.form("assessment_form"):
        def q(label, options, key):
            st.markdown(f'<p style="color:#e2e8f0; font-weight:500; margin:16px 0 4px;">{label}</p>', unsafe_allow_html=True)
            return st.radio("", options, key=key, horizontal=True, label_visibility="collapsed")

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 📅 Section 1: Usage Pattern")
        a1 = q("1. How long have you been using drugs?",
                ["Less than 1 month","1–6 months","6–12 months","1–3 years","More than 3 years"], "q1")
        a2 = q("2. How often do you use drugs?",
                ["Rarely (once a month or less)","Sometimes (weekly)","Often (several times a week)","Daily","Multiple times a day"], "q2")
        a3 = q("3. Do you feel stressed, anxious, or irritable without drugs?",
                ["Yes","Sometimes","No"], "q3")
        a4 = q("4. Do you genuinely want to stop using drugs?",
                ["Yes","Sometimes","No"], "q4")
        a5 = q("5. Are you currently experiencing any health problems (liver, heart, lungs, etc.)?",
                ["Yes","Sometimes","No"], "q5")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 👨‍👩‍👧 Section 2: Family & Social Factors")
        a6  = q("6. Did family conflicts, trauma, or neglect influence your drug use?",
                 ["Yes","Sometimes","No"], "q6")
        a7  = q("7. Has social pressure from your environment influenced your drug use?",
                 ["Yes","Sometimes","No"], "q7")
        a8  = q("8. Did peer pressure or friends influence you to start or continue?",
                 ["Yes","Sometimes","No"], "q8")
        a9  = q("9. Are you frequently feeling lonely or isolated?",
                 ["Yes","Sometimes","No"], "q9")
        a10 = q("10. Have you been experiencing depression, anxiety, or mood swings?",
                 ["Yes","Sometimes","No"], "q10")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 💼 Section 3: Work, Finances & Behavior")
        a11 = q("11. Are you facing financial difficulties related to drug use?",
                 ["Yes","Sometimes","No"], "q11")
        a12 = q("12. Has drug use affected your work, studies, or daily responsibilities?",
                 ["Yes","Sometimes","No"], "q12")
        a13 = q("13. Have you lied to family or friends to hide your drug use?",
                 ["Yes","Sometimes","No"], "q13")
        a14 = q("14. Have you tried to quit before but failed?",
                 ["Yes","Sometimes","No"], "q14")
        a15 = q("15. Do you use drugs to cope with painful emotions or traumatic memories?",
                 ["Yes","Sometimes","No"], "q15")
        st.markdown('</div>', unsafe_allow_html=True)

        submitted = st.form_submit_button("🔍 Analyze My Results →")
        if submitted:
            answers = {
                "q1":a1,"q2":a2,"q3":a3,"q4":a4,"q5":a5,
                "q6":a6,"q7":a7,"q8":a8,"q9":a9,"q10":a10,
                "q11":a11,"q12":a12,"q13":a13,"q14":a14,"q15":a15,
            }
            st.session_state.answers = answers
            risk, cause, tips = analyze_answers(answers)
            st.session_state.risk_level = risk
            st.session_state.main_cause = cause
            st.success("✅ Assessment complete! Redirecting to analysis…")
            time.sleep(1)
            nav("analysis")


# ── AI ANALYSIS ─────────────────────────────
def page_analysis():
    if not st.session_state.answers:
        st.warning("Please complete the assessment first.")
        if st.button("Go to Assessment"): nav("assessment")
        return

    risk, cause, tips = analyze_answers(st.session_state.answers)

    st.markdown('<div class="hero" style="padding:32px 24px 24px;"><h1 style="font-size:2.2rem;">🔍 AI Cause Analysis</h1><p class="sub">Based on your answers, here is what our AI has identified.</p></div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### Primary Cause Identified")
        cause_icons = {
            "Family Problems": "👨‍👩‍👧",
            "Social Pressure": "🌐",
            "Stress & Mental Health": "🧠",
            "Financial / Work Issues": "💼",
            "Peer Influence": "👥",
        }
        icon = cause_icons.get(cause, "🔍")
        st.markdown(f'<div style="font-size:3rem; text-align:center; margin:12px 0;">{icon}</div>', unsafe_allow_html=True)
        st.markdown(f'<h3 style="text-align:center; color:#0d9488;">{cause}</h3>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### Risk Assessment")
        risk_class = {"Low Risk":"risk-low","Moderate Risk":"risk-mod","High Risk":"risk-high"}[risk]
        st.markdown(f'<div style="text-align:center; margin:20px 0;"><span class="risk-badge {risk_class}">{risk}</span></div>', unsafe_allow_html=True)
        risk_desc = {
            "Low Risk": "Your usage patterns suggest early-stage risk. Act now before dependency deepens.",
            "Moderate Risk": "Signs of dependency are present. Professional guidance is strongly recommended.",
            "High Risk": "Severe dependency indicators detected. Please seek professional help immediately.",
        }
        st.markdown(f'<p style="color:#94a3b8; text-align:center;">{risk_desc[risk]}</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("#### 💡 Personalized Recommendations")
    for t in tips:
        st.markdown(f'<div class="alert-success">✅ {t}</div>', unsafe_allow_html=True)

    st.markdown("---")
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("💡 View Solutions"): nav("solutions")
    with c2:
        if st.button("⚠️ Risk Level Details"): nav("risk")
    with c3:
        if st.button("📞 Get Help Now"): nav("helpline")


# ── SOLUTIONS ───────────────────────────────
def page_solutions():
    cause = st.session_state.main_cause or "Stress & Mental Health"
    st.markdown(f'<div class="hero" style="padding:32px 24px 24px;"><h1 style="font-size:2.2rem;">💡 Your Recovery Roadmap</h1><p class="sub">Personalized guidance based on your identified cause: <strong>{cause}</strong></p></div>', unsafe_allow_html=True)

    solutions = {
        "Family Problems": {
            "icon": "👨‍👩‍👧",
            "color": "#f59e0b",
            "headline": "Healing Through Family & Communication",
            "steps": [
                ("Open Communication", "Begin honest conversations with family members you trust. It's okay to be vulnerable."),
                ("Family Therapy", "Professional family counselors can mediate difficult conversations and rebuild trust."),
                ("Set Boundaries", "Identify toxic patterns and set healthy emotional boundaries to protect your recovery."),
                ("Create New Memories", "Focus on positive shared activities that strengthen family bonds."),
            ],
            "helpline": "National Family Helpline: 1800-XXX-HELP",
        },
        "Social Pressure": {
            "icon": "🌐",
            "color": "#0ea5e9",
            "headline": "Reclaiming Your Independence",
            "steps": [
                ("Recognize Toxic Environments", "Identify places, people, and situations that trigger drug use."),
                ("Build a Support Circle", "Surround yourself with sober, positive friends who support your recovery."),
                ("Community Groups", "Join local hobby groups, sports teams, or volunteer organizations."),
                ("Practice Assertiveness", "Learn to say NO confidently. Your choices are yours alone."),
            ],
            "helpline": "Social Support Helpline: 1800-XXX-SOCIAL",
        },
        "Stress & Mental Health": {
            "icon": "🧠",
            "color": "#7c3aed",
            "headline": "Healing Your Mind & Body",
            "steps": [
                ("Daily Meditation", "Start with just 10 minutes each morning. Apps like Headspace or Calm can guide you."),
                ("Physical Exercise", "Exercise naturally releases dopamine — the same chemical drugs artificially trigger."),
                ("Professional Therapy", "Cognitive Behavioral Therapy (CBT) is highly effective for addiction linked to mental health."),
                ("Sleep & Routine", "A consistent sleep schedule dramatically reduces cravings and anxiety."),
            ],
            "helpline": "Mental Health Helpline: 1800-XXX-MIND",
        },
        "Financial / Work Issues": {
            "icon": "💼",
            "color": "#84cc16",
            "headline": "Building Stability & Security",
            "steps": [
                ("Financial Counseling", "Many nonprofits offer free financial guidance to help you rebuild stability."),
                ("One Goal at a Time", "Break large problems into small, achievable daily goals to reduce overwhelm."),
                ("Employment Support", "Government and NGO programs offer job placement services for those in recovery."),
                ("Reduce Spending Triggers", "Track your finances and identify spending linked to drug use."),
            ],
            "helpline": "Financial Aid Helpline: 1800-XXX-WORK",
        },
        "Peer Influence": {
            "icon": "👥",
            "color": "#f43f5e",
            "headline": "Choosing Your Circle Wisely",
            "steps": [
                ("Distance from Peer Groups", "Gradually reduce contact with friends who use drugs or pressure you."),
                ("Find New Hobbies", "Join sports clubs, arts groups, or skill classes to meet positive people."),
                ("Peer Counseling", "Talk to a counselor who specializes in peer influence and social pressure."),
                ("Rehearse Saying No", "Practice refusal scripts so you're prepared in real social situations."),
            ],
            "helpline": "Peer Support Helpline: 1800-XXX-PEER",
        },
    }

    sol = solutions.get(cause, solutions["Stress & Mental Health"])

    st.markdown(f'<div class="card" style="border-top:3px solid {sol["color"]};">', unsafe_allow_html=True)
    st.markdown(f'<div style="font-size:3rem; text-align:center;">{sol["icon"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<h2 style="color:{sol["color"]}; text-align:center; margin:12px 0;">{sol["headline"]}</h2>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    for i, (title, desc) in enumerate(sol["steps"], 1):
        st.markdown(f"""<div class="card" style="border-left: 3px solid {sol['color']}; padding-left:24px;">
        <h4 style="color:{sol['color']}; margin-bottom:6px;">Step {i}: {title}</h4>
        <p style="color:#94a3b8;">{desc}</p>
        </div>""", unsafe_allow_html=True)

    st.markdown(f'<div class="alert-info">📞 <strong>Specialized Helpline:</strong> {sol["helpline"]}</div>', unsafe_allow_html=True)


# ── RISK LEVEL ──────────────────────────────
def page_risk():
    risk = st.session_state.risk_level or "Moderate Risk"
    st.markdown('<div class="hero" style="padding:32px 24px 24px;"><h1 style="font-size:2.2rem;">⚠️ Risk Level Analysis</h1><p class="sub">Understanding your current addiction risk and what it means for your future.</p></div>', unsafe_allow_html=True)

    risk_data = {
        "Low Risk": {
            "class": "risk-low", "emoji": "🟢", "color": "#16a34a",
            "desc": "You show early warning signs of drug dependency. While the situation is not yet critical, taking action now prevents escalation.",
            "consequences": ["Risk of developing physical dependence if use continues", "Potential impact on mental clarity and mood", "Relationships may be affected over time"],
            "action": "Take preventive action: speak with a counselor and develop healthy habits now.",
        },
        "Moderate Risk": {
            "class": "risk-mod", "emoji": "🟡", "color": "#d97706",
            "desc": "Significant dependency patterns are present. Your health, relationships, and responsibilities are at real risk.",
            "consequences": ["Withdrawal symptoms may occur if you stop", "Work performance and finances likely affected", "Family and social relationships under strain", "Mental health deterioration is possible"],
            "action": "Seek professional support. Consider a rehabilitation program and talk to a doctor.",
        },
        "High Risk": {
            "class": "risk-high", "emoji": "🔴", "color": "#dc2626",
            "desc": "Severe addiction indicators detected. Immediate professional intervention is strongly recommended.",
            "consequences": ["Serious organ damage (liver, heart, brain)", "High risk of overdose", "Severe mental health disorders", "Loss of employment and housing", "Legal problems are likely", "Family breakdown"],
            "action": "Please call a helpline or visit a rehabilitation center TODAY. You need and deserve professional help.",
        },
    }

    rd = risk_data[risk]
    st.markdown(f'<div class="card" style="text-align:center;">', unsafe_allow_html=True)
    st.markdown(f'<div style="font-size:4rem; margin:8px 0;">{rd["emoji"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<span class="risk-badge {rd["class"]}">{risk}</span>', unsafe_allow_html=True)
    st.markdown(f'<p style="color:#94a3b8; margin-top:16px; max-width:560px; margin-inline:auto;">{rd["desc"]}</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("#### ⚡ Potential Consequences of Continued Use")
    for c in rd["consequences"]:
        st.markdown(f'<div class="alert-danger">❌ {c}</div>', unsafe_allow_html=True)

    st.markdown(f'<div class="alert-warn">🎯 <strong>Recommended Action:</strong> {rd["action"]}</div>', unsafe_allow_html=True)

    if risk == "High Risk":
        if st.button("🏥 Find Rehabilitation Support"): nav("rehab")
    if st.button("📞 Call Helpline Now"): nav("helpline")


# ── HEALTHY HABITS ──────────────────────────
def page_habits():
    st.markdown('<div class="hero" style="padding:32px 24px 24px;"><h1 style="font-size:2.2rem;">🌿 Healthy Habit Recommendations</h1><p class="sub">Replace harmful patterns with powerful daily habits that support your recovery.</p></div>', unsafe_allow_html=True)

    habits = [
        ("🏃", "Exercise", "#0d9488", "30 minutes of walking, jogging, or any physical activity naturally boosts dopamine — the same chemical drugs artificially stimulate. Exercise is one of the most effective anti-craving tools available."),
        ("🧘", "Meditation", "#7c3aed", "Just 10 minutes of daily mindfulness meditation reduces cravings, anxiety, and stress. Start with guided apps like Headspace, Calm, or Insight Timer."),
        ("⚽", "Sports", "#0ea5e9", "Team sports build community, discipline, and natural highs. Football, basketball, swimming — find what excites you and join a local club."),
        ("📚", "Reading", "#f59e0b", "Reading keeps your mind occupied, reduces boredom (a major trigger), and builds knowledge. Start with 20 pages a day."),
        ("🤝", "Social Activities", "#f43f5e", "Healthy social connections are protective. Volunteer, join groups, attend community events, and build a sober support network."),
        ("🎨", "Skill Learning", "#84cc16", "Learning a new skill — cooking, coding, music, art — creates a sense of purpose and achievement that helps fill the void left by addiction."),
        ("🛌", "Quality Sleep", "#06b6d4", "Consistent sleep (7–9 hours) regulates mood and reduces cravings dramatically. Create a bedtime routine and avoid screens before sleep."),
        ("📓", "Journaling", "#a855f7", "Writing your thoughts and feelings helps process emotions without turning to substances. Track your progress and celebrate every win."),
    ]

    for i in range(0, len(habits), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if i + j < len(habits):
                icon, name, color, desc = habits[i+j]
                with col:
                    st.markdown(f"""<div class="card" style="border-top:3px solid {color};">
                    <div style="font-size:2.5rem; margin-bottom:10px;">{icon}</div>
                    <h3 style="color:{color}; margin-bottom:8px;">{name}</h3>
                    <p style="color:#94a3b8; font-size:.92rem;">{desc}</p>
                    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="alert-success">🌟 <strong>Pro Tip:</strong> Start with just ONE new habit this week. Small consistent changes outperform drastic overnight transformations.</div>', unsafe_allow_html=True)


# ── RECOVERY DIET ────────────────────────────
def page_diet():
    st.markdown('<div class="hero" style="padding:32px 24px 24px;"><h1 style="font-size:2.2rem;">🥗 Health Recovery Nutrition</h1><p class="sub">Your body has been through a lot. The right foods can accelerate healing and reduce cravings.</p></div>', unsafe_allow_html=True)

    categories = [
        {
            "icon": "🍎", "title": "Fruits & Antioxidants", "color": "#f43f5e",
            "foods": ["Berries (blueberry, strawberry)", "Oranges & Citrus fruits", "Mango", "Papaya", "Pomegranate"],
            "benefit": "Rich in antioxidants that repair oxidative damage caused by drug use. Vitamin C boosts immune function and helps the liver detoxify.",
        },
        {
            "icon": "🥦", "title": "Vegetables", "color": "#84cc16",
            "foods": ["Spinach & Leafy greens", "Broccoli", "Carrots", "Sweet potato", "Beets"],
            "benefit": "Packed with B-vitamins, magnesium, and folate — nutrients that drugs deplete. Beets support liver regeneration directly.",
        },
        {
            "icon": "🥚", "title": "Protein Foods", "color": "#f59e0b",
            "foods": ["Eggs", "Lean chicken & Turkey", "Fish (salmon, tuna)", "Lentils & Beans", "Greek yogurt"],
            "benefit": "Protein provides amino acids — building blocks for neurotransmitters like dopamine and serotonin that addiction disrupts.",
        },
        {
            "icon": "💧", "title": "Hydration", "color": "#0ea5e9",
            "foods": ["8–10 glasses of water daily", "Herbal teas (chamomile, green tea)", "Coconut water", "Fresh fruit juices (no sugar added)", "Electrolyte drinks"],
            "benefit": "Drugs severely dehydrate the body and kidneys. Proper hydration flushes toxins, reduces cravings, and restores kidney function.",
        },
        {
            "icon": "🌾", "title": "Whole Grains", "color": "#7c3aed",
            "foods": ["Oats", "Brown rice", "Quinoa", "Whole wheat bread", "Barley"],
            "benefit": "Complex carbohydrates stabilize blood sugar — preventing mood swings and cravings. They also support sustained energy without spikes.",
        },
        {
            "icon": "🥜", "title": "Healthy Fats", "color": "#0d9488",
            "foods": ["Almonds & Walnuts", "Avocado", "Olive oil", "Chia seeds", "Flaxseeds"],
            "benefit": "Omega-3 fatty acids in nuts and seeds repair brain cell membranes damaged by long-term drug use and reduce inflammation.",
        },
    ]

    for cat in categories:
        st.markdown(f'<div class="card" style="border-left:4px solid {cat["color"]};">', unsafe_allow_html=True)
        c1, c2 = st.columns([1, 2])
        with c1:
            st.markdown(f'<div style="font-size:3rem; text-align:center;">{cat["icon"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<h3 style="color:{cat["color"]}; text-align:center;">{cat["title"]}</h3>', unsafe_allow_html=True)
            for food in cat["foods"]:
                st.markdown(f'<p style="color:#e2e8f0; font-size:.9rem;">• {food}</p>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div style="background:#334155; border-radius:10px; padding:16px; margin-top:12px;">', unsafe_allow_html=True)
            st.markdown(f'<p style="color:#94a3b8; font-size:.92rem;"><strong style="color:{cat["color"]};">Why it helps:</strong> {cat["benefit"]}</p>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)


# ── REHABILITATION ────────────────────────────
def page_rehab():
    st.markdown('<div class="hero" style="padding:32px 24px 24px;"><h1 style="font-size:2.2rem;">🏥 Rehabilitation Support</h1><p class="sub">Professional rehabilitation is the most effective path to long-term recovery. You don\'t have to do this alone.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="alert-warn">⭐ <strong>Important:</strong> If your risk level is High, please do not attempt to quit drugs alone. Medical supervision is essential to safely manage withdrawal.</div>', unsafe_allow_html=True)

    rehab_types = [
        ("🏠", "Inpatient Rehabilitation", "#f43f5e", "Residential programs where you live at the facility for 28–90 days. Ideal for high addiction levels requiring 24/7 medical support and structured environment."),
        ("🚶", "Outpatient Programs", "#0ea5e9", "Attend therapy sessions during the day and return home each evening. Suitable for moderate risk with strong home support systems."),
        ("💊", "Medical Detox", "#f59e0b", "Medically supervised withdrawal management with medications to safely reduce physical dependency and manage withdrawal symptoms."),
        ("🧠", "Cognitive Behavioral Therapy", "#7c3aed", "Evidence-based therapy that helps identify and change negative thought patterns and behaviors that fuel addiction."),
        ("👥", "Support Groups", "#0d9488", "Groups like Narcotics Anonymous (NA) provide peer support, accountability, and community from people who understand your experience."),
        ("🌿", "Holistic Therapy", "#84cc16", "Combines yoga, meditation, art therapy, and nutrition to heal the whole person — mind, body, and spirit."),
    ]

    for i in range(0, len(rehab_types), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if i + j < len(rehab_types):
                icon, name, color, desc = rehab_types[i+j]
                with col:
                    st.markdown(f"""<div class="card" style="border-top:3px solid {color};">
                    <div style="font-size:2rem; margin-bottom:8px;">{icon}</div>
                    <h3 style="color:{color}; margin-bottom:8px;">{name}</h3>
                    <p style="color:#94a3b8; font-size:.9rem;">{desc}</p>
                    </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("#### 📋 How to Find Help")
    steps = [
        ("Call a helpline", "A counselor will assess your situation and recommend the right level of care."),
        ("Get a medical assessment", "A doctor or addiction specialist evaluates your physical dependency."),
        ("Choose a program", "Based on your needs, you'll be matched with inpatient, outpatient, or community care."),
        ("Begin treatment", "Start your structured recovery plan with professional support at every step."),
        ("Aftercare planning", "Develop a long-term plan including support groups, therapy, and healthy habits."),
    ]
    for i, (title, desc) in enumerate(steps, 1):
        st.markdown(f'<div class="card" style="border-left:3px solid #0d9488; display:flex; gap:16px; padding:16px 20px;">', unsafe_allow_html=True)
        st.markdown(f'<div style=""><span style="background:#0d9488; color:#fff; border-radius:50%; padding:4px 10px; font-weight:700; font-size:1rem;">{i}</span> <strong style="color:#e2e8f0; margin-left:10px;">{title}</strong><br><span style="color:#94a3b8; font-size:.9rem; margin-left:34px; display:block;">{desc}</span></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    if st.button("📞 Contact Helpline Now"): nav("helpline")


# ── HELPLINE ─────────────────────────────────
def page_helpline():
    st.markdown('<div class="hero" style="padding:48px 24px 36px;"><h1 style="font-size:2.5rem;">📞 You Are Not Alone</h1><p class="sub" style="font-size:1.2rem;">Our support team is here for you — 24 hours a day, 7 days a week. Reaching out is the bravest thing you can do.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="card" style="text-align:center; border:2px solid #0d9488;">', unsafe_allow_html=True)
    st.markdown('<p style="color:#94a3b8; margin-bottom:4px; font-size:1rem;">National Drug Addiction Helpline</p>', unsafe_allow_html=True)
    st.markdown('<div class="helpline-big">1800-11-0031</div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#94a3b8;">Toll-free · Confidential · Available 24/7</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    helplines = [
        ("🇮🇳", "India – NIMHANS", "080-46110007", "National Institute of Mental Health and Neurosciences"),
        ("🌍", "International – AA", "+1-212-870-3400", "Alcoholics/Narcotics Anonymous International"),
        ("💬", "Crisis Text Line", "Text HOME to 741741", "Free crisis counseling via text message"),
        ("🧠", "Mental Health Support", "1800-599-0019 (iCall)", "Psychological counseling and referrals"),
        ("👨‍👩‍👧", "Family Support", "1800-180-8585", "Help for families of people with addiction"),
        ("🚑", "Emergency", "112 / 108", "If in immediate danger or medical emergency"),
    ]

    for i in range(0, len(helplines), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if i + j < len(helplines):
                flag, name, number, desc = helplines[i+j]
                with col:
                    st.markdown(f"""<div class="card">
                    <div style="font-size:2rem; margin-bottom:6px;">{flag}</div>
                    <h4 style="color:#0d9488; margin-bottom:4px;">{name}</h4>
                    <p style="color:#fff; font-size:1.2rem; font-weight:700; margin:6px 0;">{number}</p>
                    <p style="color:#94a3b8; font-size:.85rem;">{desc}</p>
                    </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div class="card" style="text-align:center; background:linear-gradient(135deg,#0d948818,#7c3aed18); border:1px solid #0d9488;">
      <h3 style="color:#fff; margin-bottom:12px;">💌 You Are Worthy of Recovery</h3>
      <p style="color:#94a3b8; max-width:500px; margin:auto; line-height:1.7;">
        Addiction is not a moral failure — it is a medical condition. Millions of people have walked this path before you and found freedom. 
        Every step you take toward recovery, no matter how small, is a victory. We believe in you.
      </p>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  ROUTER
# ─────────────────────────────────────────────
def main():
    if not st.session_state.logged_in:
        page_login()
        return

    render_navbar()

    page = st.session_state.page
    if page == "home":        page_home()
    elif page == "assessment": page_assessment()
    elif page == "analysis":   page_analysis()
    elif page == "solutions":  page_solutions()
    elif page == "risk":       page_risk()
    elif page == "habits":     page_habits()
    elif page == "diet":       page_diet()
    elif page == "rehab":      page_rehab()
    elif page == "helpline":   page_helpline()
    else:                      page_home()

    # Footer
    st.markdown("""
    <div style="text-align:center; padding:32px 0 8px; border-top:1px solid #334155; margin-top:48px;">
      <p style="color:#475569; font-size:.85rem;">🌱 HopeGuide · Free · Confidential · Non-commercial · Made with care for those seeking recovery</p>
      <p style="color:#334155; font-size:.75rem; margin-top:4px;">This tool provides educational support only and is not a substitute for professional medical advice.</p>
    </div>
    """, unsafe_allow_html=True)

main()
