LLM Chatbot
------------

A dual-engine AI chatbot project built with Streamlit, featuring two separate chatbot implementations:
	•	Groq LLaMA Chatbot (using Groq API)
	•	Vertex AI Gemini Chatbot (using Google Cloud Vertex AI Generative Models)

Each chatbot runs independently inside its own folder, with its own environment variables and Python script.

-----------------------------------
Features
-----------------------------------

Groq Chatbot
	•	Powered by LLaMA-3.1 8B Instant
	•	Fully streaming responses
	•	Fast inference via Groq API

Vertex AI Chatbot
	•	Powered by Gemini models on Vertex AI
	•	Supports rich text and multiline responses
	•	Requires Google Cloud credentials

-----------------------------------
Groq Chatbot Setup
-----------------------------------

1) Install dependencies  

   pip install streamlit groq python-dotenv

2) Add your Groq API key  

    Create groq/.env  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;GROQ_API_KEY=your_key_here

    Run the Groq chatbot  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cd groq  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;streamlit run streamlit_groq_chatbot.py  

-----------------------------------
Vertex AI Chatbot Setup
-----------------------------------

1) Install dependencies  
   pip install streamlit google-cloud-aiplatform google-auth python-dotenv

2) Add your VertexAI environment variables

    Create vertexai/.env  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;GCP_PROJECT_ID=your_project_id  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;GCP_LOCATION=your_prefered_location  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;GEMINI_MODEL=your_prefered_model  

    Authenticate using Google Cloud  
    gcloud auth application-default login

    Run the Vertex AI chatbot  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cd vertexai  
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;streamlit run streamlit_vertexai_chatbot.py
