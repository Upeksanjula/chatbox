import streamlit as st
import os
from dotenv import load_dotenv
from utils.ai_engine import get_model, extract_text_from_pdf, generate_policy_summary, generate_adaptation

# Load environment variables
load_dotenv()

# Page Configuration
st.set_page_config(page_title="Policy AI Adaptor", layout="wide", page_icon="🏦")

# --- CUSTOM CSS FOR PROFESSIONAL LOOK ---
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #004b87;
        color: white;
    }
    .stAlert {
        border-radius: 10px;
    }
    /* Custom Card-like container */
    div[data-testid="column"] {
        background-color: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Model
if 'model' not in st.session_state:
    st.session_state.model = get_model()

# --- SIDEBAR: Settings & Info ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2830/2830284.png", width=100)
    st.title("Control Panel")
    st.info("System Status: **Online**")
    st.divider()
    st.subheader("Settings")
    temperature = st.slider("AI Creativity (Temperature)", 0.0, 1.0, 0.3)
    st.caption("Lower values are better for formal policy work.")
    st.divider()
    st.caption("Intake 41 - Data Science Applications and AI")

# --- MAIN HEADER ---
st.title("🏦 AI-Assisted Policy Analysis System")
st.write("Transform complex regulatory frameworks into actionable scenario-based strategies.")

# --- LAYOUT: Left and Right Panel ---
col_left, col_right = st.columns(2, gap="large")

# --- LEFT PANEL: Summarisation ---
with col_left:
    st.subheader("📄 Policy Processing")
    uploaded_file = st.file_uploader("Upload Policy PDF (e.g., CBSL 2024)", type="pdf")
    
    if uploaded_file:
        if st.button("🔍 Generate AI Summary"):
            with st.spinner("Analyzing document structure..."):
                raw_text = extract_text_from_pdf(uploaded_file)
                summary = generate_policy_summary(raw_text, st.session_state.model)
                st.session_state['policy_summary'] = summary
        
        if 'policy_summary' in st.session_state:
            st.markdown("### Extracted Insights")
            st.info(st.session_state['policy_summary'])
            # ADDED: Download Summary
            st.download_button("Download Summary", st.session_state['policy_summary'], file_name="policy_summary.txt")

# --- RIGHT PANEL: Scenario-based generation ---
with col_right:
    st.subheader("🎯 Strategic Adaptation")
    
    scenarios = [
        "Small & Medium Enterprise (SME) Support",
        "Public Transition to Digital Payments",
        "International Investor & Debt Restructuring",
        "Economic Recovery for Rural Communities"
    ]
    
    selected_scenario = st.selectbox("Choose Target Stakeholder:", scenarios)
    
    if st.button("🚀 Draft Adaptation"):
        if 'policy_summary' in st.session_state:
            with st.spinner(f"Contextualizing for {selected_scenario}..."):
                adapted_text = generate_adaptation(
                    st.session_state['policy_summary'], 
                    selected_scenario, 
                    st.session_state.model
                )
                st.session_state['adapted_output'] = adapted_text
        else:
            st.warning("⚠️ Please process a policy document in the left panel first.")

    if 'adapted_output' in st.session_state:
        st.markdown(f"### Adapted Draft: {selected_scenario}")
        st.success(st.session_state['adapted_output'])
        # ADDED: Professional Export
        st.download_button("Export Adapted Policy", st.session_state['adapted_output'], file_name="adapted_policy.md")

# Footer
st.markdown("---")