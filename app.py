import os
import streamlit as st
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv

# Load environment variables from .env file (for local development)
load_dotenv()

# Streamlit Page Configuration
st.set_page_config(
    page_title="Cuisine & Food Analyzer",
    page_icon="🍳",
    layout="centered"
)

st.title("🍳 Cuisine & Food Analyzer")
st.write("Upload a food image to identify items, cuisine type, and calorie estimates.")

# Sidebar for API Key Management
st.sidebar.header("Configuration")
api_key_input = st.sidebar.text_input(
    "Enter Gemini API Key",
    type="password",
    help="Enter your API key here or set GEMINI_API_KEY in your environment variables."
)

# Fetch API Key from Sidebar input OR Environment Variable
api_key = api_key_input or os.getenv("GEMINI_API_KEY")

# File Uploader
uploaded_file = st.file_uploader(
    "Choose a food image...",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

# Custom Prompt Options
user_prompt = st.text_input(
    "Custom Instructions (Optional):",
    value="Identify the cuisine, list all visible food items, and provide estimated calorie content."
)

if st.button("Analyze Image", type="primary"):
    if not api_key:
        st.error("Please enter your Gemini API Key in the sidebar or set it in your environment variables.")
    elif uploaded_file is None:
        st.error("Please upload an image first.")
    else:
        try:
            with st.spinner("Analyzing your food image..."):
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel("gemini-3.6-flash")
                
                response = model.generate_content([user_prompt, image])
                
                st.subheader("Analysis Result:")
                st.write(response.text)
        except Exception as e:
            st.error(f"An error occurred: {e}")