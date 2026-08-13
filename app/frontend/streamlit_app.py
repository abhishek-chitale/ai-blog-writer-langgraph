import streamlit as st
from app.services.blog_service import generate_blog
from app.services.history_service import load_history, add_history, save_history

st.set_page_config(page_title="AI Blog Writer", page_icon="✍️", layout="wide")

st.markdown("""
<style>
.stApp { background:#0b1020; }
[data-testid="stSidebar"] { background:#111827; }
.hero { padding:25px 0; }
.hero h1 { font-size:42px; }
.hero p { color:#9ca3af; font-size:17px; }
.blog-output { background:#0f172a; border:1px solid #263249;
border-radius:16px; padding:28px; }
</style>
""", unsafe_allow_html=True)

for key, default in {
    "messages": [], "current_blog": None, "current_topic": None
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

with st.sidebar:
    st.title("✍️ AI Blog Writer")

    if st.button("＋ New Blog", use_container_width=True):
        st.session_state.messages = []
        st.session_state.current_blog = None
        st.session_state.current_topic = None
        st.rerun()

    st.markdown("### Previous Blogs")
    history = load_history()

    for item in history:
        label = item["topic"][:35] + ("..." if len(item["topic"]) > 35 else "")
        if st.button(f"📄 {label}", key=item["id"], use_container_width=True):
            st.session_state.current_topic = item["topic"]
            st.session_state.current_blog = item["blog"]
            st.rerun()

    if history and st.button("🗑️ Clear History", use_container_width=True):
        save_history([])
        st.session_state.current_blog = None
        st.rerun()

st.markdown("""
<div class="hero">
<h1>Build technical blogs with AI</h1>
<p>Describe your topic and LangGraph will plan, generate and assemble your blog.</p>
</div>
""", unsafe_allow_html=True)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if st.session_state.current_blog:
    st.markdown("### Generated Blog")
    st.markdown(
        f'<div class="blog-output">{st.session_state.current_blog}</div>',
        unsafe_allow_html=True,
    )
    st.download_button(
        "⬇️ Download Markdown",
        st.session_state.current_blog,
        "generated_blog.md",
        "text/markdown",
    )

prompt = st.chat_input("What blog should I write?")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Planning and generating your blog..."):
            try:
                blog = generate_blog(prompt)
                st.session_state.current_topic = prompt
                st.session_state.current_blog = blog
                add_history(prompt, blog)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": "Your blog has been generated below."
                })
                st.rerun()
            except Exception as exc:
                st.error("Blog generation failed. Check your API key and dependencies.")
                st.exception(exc)
