import os
import streamlit as st

from core.video_downloader import download_youtube_video
from core.video_processor import extract_audio
from core.transcriber import transcribe_audio
from core.summarizer import summarize_text
from core.qa import answer_question


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Video Assistant | Workspace",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# --------------------------------------------------
# PROFESSIONAL DARK THEME
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #090A12;
    --panel: #11121D;
    --border: #29283B;
    --purple: #9B7BFF;
    --text: #F5F3FF;
    --muted: #A5A2BA;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--bg);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(9, 10, 18, 0.94);
}

[data-testid="stSidebar"] {
    background: #0D0E18;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

.block-container {
    max-width: 1450px;
    padding: 2.5rem 3rem 4rem;
}

.hero {
    padding: 1rem 0 1.7rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2rem;
}

.hero-title {
    font-size: clamp(2rem, 4vw, 3.4rem);
    font-weight: 800;
    letter-spacing: -1.8px;
    line-height: 1.2;
    background: linear-gradient(100deg, #FFFFFF 15%, #B7A1FF 65%, #8D79FF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    color: var(--muted);
    font-size: 0.9rem;
    letter-spacing: 2px;
    margin-top: 0.7rem;
}

.section-label {
    color: #B8A5FF;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 0.5rem;
}

.panel {
    background: linear-gradient(145deg, #141522, #10111B);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.4rem;
    margin-bottom: 1.2rem;
}

.metric-card {
    background: #11121D;
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1rem;
    min-height: 105px;
}

.metric-title {
    color: var(--muted);
    font-size: 0.75rem;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.metric-value {
    color: var(--text);
    font-size: 1.15rem;
    font-weight: 700;
    margin-top: 0.65rem;
}

.empty-state {
    background: radial-gradient(ellipse at center, #19142C 0%, #0D0E18 72%);
    border: 1px solid var(--border);
    border-radius: 20px;
    min-height: 320px;
    padding: 3rem 1.5rem;
    text-align: center;
}

.empty-icon {
    font-size: 3.4rem;
    margin-bottom: 1rem;
}

.empty-title {
    font-size: 1.55rem;
    font-weight: 700;
    color: var(--text);
}

.empty-description {
    color: var(--muted);
    max-width: 560px;
    margin: 0.8rem auto 1.5rem;
    line-height: 1.8;
}

.feature-chip {
    display: inline-block;
    margin: 0.25rem;
    padding: 0.45rem 0.7rem;
    border: 1px solid #37304F;
    background: #171426;
    border-radius: 7px;
    color: #C7B6FF;
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 1px;
}

.stButton > button {
    border-radius: 9px;
    min-height: 43px;
    font-weight: 600;
    border: 1px solid #494064;
    transition: all 0.2s ease;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(100deg, #7857DB, #9B7BFF);
    color: white;
    border: none;
}

.stButton > button:hover {
    border-color: #A48BFF;
    color: white;
}

[data-testid="stFileUploader"] {
    border: 1px dashed #51466F;
    border-radius: 12px;
    padding: 0.5rem;
    background: #11121D;
}

[data-testid="stExpander"] {
    border: 1px solid var(--border);
    border-radius: 12px;
}

div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background: #151622;
    border-color: #353349;
    border-radius: 9px;
}

h1, h2, h3 {
    letter-spacing: -0.5px;
}

hr {
    border-color: var(--border);
}

footer {
    visibility: hidden;
}

@media (max-width: 768px) {
    .block-container {
        padding: 1.2rem 1rem 2rem;
    }

    .hero-title {
        letter-spacing: -1px;
    }
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

defaults = {
    "video_path": None,
    "video_info": None,
    "transcript": "",
    "summary": "",
    "qa_history": [],
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# COLLAPSIBLE SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
    <div style="padding:0.3rem 0 1.2rem;">
        <div style="font-size:2rem;">🎬</div>
        <div style="font-size:1.25rem;font-weight:800;
                    color:#F5F3FF;">VIDEO INTELLIGENCE</div>
        <div style="font-size:0.7rem;letter-spacing:2px;
                    color:#9B7BFF;margin-top:5px;">
            AI WORKSPACE
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown(
        '<div class="section-label">01 / VIDEO SOURCE</div>',
        unsafe_allow_html=True,
    )

    source = st.radio(
        "Choose input method",
        ["YouTube URL", "Upload video"],
        label_visibility="collapsed",
    ) 

    youtube_url = ""

    if source == "YouTube URL":

        youtube_url = st.text_input(
            "YouTube video link",
            placeholder="Paste YouTube URL...",
        )

        if st.button(
            "↓  Download video",
            use_container_width=True,
        ):
            if not youtube_url.strip():
                st.warning("Please paste a YouTube URL.")
            else:
                with st.spinner("Downloading video..."):
                    try:
                        info = download_youtube_video(
                            youtube_url.strip()
                        )

                        st.session_state.video_info = info
                        st.session_state.video_path = info["path"]

                        # Clear old results when selecting a new video.
                        st.session_state.transcript = ""
                        st.session_state.summary = ""
                        st.session_state.qa_history = []

                        st.success("Video downloaded successfully.")

                    except Exception as e:
                        st.error(f"Download failed: {e}")

    else:

        uploaded_file = st.file_uploader(
            "Choose a video file",
            type=["mp4", "mov", "mkv", "avi", "webm"],
        )

        if uploaded_file is not None:

            os.makedirs("downloads", exist_ok=True)

            safe_name = os.path.basename(uploaded_file.name)
            video_path = os.path.join("downloads", safe_name)

            # Avoid rewriting the file on every Streamlit rerun.
            if (
                st.session_state.video_path != video_path
                or not os.path.exists(video_path)
            ):
                with open(video_path, "wb") as file:
                    file.write(uploaded_file.getbuffer())

                st.session_state.video_path = video_path
                st.session_state.video_info = None
                st.session_state.transcript = ""
                st.session_state.summary = ""
                st.session_state.qa_history = []

            st.success("Video ready for analysis.")

    st.markdown("---")

    st.markdown(
        '<div class="section-label">02 / PROCESSING</div>',
        unsafe_allow_html=True,
    )

    st.caption("Your existing local AI pipeline")

    st.markdown("""
    <div style="color:#B8B3CD;line-height:2.2;font-size:0.84rem;">
        <div>◈ &nbsp; Audio extraction</div>
        <div>◈ &nbsp; Whisper transcription</div>
        <div>◈ &nbsp; AI summarization</div>
        <div>◈ &nbsp; Transcript Q&A</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    analyze_clicked = st.button(
        "✦  ANALYZE VIDEO",
        type="primary",
        use_container_width=True,
        disabled=not bool(st.session_state.video_path),
    )

    if st.session_state.video_path:
        st.caption("Video selected and ready.")

    if st.button("↻  Reset workspace", use_container_width=True):

        st.session_state.video_path = None
        st.session_state.video_info = None
        st.session_state.transcript = ""
        st.session_state.summary = ""
        st.session_state.qa_history = []

        st.rerun()

    st.markdown("""
    <div style="margin-top:2rem;color:#77738D;font-size:0.72rem;
                line-height:1.8;">
        LOCAL AI PROCESSING<br>
        Whisper · Ollama
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# MAIN DASHBOARD HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="hero-title">AI Video Assistant</div>
    <div class="hero-subtitle">
        TRANSCRIBE &nbsp;·&nbsp; SUMMARIZE &nbsp;·&nbsp; ASK YOUR VIDEO
    </div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DASHBOARD STATUS CARDS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">VIDEO INPUT</div>
        <div class="metric-value">Upload / YouTube</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">TRANSCRIPTION</div>
        <div class="metric-value">Whisper AI</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">LANGUAGE MODEL</div>
        <div class="metric-value">Local Ollama</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")


# --------------------------------------------------
# VIDEO ANALYSIS PIPELINE
# --------------------------------------------------

if analyze_clicked and st.session_state.video_path:

    try:
        with st.status(
            "Analyzing your video...",
            expanded=True,
        ) as status:

            st.write("Extracting audio...")
            audio_path = extract_audio(
                st.session_state.video_path
            )

            st.write("Transcribing audio with Whisper...")
            transcription = transcribe_audio(audio_path)

            transcript = transcription.get("text", "").strip()

            if not transcript:
                raise ValueError(
                    "No speech was detected in the video."
                )

            st.session_state.transcript = transcript

            st.write("Generating the AI summary...")
            summary = summarize_text(transcript)

            st.session_state.summary = summary
            st.session_state.qa_history = []

            status.update(
                label="Video analysis completed",
                state="complete",
                expanded=False,
            )

        st.success("Your video is ready to explore.")

    except Exception as e:
        st.error(f"Analysis failed: {e}")


# --------------------------------------------------
# RESULTS WORKSPACE
# --------------------------------------------------

if st.session_state.summary:

    st.markdown("---")

    st.markdown(
        '<div class="section-label">03 / INTELLIGENCE REPORT</div>',
        unsafe_allow_html=True,
    )

    st.subheader("✦ AI-Generated Summary")

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown(st.session_state.summary)
    st.markdown('</div>', unsafe_allow_html=True)

    transcript = st.session_state.transcript

    word_count = len(transcript.split())

    result_col1, result_col2 = st.columns(2)

    with result_col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">TRANSCRIPT WORDS</div>
                <div class="metric-value">{word_count:,}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with result_col2:
        st.markdown(
            """
            <div class="metric-card">
                <div class="metric-title">ANALYSIS STATUS</div>
                <div class="metric-value">Completed</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with st.expander("▤  View full transcript"):
        st.text_area(
            "Video transcript",
            value=transcript,
            height=320,
            disabled=True,
            label_visibility="collapsed",
        )

    st.markdown("---")

    st.markdown(
        '<div class="section-label">04 / INTERACTIVE VIDEO CHAT</div>',
        unsafe_allow_html=True,
    )

    st.subheader("Ask questions about your video")
    st.caption(
        "Ask about key concepts, examples, explanations, "
        "or other details mentioned in the transcript."
    )

    with st.form("video_question_form", clear_on_submit=True):

        question = st.text_input(
            "Your question",
            placeholder="What are the key takeaways from this video?",
        )

        ask_clicked = st.form_submit_button(
            "✦  Ask AI",
            type="primary",
            use_container_width=True,
        )

    if ask_clicked:

        if not question.strip():
            st.warning("Please enter a question first.")

        else:
            with st.spinner("Finding an answer..."):
                try:
                    answer = answer_question(
                        st.session_state.transcript,
                        question.strip(),
                    )

                    st.session_state.qa_history.append(
                        {
                            "question": question.strip(),
                            "answer": answer,
                        }
                    )

                except Exception as e:
                    st.error(f"Question answering failed: {e}")

    for item in reversed(st.session_state.qa_history):

        with st.container(border=True):
            st.markdown("**You asked**")
            st.write(item["question"])

            st.markdown("**AI response**")
            st.write(item["answer"])


# --------------------------------------------------
# INITIAL EMPTY STATE
# --------------------------------------------------

else:

    st.write("")

    st.markdown("""
    <div class="empty-state">
        <div class="empty-icon">🎬</div>
        <div class="empty-title">Ready to analyse</div>
        <div class="empty-description">
            Open the sidebar using the arrow in the upper-left corner.
            Upload a video or paste a YouTube link, then start your
            AI-powered transcription, summarization, and Q&A workflow.
        </div>
        <span class="feature-chip">TRANSCRIPTION</span>
        <span class="feature-chip">SUMMARIZATION</span>
        <span class="feature-chip">AI VIDEO CHAT</span>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center;color:#77738D;
                font-size:0.75rem;padding:0.5rem;">
        AI VIDEO ASSISTANT &nbsp; · &nbsp;
        VIDEO INTELLIGENCE WORKSPACE
    </div>
    """,
    unsafe_allow_html=True,
)
 