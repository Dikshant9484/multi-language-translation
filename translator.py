import gradio as gr
from transformers import pipeline

language_model_map = {
    "Hindi": "Helsinki-NLP/opus-mt-en-hi",
    "Bengali": "Helsinki-NLP/opus-mt-en-bn",
    "Tamil": "Helsinki-NLP/opus-mt-en-ta",
    "Gujarati": "Helsinki-NLP/opus-mt-en-gu",
    "Marathi": "Helsinki-NLP/opus-mt-en-mr"
}

def translate_text(text, target_language):
    model_name = language_model_map[target_language]
    translator = pipeline("translation", model=model_name)
    result = translator(text)
    return result[0]["translation_text"]

interface = gr.Interface(
    fn=translate_text,
    inputs=[
        gr.Textbox(lines=4, label="Enter text in English"),
        gr.Dropdown(choices=list(language_model_map.keys()), label="Translate to", value="Hindi")
    ],
    outputs=gr.Textbox(label="Translated Text"),
    title="English to Indian Languages Translator (Lightweight)",
    description="Fast, accurate translation using small models"
)

interface.launch()
