import streamlit as st
from agent import run_agent, show_memory

st.set_page_config(page_title="Portfolio Builder AI", page_icon="🧩", layout="wide")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    .stApp {
        background-color: #f4f6fb;
    }

    .navbar {
        background: linear-gradient(90deg, #0f766e, #14b8a6);
        padding: 22px 30px;
        border-radius: 16px;
        margin-bottom: 25px;
        box-shadow: 0 4px 15px rgba(15,118,110,0.25);
    }
    .navbar h1 {
        color: white;
        font-size: 30px;
        font-weight: 700;
        margin: 0;
    }
    .navbar p {
        color: #d9f5f0;
        margin: 4px 0 0 0;
        font-size: 14px;
    }

    div[data-testid="stForm"] {
        background: white;
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.06);
        border: 1px solid #eef0f6;
    }

    .stButton>button, .stFormSubmitButton>button {
        background: linear-gradient(90deg, #0f766e, #14b8a6);
        color: white;
        font-weight: 600;
        border-radius: 10px;
        border: none;
        padding: 10px 0px;
        font-size: 15px;
    }
    .stButton>button:hover, .stFormSubmitButton>button:hover {
        background: linear-gradient(90deg, #0d5f58, #0f766e);
    }

    .section-card {
        background: white;
        border-radius: 16px;
        padding: 22px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.06);
        border: 1px solid #eef0f6;
        margin-bottom: 18px;
    }

    .memory-item {
        background: #f9fafb;
        border-radius: 10px;
        padding: 10px 14px;
        margin-bottom: 8px;
        border-left: 3px solid #14b8a6;
    }

    h2, h3 {
        color: #1f2937;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="navbar">
    <h1>🧩 Portfolio Builder AI</h1>
    <p>Turn any project description into a GitHub README, LinkedIn post, and skill summary — instantly</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1.5])

with col1:
    st.markdown("### 📋 Describe Your Project")
    with st.form("portfolio_form"):
        description = st.text_area(
            "Project Description",
            placeholder="e.g. I trained a YOLOv8 model to detect safety helmets in construction site images, using Roboflow for annotation and Google Colab for training.",
            height=130
        )
        tools_used = st.text_input(
            "Tools & Technologies Used",
            placeholder="e.g. Python, YOLOv8, Roboflow, Google Colab, Gradio"
        )
        submitted = st.form_submit_button("Generate Portfolio Package 🚀", use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 🕘 Recent Projects")
    memory = show_memory()
    if not memory:
        st.caption("No previous projects yet — generate your first package!")
    else:
        for entry in memory:
            st.markdown(f"""
            <div class="memory-item">
                <b>{entry['description'][:45]}</b><br>
                <span style="color:#6b7280; font-size:12px;">
                    {entry['tools_used'][:40]} • {entry['created_at'][:16]}
                </span>
            </div>
            """, unsafe_allow_html=True)

with col2:
    if submitted:
        if not description.strip() or not tools_used.strip():
            st.error("Please fill in both the project description and tools used.")
        else:
            with st.spinner("🤖 Agent is writing your README, LinkedIn post, and extracting skills..."):
                result = run_agent(description, tools_used)

            st.markdown("### ✅ Your Portfolio Package is Ready")

            tab1, tab2, tab3, tab4 = st.tabs(["📄 README", "💼 LinkedIn Post", "🛠️ Skills Extracted", "🔍 AI Review"])

            with tab1:
                st.markdown('<div class="section-card">', unsafe_allow_html=True)
                st.markdown(result["readme"])
                st.markdown('</div>', unsafe_allow_html=True)

            with tab2:
                st.markdown('<div class="section-card">', unsafe_allow_html=True)
                st.write(result["linkedin_post"])
                st.markdown('</div>', unsafe_allow_html=True)

            with tab3:
                st.markdown('<div class="section-card">', unsafe_allow_html=True)
                st.markdown(result["skills"])
                st.markdown('</div>', unsafe_allow_html=True)

            with tab4:
                st.markdown('<div class="section-card">', unsafe_allow_html=True)
                st.write(result["review"])
                st.markdown('</div>', unsafe_allow_html=True)

            st.caption(f"💾 Saved to: `{result['saved_file']}`")
    else:
        st.markdown("""
        <div class="section-card" style="text-align:center; padding:60px 20px;">
            <h2>👋 Welcome to Portfolio Builder AI</h2>
            <p style="color:#6b7280;">Describe any project you've built on the left, and your AI agent will
            generate a professional README, a ready-to-post LinkedIn update, and a breakdown of the skills
            it demonstrates.</p>
        </div>
        """, unsafe_allow_html=True)