# app.py
# This is the main file. Run it with: streamlit run app.py
# It creates a simple web interface where the user can:
#   1. Upload a bill image
#   2. Click a button to process it
#   3. See the extracted data
#   4. Download the filled Excel

import streamlit as st
from PIL import Image
import tempfile
import os

# Import our custom modules
from extract import extract_text
from parser import parse_bill
from excel_fill import fill_excel

# --- Page setup ---
st.set_page_config(page_title="Electricity Bill Analyzer", page_icon="⚡")
st.title("⚡ Electricity Bill Analyzer")
st.write("Upload your electricity bill image to extract data and fill an Excel report.")

# --- Step 1: File Upload ---
st.subheader("Step 1: Upload Bill Image")
uploaded_file = st.file_uploader(
    "Choose an image file", 
    type=["png", "jpg", "jpeg"],
    help="Upload a clear photo of your electricity bill"
)

# If a file was uploaded, show it on screen
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Bill", use_column_width=True)
    st.success("Image uploaded successfully!")

# --- Step 2: Process Button ---
st.subheader("Step 2: Extract Data")

if uploaded_file is not None:
    if st.button("🔍 Process Bill", type="primary"):
        
        # Show a loading spinner while we work
        with st.spinner("Reading text from image... (this may take 10-20 seconds)"):
            
            # Save the uploaded file to a temporary location on disk
            # (EasyOCR needs a file path, not an in-memory file)
            with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_path = tmp_file.name

            # Run OCR to get raw text
            raw_text = extract_text(tmp_path)
            
            # Clean up temp file
            os.unlink(tmp_path)
        
        st.success("OCR complete!")
        
        # Optional: show the raw OCR text (useful for debugging)
        with st.expander("📄 View Raw OCR Text (optional)"):
            st.text(raw_text)
        
        # Parse the important values from the text
        with st.spinner("Extracting key values..."):
            extracted_data = parse_bill(raw_text)
        
        # Save the extracted data in session state so we can use it later
        st.session_state['extracted_data'] = extracted_data
        st.session_state['raw_text'] = raw_text

# --- Step 3: Show Extracted Data ---
if 'extracted_data' in st.session_state:
    st.subheader("Step 3: Extracted Values")
    
    data = st.session_state['extracted_data']
    
    # Show data in a nice 3-column layout
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Units Consumed", f"{data['units']} units")
    with col2:
        st.metric("Bill Amount", f"₹ {data['amount']}")
    with col3:
        st.metric("Load", f"{data['load']} kW")
    
    # Also show as a dictionary (as required by the assignment)
    st.write("**Extracted Data Dictionary:**")
    st.json(data)

    # --- Step 4: Download Excel ---
    st.subheader("Step 4: Download Filled Excel")
    
    if st.button("📊 Generate Excel Report"):
        with st.spinner("Filling Excel template..."):
            output_path = fill_excel(data)
        
        # Read the file and offer it as a download
        with open(output_path, 'rb') as f:
            excel_bytes = f.read()
        
        st.download_button(
            label="⬇️ Download Excel File",
            data=excel_bytes,
            file_name="electricity_bill_analysis.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        
        # Clean up the generated file
        os.unlink(output_path)
        
        st.success("Excel file is ready for download!")

else:
    if uploaded_file is None:
        st.info("👆 Please upload a bill image first.")
    else:
        st.info("👆 Click 'Process Bill' to extract data.")
