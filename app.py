import html
import time

import streamlit as st
import streamlit.components.v1 as components

import ai_helpers
import avatar
import auth_pages
import landing_page
from utils import clean_one_line, read_resume

E1 = "Please type your name so I know what to call you."
E2 = "Please type the role you are applying for."
E3 = "That file is not a PDF. Please upload your resume as a .pdf file."
E4 = (
    "I couldn't find any text in this PDF. It may be a scanned picture. "
    "Please upload a PDF where you can select and copy the text."
)
E5 = (
    "I couldn't open this PDF. It may be damaged or password-protected. "
    "Please try another file."
)
E6 = "A required API key is missing. Open your .env file, add "
E7 = (
    "The AI could not write your questions right now. Please wait a moment "
    "and click Try again."
)
E8 = (
    "The AI could not score your interview right now. Your answers are kept "
    "for this session. Please wait a moment and click Try again."
)
E9 = (
    "The free avatar minutes for this month are used up. You can still "
    "practise in Text mode."
)
E10 = (
    "The video interviewer could not start right now. You can try again, "
    "or use Text mode."
)
E11 = (
    "The Beyond Presence key was not accepted. Check BEY_API_KEY in your .env file."
)
E12 = (
    "I couldn't get the interview transcript. Please wait a few seconds and "
    "click Try again, or use Text mode."
)
E13 = (
    "I didn't hear any answers in the interview. You can try the video "
    "interview again or use Text mode."
)
E14 = "Please answer at least one question before submitting."
GENERIC_ERROR = "Something went wrong. Please click Start over and try again."
PRIYA_AVATAR = """
<svg viewBox="0 0 48 48" role="img" aria-label="Illustrated portrait of Priya">
  <defs>
    <linearGradient id="priya-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#dbeafe"/><stop offset="1" stop-color="#a7c7ff"/>
    </linearGradient>
    <linearGradient id="priya-shirt" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#3974da"/><stop offset="1" stop-color="#244ca5"/>
    </linearGradient>
  </defs>
  <circle cx="24" cy="24" r="24" fill="url(#priya-bg)"/>
  <path d="M8 48c1-9 7-14 16-14s15 5 16 14" fill="url(#priya-shirt)"/>
  <path d="M13 21c-1-10 4-16 12-16 9 0 12 7 11 17l-2 9H14z" fill="#27324c"/>
  <ellipse cx="24" cy="22" rx="10" ry="12" fill="#d89a78"/>
  <path d="M14 20c1-9 5-13 12-13 5 0 9 3 10 9-4-1-8-4-10-7-2 5-7 8-12 9z" fill="#27324c"/>
  <path d="M20 23h1m6 0h1" stroke="#413333" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M22 29c1.3 1 2.7 1 4 0" fill="none" stroke="#9e4f51" stroke-width="1.4" stroke-linecap="round"/>
  <path d="M17 37c2 2 4 3 7 3s5-1 7-3" fill="none" stroke="#f5c5a5" stroke-width="2"/>
</svg>
"""


# Set the centered page layout and title used throughout the app.
def configure_page():
    st.set_page_config(page_title="AI Interviewer", layout="centered")


# Create the in-memory state for a new browser session.
def initialize_session():
    if "step" not in st.session_state:
        st.session_state["step"] = "name"
        st.session_state["chat"] = []
        st.session_state["greeting_pending"] = True
    st.session_state.setdefault("answers", ["", "", ""])
    if "minutes_left" not in st.session_state:
        with st.spinner("Checking free avatar minutes..."):
            st.session_state["minutes_left"] = avatar.get_minutes_left()


# Remove all session data so the candidate can start again.
def clear_session():
    identity = {
        key: st.session_state[key]
        for key in ("authenticated", "demo_mode", "user_email")
        if key in st.session_state
    }
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state.update(identity)
    st.session_state["page"] = "dashboard"
    st.session_state["step"] = "name"
    st.session_state["chat"] = []
    st.session_state["greeting_pending"] = True
    st.rerun()


# Apply the landing page palette to all existing dashboard screens.
def show_dashboard_styles():
    st.markdown(
        """
        <div class="dashboard-theme" aria-hidden="true"></div>
        <style>
        body:has(.dashboard-theme) .stApp {
            background:radial-gradient(ellipse at 86% 0%,rgba(37,99,235,.07),transparent 30%),
            linear-gradient(180deg,#f7faff 0%,#fff 46%,#f5f8ff 100%);
            color:#14213d;
        }
        body:has(.dashboard-theme) [data-testid="stMainBlockContainer"] {
            max-width:980px; padding:1.2rem 2rem 4rem;
        }
        body:has(.dashboard-theme) [data-testid="stSidebar"] { display:none!important; }
        body:has(.dashboard-theme) [data-testid="stHeader"] { background:transparent; }
        body:has(.dashboard-theme) h1, body:has(.dashboard-theme) h2,
        body:has(.dashboard-theme) h3 { color:#14213d; letter-spacing:-.035em; }
        body:has(.dashboard-theme) p, body:has(.dashboard-theme) label {
            color:#43536d;
        }
        body:has(.dashboard-theme) [data-testid="stCaptionContainer"] {
            color:#71809a;
        }
        body:has(.dashboard-theme) [data-testid="stTextInput"] input,
        body:has(.dashboard-theme) [data-testid="stTextArea"] textarea,
        body:has(.dashboard-theme) [data-testid="stChatInput"] textarea {
            color:#14213d!important; background:#fff!important;
            border:1px solid #dce5f1!important; border-radius:12px!important;
        }
        body:has(.dashboard-theme) [data-testid="stTextInput"] input:focus,
        body:has(.dashboard-theme) [data-testid="stTextArea"] textarea:focus,
        body:has(.dashboard-theme) [data-testid="stChatInput"] textarea:focus {
            border-color:#2563eb!important; box-shadow:0 0 0 2px rgba(37,99,235,.13)!important;
        }
        body:has(.dashboard-theme) [data-testid="stButton"] button,
        body:has(.dashboard-theme) [data-testid="stLinkButton"] a {
            border-radius:11px!important; font-weight:650!important;
            transition:transform .18s ease, box-shadow .18s ease!important;
        }
        body:has(.dashboard-theme) [data-testid="stButton"] button[kind="primary"] {
            color:#fff!important; background:#2563eb!important; border-color:#2563eb!important;
            box-shadow:0 7px 17px rgba(37,99,235,.18)!important;
        }
        body:has(.dashboard-theme) [data-testid="stButton"] button:not([kind="primary"]) {
            color:#2858a9!important; background:#fff!important; border-color:#dbe5f3!important;
        }
        body:has(.dashboard-theme) [data-testid="stButton"] button:hover {
            transform:translateY(-1px); box-shadow:0 8px 18px rgba(37,99,235,.12)!important;
        }
        body:has(.dashboard-theme) [data-testid="stMetric"] {
            background:#fff; border:1px solid #e3ebf7; border-radius:16px;
            padding:16px 18px; box-shadow:0 8px 24px rgba(20,50,100,.045);
        }
        body:has(.dashboard-theme) [data-testid="stMetricValue"] { color:#2563eb; }
        body:has(.dashboard-theme) [data-testid="stExpander"] {
            background:#fff; border:1px solid #e3ebf7; border-radius:14px;
            box-shadow:0 5px 16px rgba(20,50,100,.035);
        }
        body:has(.dashboard-theme) [data-testid="stFileUploader"] section {
            background:#fff; border-color:#dce5f1; border-radius:14px;
        }
        .dashboard-topbar { display:flex; align-items:center; gap:10px; color:#14213d;
            font-weight:760; font-size:1rem; letter-spacing:-.025em; padding:.25rem 0; }
        .dashboard-logo { display:grid; place-items:center; width:38px; height:38px;
            border-radius:12px; color:#fff;
            background:linear-gradient(145deg,#3b82f6,#1d4ed8);
            box-shadow:0 7px 16px rgba(37,99,235,.2); }
        .dashboard-logo svg { width:21px; height:21px; }
        .dashboard-account { display:flex; justify-content:flex-end; align-items:center;
            gap:9px; color:#64748b; font-size:.78rem; min-height:40px; }
        .dashboard-account-badge { border:1px solid #dbeafe; border-radius:999px;
            background:#eff6ff; color:#2454a6; padding:6px 10px; font-weight:650; }
        .conversation-row { display:flex; align-items:flex-start; gap:11px;
            margin:14px 0; width:100%; }
        .conversation-row.user { justify-content:flex-end; }
        .conversation-avatar { width:42px; height:42px; flex:none; overflow:hidden;
            border-radius:50%; box-shadow:0 3px 10px rgba(31,66,130,.13); }
        .conversation-avatar svg { display:block; width:42px; height:42px; }
        .conversation-user-avatar { display:grid; place-items:center; color:#2454a6;
            background:#e8f0ff; font-weight:750; font-size:.85rem; }
        .conversation-content { max-width:min(76%,680px); }
        .conversation-name { margin:1px 0 5px; color:#53627b; font-size:.72rem;
            font-weight:700; letter-spacing:.02em; }
        .conversation-row.user .conversation-name { text-align:right; }
        .conversation-bubble { padding:12px 15px; color:#263750; background:#fff;
            border:1px solid #e3ebf7; border-radius:4px 16px 16px 16px;
            box-shadow:0 5px 15px rgba(20,50,100,.045); line-height:1.65;
            overflow-wrap:anywhere; }
        .conversation-row.user .conversation-bubble {
            color:#fff; background:#2563eb; border-color:#2563eb;
            border-radius:16px 4px 16px 16px; box-shadow:0 6px 15px rgba(37,99,235,.16);
        }
        .conversation-typing { display:flex; align-items:center; gap:9px; color:#64748b; }
        .typing-dots { display:inline-flex; gap:3px; }
        .typing-dots i { display:block; width:5px; height:5px; background:#6790dc;
            border-radius:50%; animation:typing-bounce .85s infinite alternate; }
        .typing-dots i:nth-child(2) { animation-delay:.18s; }
        .typing-dots i:nth-child(3) { animation-delay:.36s; }
        @keyframes typing-bounce { to { opacity:.35; transform:translateY(-3px); } }
        @media (max-width:680px) {
            body:has(.dashboard-theme) [data-testid="stMainBlockContainer"] { padding:.8rem 1rem 3rem; }
            .conversation-content { max-width:84%; }
        }
        @media (prefers-reduced-motion:reduce) {
            .typing-dots i { animation:none; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# Replace the sidebar with a compact account and interview-control top bar.
def show_topbar():
    brand, identity, restart, signout = st.columns(
        [2.4, 2.1, 1.05, 0.9], vertical_alignment="center"
    )
    with brand:
        st.markdown(
            '<div class="dashboard-topbar"><span class="dashboard-logo">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="m12 3 1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2L12 3Z"/>'
            '</svg></span>AI Interviewer</div>',
            unsafe_allow_html=True,
        )
    with identity:
        if st.session_state.get("demo_mode"):
            label = "Demo mode · no account"
        else:
            label = html.escape(st.session_state.get("user_email", "Signed in"))
        st.markdown(
            f'<div class="dashboard-account"><span class="dashboard-account-badge">{label}</span></div>',
            unsafe_allow_html=True,
        )
    with restart:
        if st.session_state["step"] != "name":
            if st.button("Start over", key="dashboard_restart", use_container_width=True):
                clear_session()
    with signout:
        if st.button("Log out", key="dashboard_logout", use_container_width=True):
            auth_pages.log_out()
            st.rerun()
    st.divider()


# Add one message to the visible chat history stored in this session.
def add_chat(who, text):
    st.session_state["chat"].append({"who": who, "text": text})


# Render a single escaped message as a branded Priya or candidate chat bubble.
def show_chat_message(who, text, typing=False):
    safe_text = html.escape(str(text))
    if who == "assistant":
        avatar = f'<span class="conversation-avatar">{PRIYA_AVATAR}</span>'
        name = "Priya · AI interviewer"
        row_class = "assistant"
        if typing:
            safe_text = (
                'Priya is typing... <span class="typing-dots" aria-hidden="true">'
                "<i></i><i></i><i></i></span>"
            )
    else:
        avatar = '<span class="conversation-avatar conversation-user-avatar">Y</span>'
        name = "You"
        row_class = "user"
    bubble_class = "conversation-bubble conversation-typing" if typing else "conversation-bubble"
    markup = (
        f'<div class="conversation-row {row_class}">'
        f"{avatar}<div class=\"conversation-content\"><div class=\"conversation-name\">{name}</div>"
        f'<div class="{bubble_class}">{safe_text}</div></div></div>'
    )
    st.markdown(markup, unsafe_allow_html=True)


# Show Priya's typing state briefly before appending her next chat response.
def add_assistant_with_typing(text):
    placeholder = st.empty()
    placeholder.markdown(
        '<div class="conversation-row assistant">'
        f'<span class="conversation-avatar">{PRIYA_AVATAR}</span>'
        '<div class="conversation-content"><div class="conversation-name">'
        "Priya · AI interviewer</div><div class=\"conversation-bubble conversation-typing\">"
        'Priya is typing... <span class="typing-dots" aria-hidden="true">'
        "<i></i><i></i><i></i></span></div></div></div>",
        unsafe_allow_html=True,
    )
    time.sleep(1.25)
    add_chat("assistant", text)
    placeholder.markdown(
        f'<div class="conversation-row assistant">'
        f'<span class="conversation-avatar">{PRIYA_AVATAR}</span>'
        '<div class="conversation-content"><div class="conversation-name">'
        f"Priya · AI interviewer</div><div class=\"conversation-bubble\">"
        f"{html.escape(str(text))}</div></div></div>",
        unsafe_allow_html=True,
    )


# Draw the saved chat bubbles and the current screen's assistant prompt.
def show_chat(prompt=None):
    for message in st.session_state["chat"]:
        show_chat_message(message["who"], message["text"])
    if prompt:
        show_chat_message("assistant", prompt)


# Show the fixed name-screen validation message when input is blank.
def save_name(value):
    name = clean_one_line(value, 40)
    if not name:
        st.error(E1)
        return
    st.session_state["name"] = name
    add_chat("user", name)
    show_chat_message("user", name)
    add_assistant_with_typing(
        f"Nice to meet you, {name}! Which role are you applying for?"
    )
    st.session_state["step"] = "role"
    st.rerun()


# Collect a candidate name using the chat input.
def show_name_screen():
    st.title("Let's get to know you")
    st.write("Practise a real interview with your AI interviewer. It takes about 5 minutes.")
    minutes = st.session_state["minutes_left"]
    line = "Free avatar minutes left this month: "
    st.write(line + (str(minutes) if minutes is not None else "unknown"))
    if minutes is not None and minutes < 2:
        st.warning(E9)
    if st.session_state.pop("greeting_pending", False):
        add_assistant_with_typing(
            "Hi! I'm Priya, your AI interviewer. What's your name?"
        )
    else:
        show_chat()
    value = st.chat_input("Type your name and press Enter.")
    if value is not None:
        save_name(value)


# Save a candidate's target role and move to resume upload.
def save_role(value):
    role = clean_one_line(value, 60)
    if not role:
        st.error(E2)
        return
    st.session_state["role"] = role
    add_chat("user", role)
    show_chat_message("user", role)
    add_assistant_with_typing("Great. Please upload your resume as a PDF.")
    st.session_state["step"] = "resume"
    st.rerun()


# Collect the role with the next chat input prompt.
def show_role_screen():
    show_chat()
    st.caption("For example: AI Engineer, Software Developer.")
    value = st.chat_input("Type the role, for example AI Engineer.")
    if value is not None:
        save_role(value)


# Run the question request and save the three questions on success.
def generate_questions():
    try:
        with st.spinner("Writing your interview questions..."):
            questions = ai_helpers.make_questions(
                st.session_state["role"], st.session_state["resume_text"]
            )
        st.session_state["questions"] = questions
        st.session_state["question_error"] = ""
        add_assistant_with_typing(
            f"Your 3 questions are ready, {st.session_state['name']}."
        )
        add_assistant_with_typing("How would you like to take the interview?")
        st.session_state["step"] = "choose"
        return True
    except Exception as error:
        message = str(error)
        if "A required API key is missing." in message:
            st.session_state["question_error"] = message
        else:
            st.session_state["question_error"] = E7
        return False


# Process the chosen PDF and show the next retry option if AI fails.
def show_resume_screen():
    show_chat()
    uploaded_file = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)", type=["pdf"]
    )
    st.caption("Your resume text is sent to an AI service to write your questions. This app does not store it anywhere.")
    retrying = bool(st.session_state.get("question_error"))
    button_label = "Try again" if retrying else "Continue"
    if st.button(button_label, disabled=uploaded_file is None, use_container_width=True):
        if not retrying:
            try:
                with st.spinner("Reading your resume..."):
                    st.session_state["resume_text"] = read_resume(uploaded_file)
            except Exception as error:
                message = str(error)
                st.error(message if message in (E3, E4, E5) else GENERIC_ERROR)
                return
        if generate_questions():
            st.rerun()
    error_message = st.session_state.get("question_error", "")
    if error_message:
        st.error(error_message)


# Display the setup error while leaving text interview available.
def show_video_error():
    message = st.session_state.get("video_error", "")
    if message:
        if message == E9:
            st.warning(message)
        else:
            st.error(message)


# Create a Beyond Presence interviewer and begin the video screen.
def start_video_interview():
    st.session_state["video_error"] = ""
    try:
        with st.spinner("Getting your video interviewer ready..."):
            agent_id = avatar.create_interviewer(
                st.session_state["name"],
                st.session_state["role"],
                st.session_state["questions"],
            )
    except Exception as error:
        message = str(error)
        if "A required API key is missing." in message:
            st.session_state["video_error"] = message
        elif E11 in message:
            st.session_state["video_error"] = E11
        elif E9 in message:
            st.session_state["video_error"] = E9
            st.session_state["minutes_left"] = 0
        else:
            st.session_state["video_error"] = E10
        return
    st.session_state["agent_id"] = agent_id
    st.session_state["mode"] = "video"
    st.session_state["step"] = "video"
    st.rerun()


# Show the text and video interview choices in two responsive columns.
def show_choose_screen():
    show_chat()
    show_video_error()
    left, right = st.columns(2)
    minutes = st.session_state["minutes_left"]
    disabled = minutes is not None and minutes < 2
    with left:
        if st.button("Start video interview", type="primary", disabled=disabled, use_container_width=True):
            start_video_interview()
        st.caption("Uses up to 2 free avatar minutes. Allow your microphone when the browser asks.")
        if disabled and st.session_state.get("video_error") != E9:
            st.warning(E9)
    with right:
        if st.button("Use text mode", use_container_width=True):
            st.session_state["mode"] = "text"
            st.session_state["step"] = "text"
            st.rerun()
        st.caption("Same 3 questions, but you type your answers.")


# Show the provider-hosted avatar frame and its fallback link.
def show_video_screen():
    st.header(f"Your interview, {st.session_state['name']}")
    st.write(
        "Allow your microphone when your browser asks. The interviewer will "
        "greet you and ask 3 short questions, one at a time. Speak your answer, "
        "then wait for the next question. The interview lasts about 90 seconds "
        "and ends by itself after at most 2 minutes."
    )
    agent_id = st.session_state["agent_id"]
    safe_agent_id = html.escape(agent_id, quote=True)
    components.html(
        '<iframe src="https://bey.chat/'
        + safe_agent_id
        + '" allow="camera; microphone; fullscreen" allowfullscreen '
        + 'style="width:100%; height:600px; border:none; border-radius:12px;"></iframe>',
        height=620,
    )
    st.link_button(
        "Video not showing? Open it in a new tab",
        "https://bey.chat/" + safe_agent_id,
    )
    if st.button("I finished the interview", type="primary", use_container_width=True):
        st.session_state["step"] = "scoring"
        st.session_state["scoring_error"] = ""
        st.rerun()


# Gather the three typed answers and accept partial responses.
def show_text_screen():
    st.header(f"Text interview for {st.session_state['role']}")
    st.write("Answer each question in a few sentences.")
    answers = []
    for index, question in enumerate(st.session_state["questions"]):
        st.markdown(f"**Question {index + 1} of 3: {question}**")
        answers.append(
            st.text_area(
                "Answer",
                value=st.session_state["answers"][index],
                height=150,
                key=f"text_answer_{index}",
                label_visibility="collapsed",
                placeholder="Type your answer here.",
            )
        )
    if st.button("Submit my answers", type="primary", use_container_width=True):
        if not any(answer.strip() for answer in answers):
            st.error(E14)
            return
        st.session_state["answers"] = answers
        st.session_state["conversation_text"] = text_conversation(answers)
        st.session_state["mode"] = "text"
        st.session_state["step"] = "scoring"
        st.session_state["scoring_error"] = ""
        st.rerun()


# Format typed responses in the same readable form used by the scoring prompt.
def text_conversation(answers):
    lines = []
    for index, question in enumerate(st.session_state["questions"]):
        answer = answers[index].strip()
        lines.extend([f"Question {index + 1}: {question}", f"Answer {index + 1}: {answer}"])
    return "\n".join(lines)


# Decide whether a caught provider error needs the transcript fallback buttons.
def transcript_error(message):
    return message in (E9, E11, E12, E13) or "A required API key is missing." in message


# Show retry and text-mode choices after transcript collection fails.
def show_transcript_error(message):
    if message == E9:
        st.warning(message)
    else:
        st.error(message)
    if message == E13:
        retry_label = "Try the video interview again"
    else:
        retry_label = "Try again"
    first, second = st.columns(2)
    with first:
        if st.button(retry_label, use_container_width=True):
            if message == E13:
                st.session_state["step"] = "choose"
                st.session_state.pop("agent_id", None)
            st.session_state["scoring_error"] = ""
            st.rerun()
    with second:
        if st.button("Use text mode", use_container_width=True):
            st.session_state["mode"] = "text"
            st.session_state["answers"] = ["", "", ""]
            st.session_state["conversation_text"] = ""
            st.session_state["step"] = "text"
            st.session_state["scoring_error"] = ""
            st.rerun()


# Ensure blank typed responses receive the specified zero score.
def mark_blank_answers(result):
    if st.session_state["mode"] != "text":
        return result
    for index, answer in enumerate(st.session_state["answers"]):
        if not answer.strip():
            result["answers"][index] = {
                "question": st.session_state["questions"][index],
                "score": 0,
                "summary": "Not answered.",
                "missing": [],
            }
    result["interview_score"] = round(
        sum(item["score"] for item in result["answers"]) / 30 * 100
    )
    return result


# Run transcript collection and AI scoring, then save the scorecard in memory.
def score_session():
    if st.session_state["mode"] == "video" and not st.session_state.get("conversation_text"):
        try:
            with st.spinner("Collecting what was said in your interview..."):
                st.session_state["conversation_text"] = avatar.get_conversation_text(
                    st.session_state["agent_id"]
                )
        except Exception as error:
            message = str(error)
            if message not in (E9, E11, E12, E13) and "A required API key is missing." not in message:
                message = E12
            st.session_state["scoring_error"] = message
            return
    try:
        with st.spinner("Scoring your answers..."):
            result = ai_helpers.score_interview(
                st.session_state["role"],
                st.session_state["resume_text"],
                st.session_state["questions"],
                st.session_state["conversation_text"],
            )
    except Exception as error:
        message = str(error)
        if "A required API key is missing." not in message:
            message = E8
        st.session_state["scoring_error"] = message
        return
    st.session_state["result"] = mark_blank_answers(result)
    st.session_state["scoring_error"] = ""
    st.session_state["step"] = "scorecard"
    st.rerun()


# Show loading-only processing and the required retry controls on failure.
def show_scoring_screen():
    message = st.session_state.get("scoring_error", "")
    if not message:
        score_session()
        message = st.session_state.get("scoring_error", "")
    if not message:
        return
    if st.session_state["mode"] == "video" and transcript_error(message):
        show_transcript_error(message)
        return
    st.error(message)
    if st.button("Try again", use_container_width=True):
        st.session_state["scoring_error"] = ""
        st.rerun()


# Display the saved interview scores and feedback without another AI request.
def show_scorecard_screen():
    result = st.session_state["result"]
    st.header("Your interview scorecard")
    st.caption(f"{st.session_state['name']} · {st.session_state['role']}")
    left, right = st.columns(2)
    left.metric("Interview score", f"{result['interview_score']} / 100")
    right.metric("Resume fit for this role", f"{result['resume_fit_percent']}%")
    st.subheader("How you did, question by question")
    for index, answer in enumerate(result["answers"], start=1):
        title = f"Q{index}: {answer['question']}  ·  {answer['score']}/10"
        with st.expander(title):
            st.write("**What you said:** " + answer["summary"])
            st.write("**What was missing:**")
            if answer["missing"]:
                for missing in answer["missing"]:
                    st.write("- " + missing)
            else:
                st.write("Nothing important was missing.")
    st.subheader("Skills missing from your resume")
    for skill in result["missing_skills"]:
        st.write("- " + skill)
    st.subheader("One project to add to your resume")
    with st.container(border=True):
        st.write(result["project_idea"])
    if st.button("Start a new interview", type="primary", use_container_width=True):
        clear_session()


# Run the single screen selected by the current session step.
def main():
    configure_page()
    page = st.session_state.get("page", "landing")
    if page == "dashboard" and not (
        st.session_state.get("authenticated")
        or st.session_state.get("demo_mode")
    ):
        page = "login"
        st.session_state["page"] = page
    if page == "login":
        auth_pages.show_login_page()
        return
    if page == "signup":
        auth_pages.show_signup_page()
        return
    if page != "dashboard":
        landing_page.show_landing_page()
        return
    show_dashboard_styles()
    initialize_session()
    show_topbar()
    step = st.session_state["step"]
    screens = {
        "name": show_name_screen,
        "role": show_role_screen,
        "resume": show_resume_screen,
        "choose": show_choose_screen,
        "video": show_video_screen,
        "text": show_text_screen,
        "scoring": show_scoring_screen,
        "scorecard": show_scorecard_screen,
    }
    screens.get(step, show_name_screen)()


# Hide technical details from candidates if an unexpected error escapes a screen.
try:
    main()
except Exception:
    st.error(GENERIC_ERROR)
