import streamlit as st
import google.generativeai as genai
import pandas as pd
from PIL import Image
import io

# Setup Streamlit Page
st.set_page_config(page_title="Doctor's AI Bill Scanner", layout="centered")
st.title("🩺 Med-Invoice AI Scanner")
st.write("Upload a bill to extract data into Google Sheets format.")

# Configure Gemini AI
# Replace 'YOUR_API_KEY' with your actual key
os_api_key = st.sidebar.text_input("Enter Google API Key", type="password")

if os_api_key:
    genai.configure(api_key=os_api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')

    uploaded_file = st.file_uploader("Take a photo or upload bill", type=['png', 'jpg', 'jpeg'])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Invoice", use_column_width=True)
        
        if st.button("Extract Data"):
            with st.spinner("AI is analyzing the medical invoice..."):
                prompt = """
                Extract the following details from this medical bill into a structured table:
                Vendor Name, GSTIN, Bill No, Date, Particulars (Medicine Name), Quantity, Rate, Batch, Expiry, and Total Amount.
                Format the output as a CSV-ready table.
                """
                # Convert image to bytes for the API
                response = model.generate_content([prompt, image])
                
                st.subheader("Extracted Details")
                st.write(response.text)
                
                # Note: In a full production app, we would parse response.text 
                # directly into a Pandas DataFrame here for CSV download.
                st.success("Data extracted! Copy the table above to your Google Sheet.")
else:
    st.warning("Please enter your Google API Key in the sidebar to start.")

st.info("Tip: Focus on one bill at a time to maintain accuracy and prevent feeling overburdened.")
