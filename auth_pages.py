import streamlit as st

import auth_store


# Apply the blue-and-white account-page design without affecting other screens.
def add_auth_styles():
    st.markdown(
        """
        <div class="auth-page" aria-hidden="true"></div>
        <style>
        body:has(.auth-page) [data-testid="stMainBlockContainer"] {
            max-width:1100px; padding:2rem 2rem 4rem;
        }
        body:has(.auth-page) [data-testid="stSidebar"] { display:none; }
        body:has(.auth-page) .stApp {
            background:radial-gradient(ellipse at 18% 22%,rgba(37,99,235,.10),transparent 36%),
            linear-gradient(180deg,#f8faff 0%,#fff 70%,#f5f8ff 100%);
        }
        .auth-top { display:flex; align-items:center; justify-content:space-between; margin-bottom:2.5rem; }
        .auth-brand { display:flex; align-items:center; gap:10px; color:#14213d;
            font-size:1.04rem; font-weight:750; letter-spacing:-.03em; }
        .auth-logo { display:grid; place-items:center; width:38px; height:38px; border-radius:12px;
            color:#fff; background:linear-gradient(145deg,#3b82f6,#1d4ed8);
            box-shadow:0 7px 16px rgba(37,99,235,.24); }
        .auth-logo svg { width:22px; height:22px; }
        .auth-intro { padding:2.2rem 1.7rem 2.2rem 0; }
        .auth-eyebrow { color:#2563eb; font-size:.75rem; font-weight:750; letter-spacing:.13em; text-transform:uppercase; }
        .auth-intro h1 { color:#14213d; font-size:clamp(2.4rem,4vw,3.8rem); line-height:1.08;
            letter-spacing:-.06em; margin:17px 0; }
        .auth-intro p { color:#5f6e86; line-height:1.8; max-width:470px; }
        .auth-points { display:grid; gap:13px; margin-top:1.7rem; color:#40516c; font-size:.9rem; }
        .auth-point { display:flex; align-items:center; gap:10px; }
        .auth-check { display:grid; place-items:center; width:23px; height:23px; border-radius:8px;
            background:#e9f2ff; color:#2563eb; font-weight:800; }
        .auth-form-title h2 { color:#14213d; font-size:1.65rem; letter-spacing:-.04em; margin:0 0 7px; }
        .auth-form-title p { color:#687790; font-size:.9rem; margin:0 0 1.3rem; }
        div[data-testid="stForm"] { background:#fff; border:1px solid #e6edf7;
            border-radius:20px; padding:1.7rem; box-shadow:0 18px 48px rgba(30,64,125,.09); }
        body:has(.auth-page) div[data-testid="stTextInput"] label { color:#263750; font-size:.82rem; font-weight:650; }
        body:has(.auth-page) div[data-testid="stTextInput"] input {
            background:#fff; border:1px solid #dce5f1; color:#14213d; border-radius:10px;
        }
        body:has(.auth-page) div[data-testid="stTextInput"] input:focus {
            border-color:#2563eb; box-shadow:0 0 0 2px rgba(37,99,235,.14);
        }
        .st-key-auth_login_submit button, .st-key-auth_signup_submit button,
        .st-key-auth_demo button, .st-key-auth_signup_link button,
        .st-key-auth_login_link button, .st-key-auth_home button {
            border-radius:10px!important; font-weight:650!important; transition:transform .18s ease, box-shadow .18s ease!important;
        }
        .st-key-auth_login_submit button, .st-key-auth_signup_submit button {
            background:#2563eb!important; border:0!important; color:#fff!important;
            box-shadow:0 7px 16px rgba(37,99,235,.18)!important;
        }
        .st-key-auth_demo button, .st-key-auth_signup_link button,
        .st-key-auth_login_link button, .st-key-auth_home button {
            color:#2563eb!important; background:#fff!important; border-color:#dbe5f3!important;
        }
        .st-key-auth_login_submit button:hover, .st-key-auth_signup_submit button:hover,
        .st-key-auth_demo button:hover { transform:translateY(-2px); }
        .auth-footnote { color:#8a96aa; font-size:.76rem; line-height:1.6; margin-top:1rem; text-align:center; }
        @media (max-width:720px) {
            body:has(.auth-page) [data-testid="stMainBlockContainer"] { padding:1rem 1rem 3rem; }
            .auth-top { margin-bottom:1.4rem; }
            .auth-intro { padding:0 0 1.4rem; }
            .auth-intro h1 { font-size:2.5rem; }
            div[data-testid="stForm"] { padding:1.25rem; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# Clear session data and open the interview in no-account demo mode.
def start_demo():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state["page"] = "dashboard"
    st.session_state["demo_mode"] = True


# Navigate back to the public landing page without signing in.
def go_home():
    st.session_state["page"] = "landing"
    st.session_state.pop("auth_error", None)
    st.session_state.pop("auth_notice", None)


# Sign out and discard the current interview session.
def log_out():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state["page"] = "landing"


# Route a visitor from login to account registration.
def go_to_signup():
    st.session_state["page"] = "signup"
    st.session_state.pop("auth_error", None)


# Route an account-creation visitor back to the login form.
def go_to_login():
    st.session_state["page"] = "login"
    st.session_state.pop("auth_error", None)


# Save a successful login in this Streamlit session and open the existing app.
def finish_login(email):
    st.session_state["authenticated"] = True
    st.session_state["demo_mode"] = False
    st.session_state["user_email"] = email
    st.session_state["page"] = "dashboard"
    st.session_state.pop("auth_error", None)
    st.session_state.pop("auth_notice", None)


# Validate submitted login fields and discard the password after checking it.
def handle_login_submit():
    email = st.session_state.get("auth_login_email", "")
    password = st.session_state.get("auth_login_password", "")
    try:
        account_email = auth_store.authenticate(email, password)
    except Exception:
        st.session_state["auth_error"] = "We couldn't sign you in right now. Please try again."
    else:
        if account_email:
            finish_login(account_email)
        else:
            st.session_state["auth_error"] = "The email address or password is incorrect."
    st.session_state["auth_login_password"] = ""


# Validate registration fields, create the account, and erase entered passwords.
def handle_signup_submit():
    email = st.session_state.get("auth_signup_email", "")
    password = st.session_state.get("auth_signup_password", "")
    confirm = st.session_state.get("auth_signup_confirm", "")
    if password != confirm:
        st.session_state["auth_error"] = "The passwords do not match."
    else:
        try:
            auth_store.create_account(email, password)
        except ValueError as error:
            st.session_state["auth_error"] = str(error)
        except Exception:
            st.session_state["auth_error"] = "We couldn't create your account right now. Please try again."
        else:
            st.session_state["auth_notice"] = "Your account is ready. Please log in."
            go_to_login()
            st.session_state.pop("auth_error", None)
    st.session_state["auth_signup_password"] = ""
    st.session_state["auth_signup_confirm"] = ""


# Show the login screen and require a matching stored email and password.
def show_login_page():
    add_auth_styles()
    show_account_header()
    left, right = st.columns([1.05, 0.95], gap="large", vertical_alignment="center")
    with left:
        show_auth_intro("Ready for your next interview?", "Sign in to continue to your personalized practice workspace.")
    with right:
        st.markdown(
            '<div class="auth-form-title"><h2>Welcome back</h2>'
            '<p>Sign in to your AI Interviewer account.</p></div>',
            unsafe_allow_html=True,
        )
        show_login_form()


# Display the login form and its separate demo and signup actions.
def show_login_form():
    with st.form("login_form", clear_on_submit=False):
        st.text_input("Email address", key="auth_login_email", placeholder="you@example.com")
        st.text_input("Password", type="password", key="auth_login_password")
        st.form_submit_button(
            "Log in",
            type="primary",
            key="auth_login_submit",
            use_container_width=True,
            on_click=handle_login_submit,
        )
    if st.session_state.get("auth_notice"):
        st.success(st.session_state.pop("auth_notice"))
    if st.session_state.get("auth_error"):
        st.error(st.session_state.pop("auth_error"))
    st.button(
        "Try Demo",
        key="auth_demo",
        on_click=start_demo,
        use_container_width=True,
    )
    st.caption("Explore the interview flow without creating an account.")
    if st.button("Create an account", key="auth_signup_link", use_container_width=True):
        go_to_signup()
        st.rerun()
    st.markdown(
        '<div class="auth-footnote">Your password is stored as a secure one-way hash, not plain text.</div>',
        unsafe_allow_html=True,
    )


# Show the account-registration screen and collect a new email and password.
def show_signup_page():
    add_auth_styles()
    show_account_header()
    left, right = st.columns([1.05, 0.95], gap="large", vertical_alignment="center")
    with left:
        show_auth_intro("Start preparing with a plan.", "Create your account to keep access to the interview practice experience.")
    with right:
        st.markdown(
            '<div class="auth-form-title"><h2>Create your account</h2>'
            '<p>Use an email address and a password you can remember.</p></div>',
            unsafe_allow_html=True,
        )
        show_signup_form()


# Validate the new password and create an account in the local account store.
def show_signup_form():
    with st.form("signup_form", clear_on_submit=False):
        st.text_input("Email address", key="auth_signup_email", placeholder="you@example.com")
        st.text_input("Password", type="password", key="auth_signup_password")
        st.text_input("Confirm password", type="password", key="auth_signup_confirm")
        st.form_submit_button(
            "Create account",
            type="primary",
            key="auth_signup_submit",
            use_container_width=True,
            on_click=handle_signup_submit,
        )
    if st.session_state.get("auth_error"):
        st.error(st.session_state.pop("auth_error"))
    if st.button("Already have an account? Log in", key="auth_login_link", use_container_width=True):
        go_to_login()
        st.rerun()
    st.markdown(
        '<div class="auth-footnote">Passwords must be between 8 and 128 characters.</div>',
        unsafe_allow_html=True,
    )


# Draw the simple account header with a link back to the landing page.
def show_account_header():
    left, right = st.columns([1, 1], vertical_alignment="center")
    with left:
        st.markdown(
            '<div class="auth-brand"><span class="auth-logo">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="m12 3 1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2L12 3Z"/>'
            '</svg></span>AI Interviewer</div>',
            unsafe_allow_html=True,
        )
    with right:
        if st.button("Back to home", key="auth_home", use_container_width=False):
            go_home()
            st.rerun()


# Explain account benefits beside the form in a clean marketing panel.
def show_auth_intro(title, description):
    st.markdown(
        f"""
        <div class="auth-intro">
          <div class="auth-eyebrow">PERSONALIZED PRACTICE</div>
          <h1>{title}</h1>
          <p>{description}</p>
          <div class="auth-points">
            <div class="auth-point"><span class="auth-check">✓</span>Resume-aware interview questions</div>
            <div class="auth-point"><span class="auth-check">✓</span>Text and video practice modes</div>
            <div class="auth-point"><span class="auth-check">✓</span>Feedback to guide your next steps</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
