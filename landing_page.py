import streamlit as st

import auth_pages


ICONS = {
    "spark": '<path d="m12 3 1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2L12 3Z"/><path d="m19 14 1.1 2.9L23 18l-2.9 1.1L19 22l-1.1-2.9L15 18l2.9-1.1L19 14Z"/>',
    "document": '<path d="M7 3h7l5 5v13H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2Z"/><path d="M14 3v6h6M9 13h7M9 17h7"/>',
    "chat": '<path d="M20 11.5a7.5 7.5 0 0 1-8 7.5 8.8 8.8 0 0 1-3.5-.7L4 20l1.3-3.6A7.2 7.2 0 0 1 4 12c0-4.1 3.6-7.5 8-7.5s8 3.1 8 7Z"/><path d="M8 12h.01M12 12h.01M16 12h.01"/>',
    "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3"/>',
    "chart": '<path d="M4 19V5M4 19h17"/><path d="m7 15 4-4 3 2 6-7"/><path d="M17 6h3v3"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "upload": '<path d="M12 16V4m0 0L7 9m5-5 5 5"/><path d="M5 14v5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-5"/>',
    "mode": '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M3 9h18M9 9v11"/>',
    "check": '<path d="m5 12 4 4L19 6"/>',
    "bolt": '<path d="m13 2-3 9h7l-6 11 2-9H6l7-11Z"/>',
    "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v17H6.5A2.5 2.5 0 0 0 4 22V5.5Z"/><path d="M4 18a2 2 0 0 1 2-2h14"/>',
    "arrow": '<path d="M5 12h14m-6-6 6 6-6 6"/>',
}

FEATURES = [
    (
        "spark",
        "AI-powered interviews",
        "Practise with role-aware questions designed around the position you want.",
        ["Questions tailored to your target role", "One question at a time"],
    ),
    (
        "document",
        "Resume analysis",
        "Turn your experience, projects, and skills into more relevant practice.",
        ["Upload a PDF resume", "Questions grounded in your experience"],
    ),
    (
        "chat",
        "Text-based interviews",
        "Take your time to shape a clear answer, then review useful feedback.",
        ["Answer at your own pace", "Review feedback for each response"],
    ),
    (
        "video",
        "Video interview practice",
        "Rehearse speaking your answers in an interviewer-led video experience.",
        ["Practise out loud", "Build familiarity with interview flow"],
    ),
    (
        "chart",
        "Performance scorecard",
        "Understand your performance with a score and question-by-question notes.",
        ["See strengths and gaps", "Review feedback by answer"],
    ),
    (
        "target",
        "Personalized next steps",
        "Use resume skill gaps to focus your preparation and choose what to practise next.",
        ["Spot skills to develop", "Get a project idea to build"],
    ),
]

STEPS = [
    ("01", "Enter your details", "Share your name and the role you are preparing for."),
    ("02", "Upload your resume", "Add a text-based PDF so questions can reflect your experience."),
    ("03", "Choose your mode", "Pick a text interview or video interview."),
    ("04", "Take the interview", "Answer three short questions based on your role and resume."),
    ("05", "Review your scorecard", "See your score, feedback, skill gaps, and a project idea."),
]

BENEFITS = [
    ("target", "Made for your goals", "Practise for the role you are applying for, not a generic interview."),
    ("bolt", "Feedback right away", "Understand what worked and what you could make clearer."),
    ("document", "Grounded in your resume", "Use your own projects and experience as interview context."),
    ("video", "A more realistic rehearsal", "Prepare with text or practise answering aloud in video mode."),
    ("chart", "Clear skill gaps", "See areas to explore and practical suggestions for next steps."),
    ("book", "Learn by practising", "Repeat the process and build confidence one answer at a time."),
]


# Return a small, decorative line icon using an inline SVG.
def icon(name, extra_class=""):
    path = ICONS.get(name, ICONS["spark"])
    return (
        f'<span class="lp-icon {extra_class}" aria-hidden="true">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'
        f"{path}</svg></span>"
    )


# Build a reusable feature or benefit card from trusted page copy.
def info_card(name, title, description, bullets=None, class_name=""):
    lines = ""
    if bullets:
        lines = '<ul class="lp-card-list">' + "".join(
            f"<li>{icon('check')}<span>{item}</span></li>" for item in bullets
        ) + "</ul>"
    return (
        f'<article class="lp-card {class_name}">'
        f"{icon(name)}"
        f'<h3>{title}</h3><p>{description}</p>{lines}</article>'
    )


# Add the page-only design system without changing dashboard styling.
def add_landing_styles():
    st.markdown(
        """
        <div class="landing-page" aria-hidden="true"></div>
        <style>
        :root { scroll-behavior: smooth; }
        body:has(.landing-page) [data-testid="stMainBlockContainer"] {
            max-width: 1240px; padding: 1.15rem 2.2rem 4rem;
        }
        body:has(.landing-page) [data-testid="stSidebar"] { display: none; }
        body:has(.landing-page) .stApp {
            background:
              radial-gradient(ellipse at 82% 17%, rgba(37,99,235,.10), transparent 34%),
              linear-gradient(180deg, #f8faff 0%, #fff 60%, #f5f8ff 100%);
            color: #14213d;
        }
        body:has(.landing-page) [data-testid="stHeader"] { background: transparent; }
        .lp-brand { display:flex; align-items:center; gap:10px; color:#14213d;
            font-size:1.04rem; font-weight:750; letter-spacing:-.03em; padding:.35rem 0; }
        .lp-logo { display:grid; place-items:center; width:38px; height:38px;
            border-radius:12px; color:#fff; background:linear-gradient(145deg,#3b82f6,#1d4ed8);
            box-shadow:0 7px 16px rgba(37,99,235,.24); }
        .lp-logo svg { width:22px; height:22px; }
        .lp-logo .lp-icon { width:22px; height:22px; color:#fff; background:transparent; }
        .lp-nav { display:flex; align-items:center; justify-content:center; gap:clamp(12px,2.3vw,30px);
            min-height:42px; white-space:nowrap; }
        .lp-nav a, .lp-footer-links a { color:#52617a; text-decoration:none; font-size:.86rem;
            font-weight:550; transition:color .18s ease; }
        .lp-nav a:hover, .lp-footer-links a:hover { color:#2563eb; }
        .st-key-lp_header_start button, .st-key-lp_hero_start button,
        .st-key-lp_cta_start button {
            border:0!important; color:#fff!important; background:#2563eb!important;
            border-radius:11px!important; font-weight:650!important;
            box-shadow:0 8px 18px rgba(37,99,235,.20)!important;
            transition:transform .18s ease, box-shadow .18s ease!important;
        }
        .st-key-lp_header_start button:hover, .st-key-lp_hero_start button:hover,
        .st-key-lp_cta_start button:hover { transform:translateY(-2px); box-shadow:0 12px 24px rgba(37,99,235,.28)!important; }
        .st-key-lp_demo_start button { color:#2563eb!important; background:#fff!important;
            border:1px solid #dbe5f3!important; border-radius:11px!important; font-weight:650!important; }
        .st-key-lp_demo_start button:hover { border-color:#93b4f7!important; color:#1d4ed8!important; }
        .lp-hero { position:relative; padding:5.1rem 0 5.4rem; display:grid;
            grid-template-columns:1.04fr .96fr; gap:4.5rem; align-items:center; }
        .lp-eyebrow { display:inline-flex; align-items:center; gap:8px; border:1px solid #dbeafe;
            background:#eff6ff; color:#1d4ed8; border-radius:999px; padding:7px 12px;
            font-size:.78rem; font-weight:700; letter-spacing:.02em; }
        .lp-eyebrow .lp-icon { width:16px; height:16px; }
        .lp-hero-copy h1 { margin:19px 0 18px; max-width:650px; color:#14213d;
            font-size:clamp(2.6rem,5vw,4.5rem); line-height:1.04; letter-spacing:-.065em; font-weight:780; }
        .lp-hero-copy h1 span { color:#2563eb; }
        .lp-lead { max-width:560px; margin:0; color:#52617a; font-size:1.12rem; line-height:1.8; }
        .lp-hero-note { display:flex; align-items:center; gap:9px; color:#64748b; font-size:.83rem; margin-top:1.3rem; }
        .lp-hero-note .lp-icon { width:17px; height:17px; color:#2563eb; }
        .lp-hero-copy { padding:4.7rem 0 5.1rem; }
        .lp-explore { color:#334155; text-decoration:none; font-size:.9rem; font-weight:650;
            display:inline-flex; align-items:center; gap:9px; padding:.7rem 0; }
        .lp-explore:hover { color:#2563eb; }
        .lp-visual { position:relative; min-height:410px; display:flex; justify-content:center; align-items:center; }
        .lp-orb { position:absolute; width:340px; height:340px; border-radius:50%;
            background:radial-gradient(circle at 35% 30%,#dbeafe 0,#eaf1ff 42%,rgba(219,234,254,.15) 70%); }
        .lp-ui { position:relative; z-index:1; width:min(100%,470px); border:1px solid rgba(218,228,245,.95);
            background:rgba(255,255,255,.92); border-radius:22px; padding:20px;
            box-shadow:0 24px 70px rgba(30,64,125,.15); transform:rotate(-1deg); }
        .lp-ui-top { display:flex; align-items:center; justify-content:space-between; padding-bottom:16px;
            border-bottom:1px solid #edf1f7; color:#14213d; font-weight:700; font-size:.91rem; }
        .lp-live { display:flex; align-items:center; gap:6px; color:#16a36a; font-size:.72rem; font-weight:650; }
        .lp-live i { width:7px; height:7px; border-radius:50%; background:#20bd7a; box-shadow:0 0 0 4px #e6f8ef; }
        .lp-call { display:flex; gap:14px; align-items:center; margin:17px 0; padding:14px;
            border-radius:15px; background:linear-gradient(120deg,#eff6ff,#f7f9ff); }
        .lp-avatar { width:63px; height:63px; flex:none; display:grid; place-items:center;
            border-radius:18px; color:#fff; font-size:1.35rem; font-weight:750;
            background:radial-gradient(circle at 40% 27%,#bfdbfe 0,#60a5fa 40%,#3159bc 100%);
            box-shadow:inset 0 -7px 16px rgba(30,64,175,.22); }
        .lp-call strong { display:block; font-size:.9rem; color:#14213d; }
        .lp-call span { display:block; color:#73809a; font-size:.75rem; margin-top:4px; }
        .lp-wave { height:20px; display:flex; align-items:center; gap:3px; margin-top:8px; }
        .lp-wave i { display:block; width:3px; border-radius:5px; background:#4d7dec; }
        .lp-wave i:nth-child(3n+1){height:8px}.lp-wave i:nth-child(3n+2){height:15px}
        .lp-wave i:nth-child(3n){height:11px}
        .lp-question { color:#697791; text-transform:uppercase; font-weight:750; letter-spacing:.09em;
            font-size:.64rem; margin:18px 0 7px; }
        .lp-question-text { margin:0; color:#172541; font-size:.91rem; line-height:1.55; font-weight:620; }
        .lp-bottom-row { display:grid; grid-template-columns:1fr 1fr; gap:11px; margin-top:15px; }
        .lp-mini { border:1px solid #edf1f7; border-radius:13px; padding:12px; }
        .lp-mini-label { color:#73809a; font-size:.68rem; }
        .lp-mini-value { margin-top:7px; color:#14213d; font-weight:760; font-size:.95rem; }
        .lp-score { display:inline-flex; align-items:center; gap:7px; color:#2563eb; }
        .lp-score-ring { width:27px; height:27px; border-radius:50%; display:grid; place-items:center;
            border:3px solid #bfdbfe; border-right-color:#2563eb; font-size:.54rem; }
        .lp-float { position:absolute; z-index:2; right:-8px; bottom:34px; padding:12px 15px;
            border:1px solid #e4ecf8; border-radius:13px; background:#fff;
            box-shadow:0 12px 30px rgba(30,64,125,.12); display:flex; gap:10px; align-items:center; }
        .lp-float .lp-icon { color:#2563eb; background:#eff6ff; }
        .lp-float strong { display:block; color:#14213d; font-size:.77rem; }
        .lp-float span { display:block; color:#77839a; font-size:.68rem; margin-top:2px; }
        .lp-section { padding:5.2rem 0; scroll-margin-top:28px; }
        .lp-features-head { padding-bottom:1.5rem; }
        .lp-section-tint { margin:0 -4vw; padding:5.2rem 4vw; background:#f4f7fd; border-top:1px solid #edf2fa; border-bottom:1px solid #edf2fa; }
        .lp-section-head { text-align:center; max-width:720px; margin:0 auto 2.8rem; }
        .lp-kicker { color:#2563eb; text-transform:uppercase; font-size:.73rem; font-weight:750; letter-spacing:.13em; }
        .lp-section-head h2, .lp-why-copy h2 { color:#14213d; font-size:clamp(1.9rem,3.2vw,2.75rem);
            line-height:1.16; letter-spacing:-.045em; margin:12px 0; font-weight:760; }
        .lp-section-head p, .lp-why-copy p { color:#64748b; line-height:1.75; margin:0; }
        .lp-icon { display:inline-grid; place-items:center; flex:none; width:43px; height:43px;
            color:#2563eb; background:#eff6ff; border-radius:13px; }
        .lp-icon svg { width:22px; height:22px; }
        .lp-card-grid { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:17px; }
        .lp-card { height:100%; min-height:205px; box-sizing:border-box; background:#fff;
            border:1px solid #e7edf6; border-radius:17px; padding:23px;
            box-shadow:0 5px 18px rgba(20,33,61,.035); transition:transform .2s ease, box-shadow .2s ease, border-color .2s ease; }
        .lp-card:hover { transform:translateY(-4px); border-color:#cfe0ff; box-shadow:0 16px 32px rgba(20,60,130,.09); }
        .lp-card h3 { margin:17px 0 8px; font-size:1.01rem; color:#14213d; letter-spacing:-.02em; }
        .lp-card p { margin:0; color:#687790; font-size:.88rem; line-height:1.65; }
        .lp-card-list { list-style:none; padding:13px 0 0; margin:0; display:grid; gap:7px; }
        .lp-card-list li { display:flex; align-items:center; gap:7px; color:#52617a; font-size:.77rem; }
        .lp-card-list .lp-icon { width:15px; height:15px; color:#26805d; background:transparent; }
        .lp-card-list .lp-icon svg { width:15px; height:15px; }
        .lp-steps { position:relative; display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:15px; }
        .lp-step { position:relative; padding:22px 18px; border-radius:16px; background:#fff;
            border:1px solid #e7edf6; min-height:190px; }
        .lp-step-no { display:grid; place-items:center; width:40px; height:40px; border-radius:13px;
            background:#eff6ff; color:#2563eb; font-weight:800; font-size:.81rem; }
        .lp-step h3 { color:#14213d; font-size:.93rem; margin:18px 0 8px; }
        .lp-step p { color:#687790; font-size:.81rem; line-height:1.6; margin:0; }
        .lp-why { display:grid; grid-template-columns:.75fr 1.25fr; gap:4rem; align-items:center; }
        .lp-why-copy { padding:1rem 0; }
        .lp-why-copy h2 { font-size:clamp(2rem,3.2vw,2.8rem); }
        .lp-stat-band { display:grid; grid-template-columns:repeat(4,1fr); gap:1px; overflow:hidden;
            border:1px solid #e5ecf7; border-radius:18px; background:#e5ecf7; margin:2rem 0 1rem; }
        .lp-stat { text-align:center; background:#fff; padding:25px 12px; }
        .lp-stat strong { display:block; color:#2563eb; font-size:1.55rem; letter-spacing:-.04em; }
        .lp-stat span { display:block; margin-top:6px; color:#64748b; font-size:.78rem; }
        .lp-stat-note { text-align:center; color:#8a96aa; font-size:.7rem; }
        .lp-cta { position:relative; overflow:hidden; padding:3.8rem 2rem; text-align:center; border-radius:25px;
            color:#fff; background:linear-gradient(115deg,#1d4ed8 0%,#2563eb 52%,#4f7ff0 100%);
            box-shadow:0 20px 45px rgba(37,99,235,.22); }
        .lp-cta:before, .lp-cta:after { content:""; position:absolute; border:1px solid rgba(255,255,255,.13); border-radius:50%; width:260px; height:260px; }
        .lp-cta:before { top:-180px; left:8%; }.lp-cta:after { bottom:-205px; right:8%; width:330px; height:330px; }
        .lp-cta h2 { position:relative; z-index:1; color:#fff; font-size:clamp(1.8rem,3.6vw,2.65rem); letter-spacing:-.045em; margin:0 0 12px; }
        .lp-cta p { position:relative; z-index:1; max-width:650px; margin:0 auto 23px; color:#e4edff; line-height:1.7; }
        .st-key-lp_cta_start { position:relative; z-index:1; }
        .st-key-lp_cta_start { display:flex; justify-content:center; margin-top:-67px; padding-bottom:34px; }
        .st-key-lp_cta_start button { color:#1d4ed8!important; background:#fff!important; box-shadow:0 8px 20px rgba(10,30,80,.18)!important; }
        .lp-footer { padding:2.4rem 0 0; border-top:1px solid #e8edf5; margin-top:3rem; }
        .lp-footer-main { display:grid; grid-template-columns:1.5fr 1fr 1fr; gap:2.5rem; align-items:start; }
        .lp-footer p { max-width:370px; color:#748198; font-size:.84rem; line-height:1.7; margin:12px 0 0; }
        .lp-footer h4 { color:#14213d; font-size:.8rem; margin:5px 0 13px; }
        .lp-footer-links { display:grid; gap:10px; justify-items:start; }
        .lp-copyright { color:#8b96a8; font-size:.74rem; border-top:1px solid #e8edf5; margin-top:2rem; padding:17px 0 0; }
        @media (max-width: 900px) {
            .lp-steps { grid-template-columns:repeat(3,minmax(0,1fr)); }
            .lp-why { grid-template-columns:1fr; gap:1.5rem; }
            .lp-why-copy { max-width:700px; }
            .lp-float { right:0; }
        }
        @media (max-width: 680px) {
            body:has(.landing-page) [data-testid="stMainBlockContainer"] { padding:.65rem 1rem 2.5rem; }
            .lp-nav { justify-content:flex-start; overflow-x:auto; gap:15px; padding:5px 0; }
            .lp-nav a { font-size:.76rem; }
            .lp-hero-copy { padding:2.8rem 0 1.5rem; }
            .lp-hero-copy h1 { font-size:clamp(2.5rem,12vw,3.7rem); }
            .lp-lead { font-size:1rem; }
            .lp-visual { min-height:345px; margin:0 -3px; }
            .lp-ui { padding:15px; }
            .lp-float { right:0; bottom:10px; }
            .lp-section { padding:3.7rem 0; }
            .lp-section-tint { margin:0 -1rem; padding:3.7rem 1rem; }
            .lp-card-grid { grid-template-columns:1fr; gap:12px; }
            .lp-card { min-height:0; padding:20px; }
            .lp-steps { grid-template-columns:1fr; }
            .lp-step { min-height:0; display:grid; grid-template-columns:48px 1fr; column-gap:12px; padding:17px; }
            .lp-step-no { grid-row:span 2; }
            .lp-step h3 { margin:1px 0 5px; }
            .lp-stat-band { grid-template-columns:repeat(2,1fr); }
            .lp-footer-main { grid-template-columns:1fr 1fr; gap:1.7rem 1rem; }
            .lp-footer-main > :first-child { grid-column:1 / -1; }
            .lp-cta { padding:3rem 1.2rem; border-radius:20px; }
        }
        @media (prefers-reduced-motion: reduce) {
            :root { scroll-behavior:auto; }
            .lp-card, .lp-nav a, .st-key-lp_header_start button, .st-key-lp_demo_start button,
            .st-key-lp_hero_start button, .st-key-lp_cta_start button { transition:none!important; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# Draw the premium hero-side interview preview using responsive HTML.
def show_product_preview():
    wave = "".join("<i></i>" for _ in range(17))
    st.markdown(
        f"""
        <div class="lp-visual" aria-label="Illustration of the AI interview dashboard">
          <div class="lp-orb"></div>
          <div class="lp-ui">
            <div class="lp-ui-top"><span>Interview practice</span><span class="lp-live"><i></i> Ready</span></div>
            <div class="lp-call">
              <div class="lp-avatar">AI</div>
              <div><strong>Your AI interviewer</strong><span>Personalized for your next role</span><div class="lp-wave">{wave}</div></div>
            </div>
            <div class="lp-question">Question preview · Python Developer</div>
            <p class="lp-question-text">How would you design a reliable API for a growing application?</p>
            <div class="lp-bottom-row">
              <div class="lp-mini"><div class="lp-mini-label">Resume insights</div><div class="lp-mini-value">Skills · Projects · Experience</div></div>
              <div class="lp-mini"><div class="lp-mini-label">Your practice score</div><div class="lp-mini-value lp-score"><span class="lp-score-ring">AI</span> Answer feedback</div></div>
            </div>
          </div>
          <div class="lp-float">{icon('document')}<div><strong>Resume-aware practice</strong><span>Questions tailored to you</span></div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# Open the login page before allowing access to the interview flow.
def open_login():
    st.session_state["page"] = "login"


# Show the landing page and its navigation into the existing interview app.
def show_landing_page():
    add_landing_styles()

    left, middle, right = st.columns([1.45, 4.7, 1.35], vertical_alignment="center")
    with left:
        st.markdown(
            f'<div class="lp-brand"><span class="lp-logo">{icon("spark")}</span>'
            '<span>AI Interviewer</span></div>',
            unsafe_allow_html=True,
        )
    with middle:
        st.markdown(
            '<nav class="lp-nav" aria-label="Main navigation">'
            '<a href="#home">Home</a><a href="#features">Features</a>'
            '<a href="#how-it-works">How It Works</a><a href="#about">About</a>'
            '<a href="#contact">Contact</a></nav>',
            unsafe_allow_html=True,
        )
    with right:
        st.button(
            "Go to Dashboard",
            key="lp_header_start",
            on_click=open_login,
            use_container_width=True,
        )

    copy, preview = st.columns([1.02, 0.98], vertical_alignment="center")
    with copy:
        st.markdown(
            f"""
            <div id="home" class="lp-hero-copy">
            <div class="lp-eyebrow">{icon('spark')} PRACTISE WITH PURPOSE</div>
            <h1>Ace Your Next Interview <span>with AI</span></h1>
            <p class="lp-lead">Practice smarter, improve your confidence, and get personalized feedback with your AI-powered interview partner.</p>
            <div class="lp-hero-note">{icon('check')}Resume-aware questions · Text and video practice</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        start, demo, explore = st.columns(
            [1.05, 0.8, 0.95], vertical_alignment="center"
        )
        with start:
            st.button(
                "Start Your Interview",
                key="lp_hero_start",
                type="primary",
                on_click=open_login,
                use_container_width=True,
            )
        with demo:
            st.button(
                "Try Demo",
                key="lp_demo_start",
                on_click=auth_pages.start_demo,
                use_container_width=True,
            )
        with explore:
            st.markdown(
                '<a class="lp-explore" href="#features">Explore Features '
                '<span aria-hidden="true">↓</span></a>',
                unsafe_allow_html=True,
            )
    with preview:
        show_product_preview()

    show_features()
    show_how_it_works()
    show_why_choose()
    show_stats()
    show_call_to_action()
    show_footer()


# Present six concise descriptions of the existing interview capabilities.
def show_features():
    st.markdown(
        """
        <section class="lp-section lp-features-head" id="features">
          <div class="lp-section-head"><div class="lp-kicker">Built around your preparation</div>
            <h2>Everything You Need to Prepare for Success</h2>
            <p>One focused place to practise, understand your performance, and plan what to improve next.</p>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )
    for start in range(0, len(FEATURES), 3):
        columns = st.columns(3, gap="medium")
        for column, feature in zip(columns, FEATURES[start:start + 3]):
            with column:
                st.markdown(info_card(*feature), unsafe_allow_html=True)


# Explain the five-step journey from setup to interview feedback.
def show_how_it_works():
    st.markdown(
        """
        <section class="lp-section lp-section-tint" id="how-it-works">
          <div class="lp-section-head"><div class="lp-kicker">A simple path forward</div>
            <h2>Your Interview Preparation in 5 Simple Steps</h2>
            <p>Get from your resume to actionable practice feedback in a clear, guided flow.</p>
          </div>
          <div class="lp-steps">
        """
        + "".join(
            f'<article class="lp-step"><div class="lp-step-no">{number}</div>'
            f"<h3>{title}</h3><p>{description}</p></article>"
            for number, title, description in STEPS
        )
        + "</div></section>",
        unsafe_allow_html=True,
    )


# Describe the practical benefits without promising employment outcomes.
def show_why_choose():
    st.markdown(
        """
        <section class="lp-section" id="about">
          <div class="lp-why">
            <div class="lp-why-copy"><div class="lp-kicker">Why AI Interviewer</div>
              <h2>Prepare Better. Perform Better. Succeed Faster.</h2>
              <p>Make practice more relevant to your goals. Use clear feedback to spot strengths, work on gaps, and approach your next interview with a plan.</p>
            </div>
            <div class="lp-card-grid">
        """
        + "".join(
            info_card(name, title, description, class_name="lp-benefit")
            for name, title, description in BENEFITS
        )
        + "</div></div></section>",
        unsafe_allow_html=True,
    )


# Display product capabilities as facts, not invented company achievements.
def show_stats():
    stats = [
        ("5 min", "A focused practice session"),
        ("2", "Ways to practise"),
        ("360°", "Feedback across your answers"),
        ("You", "Personalized next steps"),
    ]
    st.markdown(
        '<div class="lp-stat-band">'
        + "".join(
            f'<div class="lp-stat"><strong>{value}</strong><span>{label}</span></div>'
            for value, label in stats
        )
        + '</div><div class="lp-stat-note">Describes the product experience; no user or success-rate claims.</div>',
        unsafe_allow_html=True,
    )


# Invite visitors to start the existing interview application.
def show_call_to_action():
    st.markdown(
        """
        <div class="lp-cta" id="contact"><h2>Your Dream Job Starts with Better Preparation.</h2>
            <p>Take the first step towards interview success. Practice with AI, understand your strengths, and improve your skills.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.button(
        "Start Practicing Now",
        key="lp_cta_start",
        type="primary",
        on_click=open_login,
    )


# Finish the page with product context and working section links.
def show_footer():
    st.markdown(
        f"""
        <footer class="lp-footer">
          <div class="lp-footer-main">
            <div><div class="lp-brand"><span class="lp-logo">{icon('spark')}</span>
              <span>AI Interviewer</span></div>
              <p>A focused practice partner to help you prepare smarter, understand your strengths, and keep improving.</p>
            </div>
            <div><h4>Explore</h4><div class="lp-footer-links">
              <a href="#features">Features</a><a href="#how-it-works">How It Works</a>
              <a href="#about">About</a><a href="#contact">Contact</a>
            </div></div>
            <div><h4>Get started</h4><div class="lp-footer-links">
              <a href="#home">Back to top ↑</a><a href="#features">Interview features</a>
              <a href="#how-it-works">Your preparation steps</a>
            </div></div>
          </div>
          <div class="lp-copyright">© 2026 AI Interviewer. Built to help candidates prepare smarter.</div>
        </footer>
        """,
        unsafe_allow_html=True,
    )
