Smart Research Assistant
A full-stack AI-powered research assistant that generates structured, evidence-based reports from uploaded documents (PDFs/text) and mock live data sources, with usage-based billing tracking. Built with free, open-source language models for accessibility.
Overview
The Smart Research Assistant addresses the challenge of fragmented research tools by providing a unified platform to:

Upload documents (PDFs or text files).
Ask research questions.
Generate concise reports with key takeaways and citations.
Simulate live data updates (e.g., news/blogs) using a mock ingestion script.
Track usage with a mock billing system (Flexprice).

Ideal for students, researchers, and startups, this tool saves time and ensures trustworthy insights. The project is designed to be extensible into a SaaS model with per-report billing.
Features

User-Friendly Interface: Streamlit-based frontend for uploading files, asking questions, and viewing reports.
Report Generation: Summarizes answers from uploaded documents and mock live data, with citations for trust.
Mock Live Data: Simulates incremental news/blog updates (new items added every 10 seconds).
Usage Tracking: Mock Flexprice system tracks questions asked and reports generated, with a credit-based billing model.
Dashboard: Displays key takeaways, source overview, and recent reports.
Free LLMs: Uses facebook/bart-large-cnn for summarization and distilbert-base-uncased for embeddings, running locally.
          

Setup
Prerequisites

Python: Version 3.9+ (tested with 3.9.9 on Windows).
Git: For cloning the repository.
Hardware: CPU (GPU optional for faster inference).

Installation

Clone the Repository:
git clone https://github.com/your-username/smart-research-assistant.git
cd smart-research-assistant

Replace your-username with your GitHub username.

Install Dependencies:
pip install -r requirements.txt

Dependencies include streamlit, langchain, transformers, torch, sentence-transformers, and more (see requirements.txt).

Run Mock Live Ingestion:In a terminal, start the mock data ingestion script to simulate live updates:
python pathway/live_ingester.py

This updates data/processed_news.json every 10 seconds with new mock news items.

Run the App:In another terminal, launch the Streamlit app:
streamlit run app.py

Open http://localhost:8501 in your browser.



<img width="1904" height="923" alt="image" src="https://github.com/user-attachments/assets/25493bd7-bb95-40de-aa76-fe4afff01746" />

Usage

Upload Documents: Use the sidebar to upload PDFs or text files.
Ask a Question: Enter a research question (e.g., “What are recent AI trends?”).
Generate Report: Click “Generate Report” to view a structured report with takeaways and citations.
View Dashboard: Check the “Key Takeaways” and “All Reports & Sources” tabs for summaries and source details.
Monitor Usage: The sidebar shows remaining credits, questions asked, and reports generated (starts with 10 credits, 1 credit per question/report).
Live Data Updates: Refresh the app to see new mock news data in reports.

Tech Stack

Frontend: Streamlit for the web interface.
Backend: LangChain for retrieval-augmented generation (RAG), FAISS for vector storage.
LLMs: Hugging Face Transformers (facebook/bart-large-cnn for summarization, distilbert-base-uncased for embeddings), running locally.
Live Data: Mock ingestion script (replaces Pathway for simplicity).
Billing: Custom Flexprice class for mock usage tracking.

Notes

Local Inference: No API keys are required, as the project uses local models. For cloud-based inference, add a .env file with HF_API_TOKEN (Hugging Face API token) and modify research_agent.py.
Mock Live Data: The live_ingester.py script simulates incremental updates. For production, replace with a real data source (e.g., news API).
Performance: Local inference may be slow on CPU. Use a GPU or Hugging Face Inference API for faster processing.
Extensibility: Add a real billing system (e.g., Stripe) and live data API for a SaaS deployment.

Contributing
Contributions are welcome! To contribute:

Fork the repository.
Create a feature branch: git checkout -b feature-name.
Commit changes: git commit -m "Add feature".
Push to GitHub: git push origin feature-name.
Open a pull request.

License
This project is licensed under the MIT License.
