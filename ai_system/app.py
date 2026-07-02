import streamlit as st
import pandas as pd
import time

# --------------------------------------------------
# 1. APP CONFIGURATION & STATE INITIALIZATION
# --------------------------------------------------
st.set_page_config(page_title="Industrial Safety AI", page_icon="🏭", layout="wide")

# Initialize our mock database in session_state so uploads persist across clicks
if "knowledge_base" not in st.session_state:
    st.session_state.knowledge_base = pd.DataFrame(columns=["Filename", "Type", "Status"])

if "temporary_docs" not in st.session_state:
    st.session_state.temporary_docs = []

# --------------------------------------------------
# 2. PAGE FUNCTIONS (MODULAR ARCHITECTURE)
# --------------------------------------------------

def render_upload_page():
    """Handles Data Ingestion and Temporary vs Permanent storage routing."""
    st.title("📂 Data Ingestion & Upload")
    st.caption("Upload historical reports, near-miss logs, and safety manuals.")

    upload_mode = st.radio(
        "Select Upload Mode:",
        ["Permanent Storage (Build Knowledge Base)", "Temporary Analysis (Analyze & Discard)"],
        horizontal=True
    )

    uploaded_files = st.file_uploader(
        "Drag and drop PDF, DOCX, or TXT files here", 
        accept_multiple_files=True
    )

    if st.button("Process Documents") and uploaded_files:
        with st.spinner("Extracting text and generating embeddings..."):
            time.sleep(1) # Simulate processing time
            
            for file in uploaded_files:
                if "Permanent" in upload_mode:
                    # Add to our persistent database
                    new_doc = pd.DataFrame({"Filename": [file.name], "Type": ["Report"], "Status": ["Indexed in Vector DB"]})
                    st.session_state.knowledge_base = pd.concat([st.session_state.knowledge_base, new_doc], ignore_index=True)
                else:
                    # Store temporarily for the active session
                    st.session_state.temporary_docs.append(file.name)
            
        st.success(f"Successfully processed {len(uploaded_files)} document(s) for {upload_mode.split('(')[0].strip()}.")


def render_ask_ai_page():
    """The core decision support interface for pre-job planning and RCA."""
    st.title("🤖 Safety Decision Support")
    st.caption("Query historical incidents to guide work permits and root cause analysis.")

    query = st.text_area("Describe the situation or equipment:", placeholder="Example: We are replacing bearings on the primary coal conveyor tomorrow. What historical hazards have happened?")

    if st.button("Generate Historical Match"):
        if not query:
            st.warning("Please enter a query.")
            return

        with st.spinner("Running Hybrid Search (BM25 + Dense Retrieval)..."):
            time.sleep(1.5) # Simulate AI thinking
            
            st.subheader("Historical Match Score: 92%")
            st.info("""
            **AI Assessment:**
            Based on the knowledge base, residual coal dust has ignited from welding sparks during similar bearing replacements in 2021 and 2023.
            
            **Recommended Preventive Actions:**
            * Ensure a dedicated fire watch is present.
            * Mandate a full wash-down of the pulley section prior to hot work.
            """)

            st.subheader("Supporting Evidence")
            with st.expander("Incident Report: Conveyor Fire 2021 (Match: 95%)"):
                st.write("**Equipment:** Primary Coal Conveyor")
                st.write("**Root Cause:** Hot work sparks ignited accumulated dust during maintenance.")
                st.write("**Effective Action Taken:** Instituted mandatory wash-down protocol.")


def render_knowledge_base_page():
    """Administrative view of all permanently stored documents."""
    st.title("📚 Organizational Knowledge Base")
    st.caption("View and manage all documents currently active in the Vector Database.")

    if st.session_state.knowledge_base.empty:
        st.info("The Knowledge Base is currently empty. Go to the Upload tab to add historical reports.")
    else:
        st.dataframe(st.session_state.knowledge_base, use_container_width=True, hide_index=True)
        
        st.divider()
        st.metric("Total Documents Indexed", len(st.session_state.knowledge_base))


# --------------------------------------------------
# 3. SIDEBAR NAVIGATION & ROUTING
# --------------------------------------------------
with st.sidebar:
    st.title("🏭 Industrial AI")
    st.caption("Decision Support System")
    st.divider()
    
    # Navigation selection
    page = st.radio("Navigation", ["Ask AI", "Data Ingestion", "Knowledge Base"])
    
    st.divider()
    st.success("System Status: Online")

# --------------------------------------------------
# 4. MAIN EXECUTION
# --------------------------------------------------
if page == "Ask AI":
    render_ask_ai_page()
elif page == "Data Ingestion":
    render_upload_page()
elif page == "Knowledge Base":
    render_knowledge_base_page()