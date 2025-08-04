import streamlit as st
import os
from langchain_groq import ChatGroq
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Pensera - AI Blog Assistant",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- CUSTOM CSS ---
def load_css():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        body { font-family: 'Inter', sans-serif; color: #FAFAFA; background-color: #0E1117; }
        h1 { background: linear-gradient(90deg, #9333EA, #4F46E5); -webkit-background-clip: text;
            -webkit-text-fill-color: transparent; font-weight: 800; font-size: 3rem; text-align: center; }
        .tagline { text-align: center; color: #C7C7C7; font-size: 1.1rem; margin-bottom: 2rem; }
        .st-emotion-cache-1y4p8pa { border-radius: 14px; padding: 2rem; background-color: #1C1F26;
            box-shadow: 0 8px 24px rgba(0,0,0,0.3); border: 1px solid #333; transition: all 0.3s ease; }
        .st-emotion-cache-1y4p8pa:hover { transform: scale(1.02); border: 1px solid #4F46E5; }
        .stButton>button { border-radius: 8px; padding: 0.7em 1.5em; font-size: 1em; font-weight: 600;
            background: linear-gradient(90deg, #4F46E5, #9333EA); border: none; color: white;
            cursor: pointer; transition: all 0.3s ease; margin-bottom: 6px; width: 100%; text-align: left; }
        .stButton>button:hover { background: linear-gradient(90deg, #4338CA, #7E22CE); 
            box-shadow: 0 0 15px rgba(79, 70, 229, 0.6); }
        .stTextInput input, .stTextArea textarea { background-color: #1E1E1E !important; color: #FAFAFA !important;
            border: 1px solid #3D3D3D !important; border-radius: 8px !important; }
        .keyword-tag { display: inline-flex; align-items: center; background-color: #312E81; color: #C7D2FE;
            border-radius: 16px; padding: 6px 12px; margin: 4px 6px 4px 0; font-weight: 500; font-size: 0.9rem;
            border: 1px solid #4F46E5; }
        .remove-keyword { margin-left: 8px; cursor: pointer; border: none; background: none; color: #A3A3A3; font-weight: 700; }
        .remove-keyword:hover { color: #F87171; }
        .blog-container { padding: 2rem; background-color: #1C1F26; border-radius: 12px; border: 1px solid #3D3D3D;
            margin-top: 2rem; box-shadow: 0 4px 12px rgba(0,0,0,0.2); }
        /* Added gap between title suggestion box and buttons */
        .suggested-titles-box { 
            background-color: #1C1F26;
            border: 1px solid #4F46E5;
            border-radius: 10px;
            padding: 1rem;
            margin-top: 1rem;
            margin-bottom: 1.5rem; /* <-- Added bottom margin for spacing */
        }
    </style>
    """, unsafe_allow_html=True)

# --- API & MODEL ---
@st.cache_resource
def get_groq_api_key():
    load_dotenv()
    return os.environ.get("GROQ_API_KEY")

@st.cache_resource
def load_llm(api_key):
    if not api_key: return None
    try:
        return ChatGroq(
            groq_api_key=api_key,
            model_name='llama3-70b-8192',
            temperature=0.75
        )
    except Exception as e:
        st.error(f"Failed to load the language model: {e}")
        return None

# --- PROMPT TEMPLATES ---
prompt_template_for_title_suggestion = ChatPromptTemplate.from_template(
    "You are an expert blog title creator. I need 10 creative, SEO-friendly titles for a blog post on: {topic}. Provide only the titles, each on a new line."
)
prompt_template_for_blog_post = ChatPromptTemplate.from_template("""
You are a world-class content strategist and expert copywriter. Write a high-quality, 100% original, plagiarism-free blog post on "{title}".
Tone: Conversational, engaging, and beginner-friendly (avoid jargon). Use storytelling, real-life examples, and analogies to make concepts easy to grasp.
Structure:

Hook introduction (start with a question, surprising fact, or short story).

Use clear headings (H2/H3) for each section.

Include bullet points, numbered lists, and sub-points for better readability.

Conclusion with a strong Call-to-Action (CTA) encouraging readers to engage, comment, or take action.
Incorporate keywords: {keywords} naturally throughout the content (SEO-friendly but no keyword stuffing).
Length: Around {blog_length} words with the right balance of depth and simplicity.
Format: Markdown for clean and structured formatting.

Goal: Make the blog feel like a friendly conversation, build curiosity, deliver real value, and ensure it’s SEO-optimized while staying engaging.
""")

# --- MAIN APP ---
def main():
    load_css()
    st.title("Pensera")
    st.markdown("<p class='tagline'>Your Intelligent Partner for Crafting Stunning Blogs</p>", unsafe_allow_html=True)

    api_key = get_groq_api_key()
    if not api_key:
        st.error("⚠️ API key missing in environment. Please configure your `.env`.")
        st.stop()

    llm = load_llm(api_key)
    if not llm: st.stop()

    # Session state
    if 'keywords' not in st.session_state: st.session_state.keywords = []
    if 'titles' not in st.session_state: st.session_state.titles = []
    if 'blog_content' not in st.session_state: st.session_state.blog_content = ""
    if 'selected_title' not in st.session_state: st.session_state.selected_title = ""

    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.subheader("1️⃣ Generate Titles")
        topic_name = st.text_input("Blog Topic", placeholder="e.g., Future of AI")
        if st.button('Generate Titles'):
            if topic_name.strip():
                with st.spinner("🧠 Brainstorming titles..."):
                    try:
                        msgs = prompt_template_for_title_suggestion.format_messages(topic=topic_name)
                        resp = llm.invoke(msgs)
                        st.session_state.titles = [line for line in resp.content.strip().split('\n') if line.strip()]
                    except Exception as e:
                        st.error(f"Error: {e}")
            else:
                st.warning("Enter a topic first.")

        if st.session_state.titles:
            clean_titles = [t for t in st.session_state.titles if not t.lower().startswith(("here are", "let me know"))]
            st.markdown("""<div class="suggested-titles-box">
                <h4 style="color:#C7C7C7; margin-bottom:10px;">Suggested Titles</h4>
            """, unsafe_allow_html=True)
            for i, t in enumerate(clean_titles):
                if st.button(t, key=f"title_btn_{i}"):
                    st.session_state.selected_title = t
            st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.subheader("2️⃣ Generate Blog")
        title = st.text_input("Blog Title", value=st.session_state.selected_title, placeholder="Pick or enter a title")
        word_count = st.slider('Approx. Word Count', 400, 2000, 800, 100)

        def add_keyword():
            if st.session_state.keyword_input:
                st.session_state.keywords.append(st.session_state.keyword_input.strip())
                st.session_state.keyword_input = ""

        st.text_input("Add Keywords", on_change=add_keyword, key="keyword_input")
        if st.session_state.keywords:
            st.write("**Keywords:**")
            cols = st.columns(4)
            for i, kw in enumerate(st.session_state.keywords):
                with cols[i % 4]:
                    if st.button(f"❌ {kw}", key=f"rem_kw_{i}"):
                        st.session_state.keywords.pop(i)
                        st.rerun()

        if st.button('Generate Blog Post', type="primary", use_container_width=True):
            if title.strip() and st.session_state.keywords:
                with st.spinner("✍️ Crafting your blog..."):
                    try:
                        kw = ', '.join(st.session_state.keywords)
                        msgs = prompt_template_for_blog_post.format_messages(title=title, keywords=kw, blog_length=word_count)
                        resp = llm.invoke(msgs)
                        st.session_state.blog_content = resp.content
                    except Exception as e:
                        st.error(f"Blog generation failed: {e}")
            else:
                st.warning("Provide a title and at least one keyword.")

    if st.session_state.blog_content:
        st.markdown("<hr>", unsafe_allow_html=True)
        st.subheader("🚀 Generated Blog Post")
        with st.expander("Click to View Blog Content", expanded=True):
            st.markdown(st.session_state.blog_content, unsafe_allow_html=True)
        if st.button("📋 Copy to Clipboard"):
            st.code(st.session_state.blog_content, language="markdown")
            st.success("Blog content copied to clipboard!")

if __name__ == "__main__":
    main()
