import streamlit as st
import requests
import json

# Backend URL
API_URL = "http://localhost:8000"

st.set_page_config(page_title="AI-Powered ATS", layout="wide")

st.title("🤖 AI-Powered ATS MVP")

# Sidebar for Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    top_k = st.slider("Top Candidates", 1, 10, 5)
    st.divider()
    
    st.subheader("⚠️ Management")
    if st.button("🗑️ Reset Database", type="secondary"):
        with st.spinner("Resetting..."):
            try:
                res = requests.delete(f"{API_URL}/candidates/reset")
                if res.status_code == 200:
                    st.success("Database cleared!")
                    if "match_results" in st.session_state:
                         del st.session_state["match_results"]
                else:
                    st.error("Failed to reset.")
            except Exception as e:
                st.error(f"Error: {e}")
                
    st.divider()
    st.info("Upload a JD to unlock candidate analysis.")

# --- SECTION 1: JD UPLOAD ---
st.header("1️⃣ Job Description")
jd_text = st.text_area("Paste Job Description Here", height=200, key="jd_input")

if st.button("Analyze JD"):
    if jd_text:
        with st.spinner("Parsing JD with AI..."):
            try:
                response = requests.post(f"{API_URL}/job/upload", json={"jd_text": jd_text})
                if response.status_code == 200:
                    parsed_jd = response.json()
                    st.success("✅ JD Parsed Successfully!")
                    
                    st.session_state["current_jd_text"] = jd_text
                    st.session_state["parsed_jd"] = parsed_jd
                    # Clear previous results if new JD
                    if "match_results" in st.session_state:
                        del st.session_state["match_results"]
                    
                    with st.expander("View Extracted Skills & Requirements", expanded=True):
                        st.json(parsed_jd)
                else:
                    st.error(f"Error: {response.text}")
            except Exception as e:
                st.error(f"Failed to connect to backend: {e}")
    else:
        st.warning("Please paste a JD first.")

st.divider()

# --- SECTION 2: CANDIDATE ANALYSIS (Conditional) ---
st.header("2️⃣ Candidate Analysis")

if "parsed_jd" not in st.session_state:
    st.markdown("🔒 *Please analyze a Job Description above to unlock this section.*")
else:
    st.markdown("🔓 **Candidate Matching is Active**")
    
    col_ingest_1, col_ingest_2 = st.columns(2)
    
    with col_ingest_1:
        st.subheader("Step 1: Ingest Data")
        if st.button("🔄 Ingest Local Resumes", use_container_width=True):
            with st.spinner("Ingesting resumes..."):
                try:
                    res = requests.post(f"{API_URL}/candidates/ingest")
                    if res.status_code == 200:
                        st.success("Local ingestion started!")
                    else:
                        st.error("Failed.")
                except Exception as e:
                    st.error(f"Error: {e}")

    with col_ingest_2:
        st.subheader("Step 2: External Sources")
        if st.button("🌐 Ingest External Profiles (Mock)", use_container_width=True):
            with st.spinner("Fetching from LinkedIn/Naukri..."):
                try:
                    res = requests.post(f"{API_URL}/candidates/ingest-external")
                    if res.status_code == 200:
                        st.success("External ingestion started!")
                    else:
                        st.error("Failed.")
                except Exception as e:
                    st.error(f"Error: {e}")

    st.divider()

    # --- SECTION 3: SCREENING (Full Width) ---
    st.header("3️⃣ Screening & Results")
    
    # Use session state to persist results
    if st.button("🔍 Find Best Matches", type="primary", use_container_width=True):
        if "current_jd_text" in st.session_state:
            with st.spinner("Running AI Scoring & Ranking..."):
                try:
                    payload = {
                        "jd_text": st.session_state["current_jd_text"],
                        "top_k": top_k
                    }
                    response = requests.post(f"{API_URL}/screen/match", json=payload)
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.session_state["match_results"] = data.get("candidates", [])
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Failed to match: {e}")
    
    # Display Results from Session State
    if "match_results" in st.session_state and st.session_state["match_results"]:
        candidates = st.session_state["match_results"]
        st.success(f"Found {len(candidates)} Matches")
        st.markdown("### 🏆 Ranked Shortlist")
        
        for i, cand in enumerate(candidates):
            score = cand.get("score", {})
            meta = cand.get("metadata", {})
            source = meta.get('source', 'Local File')
            
            # Profile Link Logic
            if source == "LinkedIn":
                profile_link = "https://linkedin.com/in/mock-profile"
            elif source == "Naukri":
                profile_link = "https://naukri.com/mock-profile"
            elif source == "Indeed":
                profile_link = "https://indeed.com/mock-profile"
            else:
                profile_link = f"file:///{meta.get('filename', 'local')}"
            
            with st.expander(f"#{i+1} {meta.get('name', 'Unknown')} | Match: {score.get('final_match_score', 0)}%", expanded=(i==0)):
                
                # Details Row
                c1, c2, c3 = st.columns(3)
                with c1:
                    st.markdown(f"**📧 Email:** {meta.get('email', 'N/A')}")
                with c2:
                    st.markdown(f"**🌍 Source:** {source}")
                with c3:
                    st.markdown(f"**🔗 Profile:** [View Profile]({profile_link})")
                
                st.markdown(f"**💡 AI Summary:** {score.get('summary', 'N/A')}")
                
                # Metrics Row
                m1, m2, m3 = st.columns(3)
                try:
                    m1.progress(score.get('skill_match_score', 0)/100, text=f"Skills: {score.get('skill_match_score', 0)}%")
                    m2.progress(score.get('experience_match_score', 0)/100, text=f"Experience: {score.get('experience_match_score', 0)}%")
                    m3.progress(score.get('fit_score', 0)/100, text=f"Overall Fit: {score.get('fit_score', 0)}%")
                except Exception:
                    st.warning("Could not display progress bars due to invalid score data.")

                # Lists Row
                l1, l2 = st.columns(2)
                with l1:
                    st.write("**✅ Strengths**")
                    for s in score.get("strengths", []):
                        st.markdown(f"- {s}")
                with l2:
                    st.write("**⚠️ Gaps / Missing**")
                    for g in (score.get("missing_skills", []) + score.get("gaps", [])):
                        st.markdown(f"- {g}")
    elif "match_results" in st.session_state and not st.session_state["match_results"]:
        st.warning("No matching candidates found.")
