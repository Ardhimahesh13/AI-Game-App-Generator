import streamlit as st
import requests
import subprocess
import json
import os
import sys  # Added to get the current Python executable

# --- Page Config ---
st.set_page_config(
    page_title="AI Game Generator",
    page_icon="🎮",
    layout="centered"
)

# --- Custom Styling ---
st.markdown("""
    <style>
    .stTextArea textarea { font-size: 16px; }
    .stButton button {
        background-color: #FF4B4B; color: white; font-size: 18px;
        padding: 10px 24px; border-radius: 8px; border: none; width: 100%;
    }
    .stButton button:hover { background-color: #FF2B2B; color: white; }
    .success-box {
        padding: 1rem; border-radius: 0.5rem; background-color: #D4EDDA;
        color: #155724; margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# --- Configuration ---
# REPLACE THIS URL with your actual n8n Webhook URL
N8N_WEBHOOK_URL = "https://ardi96.app.n8n.cloud/webhook-test/chat" 

# --- Main App ---
st.title("🎮 AI Game & App Generator")
st.markdown("Turn your ideas into playable games instantly using **n8n** and **Python**.")

prompt = st.text_area(
    "Describe your game or app:",
    placeholder="Example: Create a Snake game using Pygame...",
    height=150
)

if st.button("🚀 Run Game App"):
    if not prompt:
        st.warning("Please enter a description first!")
    else:
        status_text = st.empty()
        status_text.info("⏳ Generating your Game... please wait!")
        
        try:
            # 1. Send request to n8n
            payload = {"text": prompt}
            response = requests.post(N8N_WEBHOOK_URL, json=payload)
            
            if response.status_code == 200:
                response_data = response.json()
                
                if "output" in response_data:
                    raw_code = response_data["output"]
                    cleaned_code = raw_code.replace("```python", "").replace("```", "").strip()
                    
                    status_text.empty()
                    st.markdown('<div class="success-box">✅ Game Generated Successfully! Launching...</div>', unsafe_allow_html=True)
                    
                    # 2. Save to file
                    file_name = "Generated_app.py"
                    with open(file_name, "w") as file:
                        file.write(cleaned_code)
                    
                    # 3. Execute with Error Capturing
                    # We use sys.executable to ensure we use the same Python environment
                    result = subprocess.run(
                        [sys.executable, file_name], 
                        capture_output=True, 
                        text=True
                    )
                    
                    # 4. Check for errors
                    if result.returncode != 0:
                        st.error("❌ The game crashed while launching.")
                        st.error("Error Details:")
                        st.code(result.stderr) # This will show you EXACTLY why it failed
                    
                else:
                    status_text.error("⚠️ Error: n8n response missing 'output' key.")
            else:
                status_text.error(f"⚠️ Server Error: {response.status_code}")
                
        except Exception as e:
            status_text.error(f"❌ An error occurred: {str(e)}")