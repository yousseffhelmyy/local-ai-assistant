# Local AI Coding Assistant

A coding assistant that runs entirely on my machine using Ollama (qwen2.5-coder:7b) with a Gradio interface served by FastAPI.

## Run
1. Install Ollama and run: ollama pull qwen2.5-coder:7b
2. pip install -r requirements.txt
3. uvicorn app.main:app --reload
4. Open http://127.0.0.1:8000