import os
import requests
import streamlit as st

from html import escape


# -----------------------------------------
# Application Configuration
# -----------------------------------------

st.set_page_config(
    page_title="Enterprise AI Knowledge Assistant",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_BASE_URL = st.secrets.get(
    "BACKEND_URL",
    os.getenv("BACKEND_URL", "http://127.0.0.1:8000")
)

# -----------------------------------------
# Session State
# -----------------------------------------

defaults = {
    "access_token": None,
    "current_user": None,
    "ai_messages": [],
    "auth_message": None,
    "auth_message_type": "success"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# -----------------------------------------
# API Helper Functions
# -----------------------------------------

def get_error_message(response):

    try:
        data = response.json()

        detail = data.get("detail", "Something went wrong.")

        if isinstance(detail, list):
            return "; ".join(
                str(item.get("msg", item))
                for item in detail
            )

        return str(detail)

    except (ValueError, AttributeError):
        return f"Request failed with status {response.status_code}."


def login_user(email, password):

    response = requests.post(
        f"{API_BASE_URL}/api/v1/users/login",
        json={
            "email": email,
            "password": password
        },
        timeout=20
    )

    if response.status_code != 200:
        raise Exception(get_error_message(response))

    data = response.json()

    token = data.get("access_token")

    if not token:
        raise Exception("Access token was not returned by the backend.")

    profile_response = requests.get(
        f"{API_BASE_URL}/api/v1/users/me",
        headers={
            "Authorization": f"Bearer {token}"
        },
        timeout=20
    )

    if profile_response.status_code != 200:
        raise Exception(get_error_message(profile_response))

    st.session_state.access_token = token
    st.session_state.current_user = profile_response.json()


def register_user(full_name, email, password):

    response = requests.post(
        f"{API_BASE_URL}/api/v1/users/register",
        json={
            "full_name": full_name,
            "email": email,
            "password": password
        },
        timeout=20
    )

    if response.status_code != 201:
        raise Exception(get_error_message(response))

    return response.json()


def logout_user():

    st.session_state.access_token = None
    st.session_state.current_user = None
    st.session_state.ai_messages = []

    st.rerun()


# -----------------------------------------
# Document API Helper Functions
# -----------------------------------------

def get_document_headers():

    return {
        "Authorization": (
            f"Bearer {st.session_state.access_token}"
        )
    }


def get_documents():

    response = requests.get(
        f"{API_BASE_URL}/api/v1/documents/",
        headers=get_document_headers(),
        timeout=30
    )

    if response.status_code != 200:
        raise Exception(get_error_message(response))

    return response.json()


def upload_document(uploaded_file):

    response = requests.post(
        f"{API_BASE_URL}/api/v1/documents/upload",
        headers=get_document_headers(),
        files={
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type or "application/pdf"
            )
        },
        timeout=120
    )

    if response.status_code != 201:
        raise Exception(get_error_message(response))

    return response.json()


def delete_document(document_id):

    response = requests.delete(
        f"{API_BASE_URL}/api/v1/documents/{document_id}",
        headers=get_document_headers(),
        timeout=30
    )

    if response.status_code != 200:
        raise Exception(get_error_message(response))

    return response.json()


# -----------------------------------------
# Responsive Light / Dark Theme Styling
# -----------------------------------------

st.markdown(
    """
    <style>

    :root {
        color-scheme: light;
        --bg: #F8F7F0;
        --sidebar: #E3EBDD;
        --card: #FFFFFF;
        --text: #28352B;
        --muted: #596B5B;
        --primary: #58764F;
        --border: #C5D4BF;
        --input-bg: #FFFFFF;
        --button-text: #FFFFFF;
    }

    @media (prefers-color-scheme: dark) {
        :root {
            color-scheme: dark;
            --bg: #202B23;
            --sidebar: #18221B;
            --card: #29372D;
            --text: #F0F4ED;
            --muted: #C0CCBF;
            --primary: #78966B;
            --border: #465849;
            --input-bg: #29372D;
            --button-text: #FFFFFF;
        }
    }

    .stApp {
        background-color: var(--bg) !important;
        color: var(--text) !important;
    }

    
    /* Reduce Top White Space */

    /* Fix Top Header Background */

    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    header[data-testid="stHeader"] {
        background-color: var(--bg) !important;
    }

    [data-testid="stToolbar"] {
        background-color: transparent !important;
    }

    .stApp p,
    .stApp label,
    .stApp span,
    .stApp li,
    .stApp h1,
    .stApp h2,
    .stApp h3,
    .stApp h4 {
        color: var(--text);
    }

    [data-testid="stSidebar"] {
        background-color: var(--sidebar) !important;
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] * {
        color: var(--text);
    }

    .main-title {
        color: var(--text) !important;
        font-size: 30px;
        font-weight: 700;
    }

    .subtitle {
        color: var(--muted) !important;
        font-size: 14px;
    }

    .info-card {
        background-color: var(--card);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 20px;
        margin-bottom: 12px;
    }

    .info-card h1,
    .info-card h2,
    .info-card h3 {
        color: var(--text) !important;
    }

    .info-card p {
        color: var(--muted) !important;
        font-size: 13px;
    }

    div.stButton > button {
        background-color: var(--primary) !important;
        color: var(--button-text) !important;
        border: 1px solid var(--primary) !important;
        border-radius: 9px;
        padding: 8px 18px;
        transition: all 0.25s ease !important;
        cursor: pointer !important;
    }

    div.stButton > button p,
    div.stButton > button span {
        color: var(--button-text) !important;
    }

    div.stButton > button:hover {
        background-color: var(--text) !important;
        border-color: var(--text) !important;
        color: var(--card) !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }

    div.stButton > button:hover p,
    div.stButton > button:hover span {
        color: var(--card) !important;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stTextInput"] input:disabled {
        background-color: var(--input-bg) !important;
        color: var(--text) !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
        opacity: 1 !important;
    }

    [data-testid="stTextInput"] input::placeholder {
        color: var(--muted) !important;
        opacity: 1;
    }

    [data-testid="stTextInput"] input:focus {
        border-color: var(--primary) !important;
        box-shadow: 0 0 0 1px var(--primary) !important;
    }

    /* Read-only Profile Fields */

    [data-testid="stTextInput"] input:disabled {
        color: var(--text) !important;
        -webkit-text-fill-color: var(--text) !important;
        opacity: 1 !important;
        font-weight: 500 !important;
        background-color: var(--card) !important;
        cursor: default !important;
    }

    [data-testid="stFileUploaderDropzone"] {
        background-color: var(--card) !important;
        border: 1.5px dashed var(--primary) !important;
        border-radius: 14px !important;
    }

    [data-testid="stFileUploaderDropzone"] * {
        color: var(--text) !important;
    }

    [data-testid="stFileUploaderDropzone"] button {
        background-color: var(--primary) !important;
        color: white !important;
        border: 1px solid var(--primary) !important;
        border-radius: 9px !important;
        padding: 8px 18px !important;
        transition: all 0.25s ease !important;
        cursor: pointer !important;
    }

    [data-testid="stFileUploaderDropzone"] button * {
        color: white !important;
        transition: color 0.25s ease !important;
    }

    [data-testid="stFileUploaderDropzone"] button:hover {
        background-color: var(--text) !important;
        border-color: var(--text) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.18) !important;
    }

    [data-testid="stFileUploaderDropzone"] button:hover * {
        color: var(--card) !important;
    }

    [data-testid="stFileUploaderDropzone"] small {
        color: var(--muted) !important;
    }

    [data-testid="stChatInput"] textarea {
        background-color: var(--input-bg) !important;
        color: var(--text) !important;
        border: 1px solid var(--border) !important;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: var(--muted) !important;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        border-color: var(--border) !important;
    }

    hr {
        border-color: var(--border) !important;
    }

    [data-testid="stCaptionContainer"] {
        color: var(--muted) !important;
    }

    .profile-header {
        background-color: var(--card);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 25px;
        margin-bottom: 20px;
    }

    .profile-avatar {
        width: 65px;
        height: 65px;
        border-radius: 50%;
        background-color: var(--primary);
        color: white !important;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 28px;
        font-weight: bold;
        margin-bottom: 15px;
    }

    .profile-header h2 {
        color: var(--text) !important;
        margin-bottom: 5px;
    }

    .profile-header p {
        color: var(--muted) !important;
    }

    .auth-card {
        background-color: var(--card);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 24px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------------------
# Authentication Screen
# -----------------------------------------

if not st.session_state.access_token:

    st.markdown("")
    st.markdown("")

    left, center, right = st.columns([1, 1.5, 1])

    with center:

        st.markdown(
            """
            <div style="text-align:center; padding:15px;">
                <div style="font-size:48px;">🌿</div>
                <h1 style="font-size:30px;">Enterprise AI</h1>
                <p style="color:var(--muted);">
                    Your Intelligent Knowledge Assistant
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.session_state.auth_message:

            if st.session_state.auth_message_type == "success":
                st.success(st.session_state.auth_message)
            else:
                st.error(st.session_state.auth_message)

            st.session_state.auth_message = None

        login_tab, register_tab = st.tabs(
            ["Login", "Create Account"]
        )

        # ---------------------------------
        # Login
        # ---------------------------------

        with login_tab:

            st.markdown("### Welcome Back")
            st.caption("Login to access your knowledge workspace.")

            with st.form("login_form"):

                email = st.text_input(
                    "Email Address",
                    placeholder="Enter your email"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                login_submitted = st.form_submit_button(
                    "Login",
                    use_container_width=True
                )

            if login_submitted:

                if not email or not password:
                    st.error("Please enter your email and password.")

                else:

                    try:

                        with st.spinner("Signing you in..."):

                            login_user(email, password)

                        st.session_state.auth_message = None
                        st.rerun()

                    except requests.RequestException:
                        st.error(
                            "Cannot connect to the backend. "
                            "Make sure FastAPI is running."
                        )

                    except Exception as error:
                        st.error(str(error))

        # ---------------------------------
        # Registration
        # ---------------------------------

        with register_tab:

            st.markdown("### Create Your Account")
            st.caption("Register to start using your AI workspace.")

            with st.form("register_form"):

                full_name = st.text_input(
                    "Full Name",
                    placeholder="Enter your full name"
                )

                register_email = st.text_input(
                    "Email Address",
                    placeholder="Enter your email"
                )

                register_password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Create a password"
                )

                confirm_password = st.text_input(
                    "Confirm Password",
                    type="password",
                    placeholder="Re-enter your password"
                )

                register_submitted = st.form_submit_button(
                    "Create Account",
                    use_container_width=True
                )

            if register_submitted:

                if not all([
                    full_name.strip(),
                    register_email.strip(),
                    register_password,
                    confirm_password
                ]):

                    st.error("Please complete all fields.")

                elif register_password != confirm_password:

                    st.error("Passwords do not match.")

                else:

                    try:

                        with st.spinner("Creating your account..."):

                            register_user(
                                full_name.strip(),
                                register_email.strip(),
                                register_password
                            )

                        st.session_state.auth_message = (
                            "Account created successfully! "
                            "Please login with your credentials."
                        )

                        st.session_state.auth_message_type = "success"

                        st.rerun()

                    except requests.RequestException:

                        st.error(
                            "Cannot connect to the backend. "
                            "Make sure FastAPI is running."
                        )

                    except Exception as error:

                        st.error(str(error))

    st.stop()


# -----------------------------------------
# Authenticated Sidebar Navigation
# -----------------------------------------

with st.sidebar:

    st.markdown("## 🌿 Enterprise AI")
    st.caption("Knowledge Assistant")

    st.divider()

    user = st.session_state.current_user or {}

    st.markdown("### ACCOUNT")

    st.write(
        f"👤 {user.get('full_name', 'User')}"
    )

    st.markdown(
        f'<p style="color: var(--muted); font-size: 13px; margin-top: 0;">{user.get("email", "")}</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "AI Workspace",
            "Knowledge Library",
            "Chat History",
            "Profile & Settings"
        ],
        label_visibility="collapsed",
        key="main_navigation"
    )

    st.divider()

    st.caption("Enterprise AI · Workspace")

    if st.button(
        "Logout",
        use_container_width=True
    ):
        logout_user()


# -----------------------------------------
# Overview
# -----------------------------------------

if page == "Overview":

    st.markdown(
        '<div class="main-title">Welcome to your Workspace 👋</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your intelligent knowledge workspace is ready.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    metrics = [
        ("📄", "Total Documents", "0", "Uploaded PDF documents"),
        ("💬", "Total Queries", "0", "Questions asked to AI"),
        ("⚡", "Active Today", "0", "Today's workspace activity")
    ]

    for col, metric in zip([col1, col2, col3], metrics):

        with col:

            st.markdown(
                f"""
                <div class="info-card">
                    <div style="font-size:25px">{metric[0]}</div>
                    <p>{metric[1]}</p>
                    <h1>{metric[2]}</h1>
                    <p>{metric[3]}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")

    left, right = st.columns([1.7, 1])

    with left:

        st.subheader("Recent Activity")

        st.markdown(
            """
            <div class="info-card">
                <h3>📂 Your Knowledge Library</h3>
                <p>Your uploaded documents will appear here.</p>
            </div>

            <div class="info-card">
                <h3>💬 Recent Conversations</h3>
                <p>Your previous AI conversations will appear here.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with right:

        st.markdown(
            """
            <div class="info-card">
                <h3>🌿 Your AI Workspace</h3>
                <p>Explore your documents and discover useful insights.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    st.markdown(
        """
        <div class="info-card">
            <h3>Knowledge at your fingertips.</h3>
            <p>
                Upload your documents, ask questions and discover
                information through your personal AI assistant.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# -----------------------------------------
# AI Workspace
# -----------------------------------------

elif page == "AI Workspace":

    # Initialize source state
    if "ai_sources" not in st.session_state:
        st.session_state.ai_sources = []

    st.markdown(
        '<div class="main-title">AI Workspace</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your intelligent assistant for document-based conversations.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns([4, 1])

    with col1:

        st.markdown("### Your Conversation")
        st.caption("Ask questions and explore your documents.")

    with col2:

        if st.button("＋ New Chat", use_container_width=True):

            st.session_state.ai_messages = []
            st.session_state.ai_sources = []

            st.rerun()

    chat_col, source_col = st.columns([2.2, 1])

    with chat_col:

        with st.container(border=True):

            st.markdown("#### 🌿 AI Assistant")

            if not st.session_state.ai_messages:

                st.markdown(
                    """
                    <div class="info-card">
                        <h3>How can I help you today?</h3>
                        <p>
                        Ask anything about your uploaded PDF documents.
                        I will help you find the information.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.markdown("**Suggested Questions**")

                suggestions = [
                    "What is this document about?",
                    "Summarize the main points.",
                    "What are the key findings?"
                ]

                for item in suggestions:

                    st.markdown(f"- {item}")

            else:

                for message in st.session_state.ai_messages:

                    with st.chat_message(message["role"]):

                        st.write(message["content"])

            # -----------------------------------------
            # Chat Input and Backend Integration
            # -----------------------------------------

            question = st.chat_input(
                "Ask a question about your documents..."
            )

            if question:

                if len(question.strip()) < 2:

                    st.warning(
                        "Please enter at least 2 characters."
                    )

                else:

                    st.session_state.ai_messages.append(
                        {
                            "role": "user",
                            "content": question
                        }
                    )

                    try:

                        with st.spinner(
                            "AI is searching your documents and generating an answer..."
                        ):

                            response = requests.post(
                                f"{API_BASE_URL}/api/v1/chat/",
                                headers=get_document_headers(),
                                json={
                                    "question": question
                                },
                                timeout=120
                            )

                        if response.status_code != 200:

                            raise Exception(
                                get_error_message(response)
                            )

                        result = response.json()

                        answer = result.get(
                            "answer",
                            "No answer was generated."
                        )

                        sources = result.get(
                            "sources",
                            []
                        )

                        st.session_state.ai_messages.append(
                            {
                                "role": "assistant",
                                "content": answer
                            }
                        )

                        st.session_state.ai_sources = (
                            sources if isinstance(sources, list) else []
                        )

                    except requests.RequestException:

                        st.session_state.ai_messages.append(
                            {
                                "role": "assistant",
                                "content": (
                                    "Unable to connect to the AI backend. "
                                    "Please check whether FastAPI is running."
                                )
                            }
                        )

                        st.session_state.ai_sources = []

                    except Exception as e:

                        st.session_state.ai_messages.append(
                            {
                                "role": "assistant",
                                "content": f"AI request failed: {e}"
                            }
                        )

                        st.session_state.ai_sources = []

                    st.rerun()

    # -----------------------------------------
    # Sources Panel
    # -----------------------------------------

    with source_col:

        with st.container(border=True):

            st.markdown("### 📚 Sources")

            st.caption(
                "References used to generate AI answers."
            )

            st.divider()

            if st.session_state.ai_sources:

                st.success(
                    f"{len(st.session_state.ai_sources)} relevant source(s) found"
                )

                for index, source in enumerate(
                    st.session_state.ai_sources,
                    start=1
                ):

                    with st.expander(
                        f"Source {index}",
                        expanded=False
                    ):

                        st.write(source)

            else:

                st.markdown(
                    "**No sources available yet.**"
                )

                st.caption(
                    "Relevant document context will appear here "
                    "after you ask a question."
                )

        st.write("")

        if st.button(
            "Clear Conversation",
            use_container_width=True
        ):

            st.session_state.ai_messages = []
            st.session_state.ai_sources = []

            st.rerun()


# -----------------------------------------
# Knowledge Library
# -----------------------------------------

elif page == "Knowledge Library":

    st.markdown(
        '<div class="main-title">Knowledge Library</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Organize, manage and explore your knowledge documents.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    # -----------------------------------------
    # Upload PDF
    # -----------------------------------------

    st.subheader("Add New Document")

    with st.container(border=True):

        st.markdown("### 📄 Upload your PDF")

        st.caption(
            "Add PDF documents to your personal knowledge workspace."
        )

        uploaded_file = st.file_uploader(
            "Choose a PDF document",
            type=["pdf"],
            key="knowledge_pdf_upload"
        )

        if uploaded_file:

            st.success(
                f"Selected: {uploaded_file.name}"
            )

            if st.button(
                "Upload Document",
                type="primary",
                use_container_width=True
            ):

                try:

                    with st.spinner(
                        "Uploading and processing your PDF..."
                    ):

                        upload_document(uploaded_file)

                    st.success(
                        "Document uploaded and processed successfully!"
                    )

                    st.rerun()

                except requests.RequestException:

                    st.error(
                        "Unable to connect to the backend. "
                        "Please check whether the FastAPI server is running."
                    )

                except Exception as e:

                    st.error(
                        f"Document upload failed: {e}"
                    )

    st.write("")

    # -----------------------------------------
    # Fetch Documents
    # -----------------------------------------

    st.subheader("Your Documents")

    search_query = st.text_input(
        "Search documents",
        placeholder="Search by document name..."
    )

    try:

        with st.spinner("Loading your documents..."):

            documents = get_documents()

        if not isinstance(documents, list):
            documents = []

        # Calculate document information

        total_documents = len(documents)

        total_storage = sum(
            document.get("file_size") or 0
            for document in documents
        )

        # -----------------------------------------
        # Document Statistics
        # -----------------------------------------

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown(
                f"""
                <div class="info-card">
                    <h3>📚 All Documents</h3>
                    <h1>{total_documents}</h1>
                    <p>Total uploaded PDFs</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:

            storage_mb = total_storage / (1024 * 1024)

            st.markdown(
                f"""
                <div class="info-card">
                    <h3>💾 Total Storage</h3>
                    <h1>{storage_mb:.2f} MB</h1>
                    <p>Storage used by PDFs</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col3:

            st.markdown(
                f"""
                <div class="info-card">
                    <h3>✓ AI Ready</h3>
                    <h1>{total_documents}</h1>
                    <p>Successfully processed PDFs</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        # -----------------------------------------
        # Document Collection
        # -----------------------------------------

        st.markdown(
            "### 📂 Your Document Collection"
        )

        filtered_documents = [
            document
            for document in documents
            if search_query.lower() in
            document.get("filename", "").lower()
        ]

        if filtered_documents:

            st.caption(
                f"Showing {len(filtered_documents)} document(s)"
            )

            for document in filtered_documents:

                with st.container(border=True):

                    col1, col2 = st.columns(
                        [4, 1],
                        vertical_alignment="center"
                    )

                    with col1:

                        st.markdown(
                            f"**📄 {document.get('filename', 'Untitled PDF')}**"
                        )

                        file_size = document.get("file_size") or 0

                        if file_size >= 1024 * 1024:

                            size_text = (
                                f"{file_size / (1024 * 1024):.2f} MB"
                            )

                        else:

                            size_text = (
                                f"{file_size / 1024:.2f} KB"
                            )

                        st.caption(
                            f"File size: {size_text}"
                        )

                        created_at = document.get("created_at")

                        if created_at:

                            st.caption(
                                f"Uploaded: {created_at}"
                            )

                    with col2:

                        st.markdown(
                            """
                            <div style="text-align: right;">
                                <span style="
                                    background: rgba(34, 197, 94, 0.12);
                                    color: #16a34a;
                                    padding: 5px 10px;
                                    border-radius: 20px;
                                    font-size: 12px;
                                ">
                                    Processed
                                </span>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

        else:

            if search_query:

                st.info(
                    "No documents found matching your search."
                )

            else:

                st.markdown(
                    """
                    <div class="info-card">
                        <h3>📂 No Documents Yet</h3>
                        <p>
                            Your uploaded PDF documents will appear here.
                            Start by adding your first document.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    except requests.RequestException:

        st.error(
            "Unable to connect to the backend. "
            "Please make sure FastAPI is running."
        )

    except Exception as e:

        st.error(
            f"Unable to load documents: {e}"
        )

# -----------------------------------------
# Chat History
# -----------------------------------------

elif page == "Chat History":

    st.markdown(
        '<div class="main-title">Chat History</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Revisit your previous conversations and discoveries.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    # -----------------------------------------
    # Load Chat History
    # -----------------------------------------

    try:

        with st.spinner("Loading your chat history..."):

            history_response = requests.get(
                f"{API_BASE_URL}/api/v1/chat-history/",
                headers=get_document_headers(),
                timeout=30
            )

        if history_response.status_code != 200:

            raise Exception(
                get_error_message(history_response)
            )

        chat_history = history_response.json()

        if not isinstance(chat_history, list):
            chat_history = []

        # -----------------------------------------
        # Search and Statistics
        # -----------------------------------------

        search_col, count_col = st.columns([3, 1])

        with search_col:

            history_search = st.text_input(
                "Search conversations",
                placeholder="Search by question or conversation..."
            )

        with count_col:

            st.markdown(
                f"""
                <div class="info-card">
                    <p>Total Conversations</p>
                    <h1>{len(chat_history)}</h1>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        st.subheader("Your Conversations")

        # -----------------------------------------
        # Filter History
        # -----------------------------------------

        filtered_history = [
            item for item in chat_history
            if history_search.lower() in (
                item.get("question", "") + " " +
                item.get("answer", "")
            ).lower()
        ]

        # -----------------------------------------
        # Display Conversations
        # -----------------------------------------

        if filtered_history:

            for item in filtered_history:

                with st.container(border=True):

                    st.markdown("#### 💬 Conversation")

                    st.markdown("**Your Question**")

                    st.write(
                        item.get("question", "")
                    )

                    st.divider()

                    st.markdown("**🌿 AI Assistant**")

                    st.write(
                        item.get("answer", "")
                    )

                    created_at = item.get("created_at")

                    if created_at:

                        st.caption(
                            f"Date: {created_at}"
                        )

        else:

            with st.container(border=True):

                st.markdown(
                    """
                    <div style="text-align:center; padding:35px 10px;">
                        <div style="font-size:42px;">💬</div>
                        <h3>No conversations found</h3>
                        <p>
                        Your previous AI conversations will appear here.
                        Start chatting in AI Workspace to build your history.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        st.write("")

        # -----------------------------------------
        # Clear All History
        # -----------------------------------------

        if chat_history:

            if st.button(
                "Clear All History",
                use_container_width=True
            ):

                try:

                    delete_response = requests.delete(
                        f"{API_BASE_URL}/api/v1/chat-history/",
                        headers=get_document_headers(),
                        timeout=30
                    )

                    if delete_response.status_code != 200:

                        raise Exception(
                            get_error_message(delete_response)
                        )

                    st.success(
                        "All chat history deleted successfully!"
                    )

                    st.session_state.ai_messages = []
                    st.session_state.ai_sources = []

                    st.rerun()

                except requests.RequestException:

                    st.error(
                        "Unable to connect to the backend."
                    )

                except Exception as e:

                    st.error(
                        f"Unable to clear chat history: {e}"
                    )

    except requests.RequestException:

        st.error(
            "Unable to connect to the backend. "
            "Please make sure FastAPI is running."
        )

    except Exception as e:

        st.error(
            f"Unable to load chat history: {e}"
        )


# -----------------------------------------
# Profile & Settings
# -----------------------------------------

elif page == "Profile & Settings":

    user = st.session_state.current_user or {}

    st.markdown(
        '<div class="main-title">Profile & Settings</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Manage your account and workspace preferences.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        f"""
        <div class="profile-header">
            <div class="profile-avatar">👤</div>
            <h2>{user.get("full_name", "Your Profile")}</h2>
            <p>Your personal account information.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("Account Information")

    with st.container(border=True):

        st.markdown("### 👤 Personal Information")

        st.text_input(
            "Full Name",
            value=user.get("full_name", ""),
            disabled=True,
            key="profile_name"
        )

        st.text_input(
            "Email Address",
            value=user.get("email", ""),
            disabled=True,
            key="profile_email"
        )

        st.caption(
            "Account information is retrieved from the FastAPI backend."
        )

    st.write("")

    st.subheader("Workspace Preferences")

    with st.container(border=True):

        st.markdown("### 🌿 Appearance")

        st.write(
            "The application follows your computer's "
            "Light or Dark appearance preference automatically."
        )

        st.caption("No separate theme switch is required.")

    st.write("")

    st.subheader("Security")

    with st.container(border=True):

        st.markdown("### 🔒 Account Security")

        st.write(
            "Your account authentication is managed "
            "by the FastAPI backend using JWT."
        )

        st.caption(
            "Your password is never displayed in your profile."
        )

        if st.button("Logout", key="profile_logout"):

            logout_user()