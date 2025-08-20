import gradio as gr
from transformers import pipeline

# Load the multilingual NLLB model
translator = pipeline("translation", model="facebook/nllb-200-distilled-600M")

# Mapping of languages (add more as needed)
language_map = {
    "English": "eng_Latn",
    "Hindi": "hin_Deva",
    "Bengali": "ben_Beng",
    "Tamil": "tam_Taml",
    "Telugu": "tel_Telu",
    "Gujarati": "guj_Gujr",
    "Kannada": "kan_Knda",
    "Malayalam": "mal_Mlym",
    "Odia": "ory_Orya",
    "Punjabi": "pan_Guru",
    "Marathi": "mar_Deva",
    "Assamese": "asm_Beng",
    "Urdu": "urd_Arab",
    "Arabic": "arb_Arab",
    "French": "fra_Latn",
    "German": "deu_Latn",
    "Spanish": "spa_Latn",
    "Russian": "rus_Cyrl",
    "Chinese (Simplified)": "zho_Hans",
    "Chinese (Traditional)": "zho_Hant",
    "Japanese": "jpn_Jpan",
    "Korean": "kor_Hang",
    "Nepali": "npi_Deva"
    # 👉 Add more from your full list if needed
}

# Translation function
def translate_text(text, source_language, target_language):
    src_code = language_map[source_language]
    tgt_code = language_map[target_language]
    result = translator(text, src_lang=src_code, tgt_lang=tgt_code)
    return result[0]['translation_text']

# Gradio interface
interface = gr.Interface(
    fn=translate_text,
    inputs=[
        gr.Textbox(lines=4, label="Enter Text"),
        gr.Dropdown(choices=list(language_map.keys()), label="Source Language", value="English"),
        gr.Dropdown(choices=list(language_map.keys()), label="Target Language", value="Hindi")
    ],
    outputs=gr.Textbox(label="Translated Text"),
    title="Multilingual Translator (NLLB-200 Distilled)",
    description="Supports 200 languages using Meta's NLLB-200 model"
)

interface.launch() explain thes code line by line 


