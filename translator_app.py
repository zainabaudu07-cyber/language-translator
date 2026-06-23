import streamlit as st
import speech_recognition as sr
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import tempfile

# 1. Custom Page Styling & Configurations
st.set_page_config(
    page_title="Naija Speak - Local Voice Translator",
    page_icon="🇳🇬",
    layout="centered"
)

# Custom Styling for Nigerian Identity
st.markdown("""
    <style>
    .main {
        background-color: #f7fafc;
    }
    .stTitle {
        color: #008751; /* Nigerian Green */
        font-family: 'Helvetica Neue', sans-serif;
        text-align: center;
        font-weight: 800;
        margin-bottom: 5px;
    }
    .sub-heading {
        text-align: center;
        color: #555555;
        font-size: 1.1rem;
        margin-bottom: 30px;
    }
    .custom-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #008751;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='stTitle'>🇳🇬 NaijaSpeak Live</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-heading'>Translate instantly between Hausa, Igbo, Yoruba & English for FREE.</p>", unsafe_allow_html=True)

# 2. Languages Setup Map
languages_map = {
    "English": {"code_trans": "en", "code_speech": "en-NG", "code_tts": "en"},
    "Yoruba (Èdè Yorùbá)": {"code_trans": "yo", "code_speech": "yo-NG", "code_tts": "yo"},
    "Hausa (Harshen Hausa)": {"code_trans": "ha", "code_speech": "ha-NG", "code_tts": "ha"},
    "Igbo (Asụsụ Igbo)": {"code_trans": "ig", "code_speech": "ig-NG", "code_tts": "ig"}
}

# 3. User Controls Layout
col1, col2 = st.columns(2)

with col1:
    source_lang_name = st.selectbox("Select Source Language:", list(languages_map.keys()), index=1) # Default: Yoruba

with col2:
    # Auto-adjust target to English if source is local, or local if source is English
    default_target_idx = 0 if source_lang_name != "English" else 1
    target_lang_name = st.selectbox("Translate to:", list(languages_map.keys()), index=default_target_idx)

source_lang = languages_map[source_lang_name]
target_lang = languages_map[target_lang_name]

if source_lang_name == target_lang_name:
    st.warning("⚠️ Source and target languages are the same. Please choose different languages to translate.")

# 4. Input Method: Voice or Manual Type
input_mode = st.radio("Choose Input Mode:", ["🎙️ Voice Input", "✍️ Type Text"], horizontal=True)

text_to_translate = ""

if input_mode == "🎙️ Voice Input":
    # Streamlit Browser Mic Recorder
    audio_file = st.audio_input(f"Tap and record yourself speaking in {source_lang_name}")
    
    if audio_file is not None:
        with st.spinner("🎙️ Transcribing local dialect..."):
            # Save the recorded raw file locally as temporary audio
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_audio:
                temp_audio.write(audio_file.read())
                temp_audio_path = temp_audio.name
            
            # Run local speech-to-text algorithm via Google free-tier engine
            recognizer = sr.Recognizer()
            try:
                with sr.AudioFile(temp_audio_path) as source:
                    audio_data = recognizer.record(source)
                
                # Recognize using specific localized Nigerian codes
                transcription = recognizer.recognize_google(
                    audio_data, 
                    language=source_lang["code_speech"]
                )
                text_to_translate = transcription
                
            except sr.UnknownValueError:
                st.error("❌ System couldn't understand the voice. Ensure you spoke clearly and selected the matching language.")
            except sr.RequestError as e:
                st.error("🌍 Connection error to free transcription database. Please check your internet connection.")
            except Exception as e:
                st.error("💡 File format conver
