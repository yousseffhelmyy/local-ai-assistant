import gradio as gr
import requests
from fastapi import FastAPI

LOCAL_OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:7b"


def generate_code(prompt: str):
    if not prompt:
        return "Please enter a prompt."
    try:
        data = {
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_ctx": 4096,
                "num_predict": 1024,
                "temperature": 0.1,
            },
        }
        response = requests.post(LOCAL_OLLAMA_ENDPOINT, json=data, timeout=600)
        response.raise_for_status()
        return response.json().get("response", "No response found.")
    except Exception as e:
        return f"An error occurred: {str(e)}"


gui = gr.Interface(
    fn=generate_code,
    inputs=gr.Textbox(

        lines=3,
        label="Your Prompt",
        placeholder="e.g. Write a Python function that checks if a number is prime",
    ),
    outputs=gr.Textbox(lines=20, label="Generated Code"),
    title="Local AI Coding Assistant",
    description=f"A coding assistant running entirely on my machine with Ollama ({MODEL_NAME}).",
)

app = FastAPI(title="Local AI Coding Assistant")
app = gr.mount_gradio_app(app, gui, path="/")

# Run with: uvicorn app.main:app --reload