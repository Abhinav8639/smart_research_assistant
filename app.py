import streamlit as st
from backend.document_loader import load_documents, get_vector_store
from backend.research_agent import ResearchAgent
from backend.flexprice import FlexpriceTracker
import os
import json
from datetime import datetime

# Set page config
st.set_page_config(page_title="Smart Research Assistant", layout="wide")

# Initialize session state
if 'vector_store' not in st.session_state:
    st.session_state.vector_store = None
if 'tracker' not in st.session_state:
    st.session_state.tracker = FlexpriceTracker(initial_credits=10)
if 'reports' not in st.session_state:
    st.session_state.reports = []
if 'uploaded_files' not in st.session_state:
    st.session_state.uploaded_files = []

# Sidebar for uploads
st.sidebar.title("Upload Documents")
uploaded_files = st.sidebar.file_uploader("Choose PDF/Text files", accept_multiple_files=True, type=['pdf', 'txt'])

if uploaded_files:
    st.session_state.uploaded_files.extend(uploaded_files)
    st.sidebar.success(f"Uploaded {len(uploaded_files)} new files. Total: {len(st.session_state.uploaded_files)}")

# Load documents if new uploads
if st.session_state.uploaded_files:
    docs = load_documents(st.session_state.uploaded_files)
    st.session_state.vector_store = get_vector_store(docs)
    st.sidebar.info("Documents processed into vector store.")

# Flexprice counter
st.sidebar.title("Usage Tracker")
st.sidebar.metric("Credits Remaining", st.session_state.tracker.credits)
st.sidebar.metric("Questions Asked", st.session_state.tracker.questions_asked)
st.sidebar.metric("Reports Generated", st.session_state.tracker.reports_generated)

# Main page
st.title("🤖 Smart Research Assistant")
st.write("Ask a question, and get a structured report from your uploads and live data.")

# Question input
question = st.text_input("Enter your research question:", key="question")

# Load live data (processed by Pathway)
@st.cache_data(ttl=300)  # Refresh every 5 min
def load_live_data():
    try:
        with open('data/processed_news.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        with open('data/mock_news.json', 'r') as f:
            return json.load(f)

live_data = load_live_data()
st.info(f"Live data loaded: {len(live_data)} articles (last updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}).")

if st.button("Generate Report") and question:
    with st.spinner("Researching..."):
        st.session_state.tracker.charge_question()
        agent = ResearchAgent(
            vector_store=st.session_state.vector_store,
            live_data=live_data,
            hf_model_name="distilbert-base-uncased"  # For embeddings
        )
        report = agent.generate_report(question)
        st.session_state.tracker.charge_report()
        st.session_state.reports.append({
            'question': question,
            'report': report,
            'timestamp': datetime.now().isoformat()
        })
        st.success("Report generated!")

# Display latest report
if st.session_state.reports:
    st.subheader("Latest Report")
    latest = st.session_state.reports[-1]
    st.write(f"**Question:** {latest['question']}")
    st.markdown(latest['report'])

# Dashboard
tab1, tab2 = st.tabs(["Key Takeaways", "All Reports & Sources"])
with tab1:
    if st.session_state.reports:
        st.subheader("Key Takeaways")
        takeaways = "\n".join([r['report'].split('## Key Takeaways')[1].split('\n')[0] for r in st.session_state.reports if '## Key Takeaways' in r['report']])
        st.write(takeaways)
    st.subheader("Sources Overview")
    st.json({
        'Uploaded Files': [f.name for f in st.session_state.uploaded_files],
        'Live Sources': [item['title'] for item in live_data[:3]]
    })

with tab2:
    for i, report in enumerate(st.session_state.reports[-5:], 1):
        st.write(f"**Report {i} (Time: {report['timestamp']}):**")
        st.markdown(report['report'])