import streamlit as st
import pandas as pd
import pytesseract
from PIL import Image
import re

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.set_page_config(page_title="Invoice OCR Parser Pro+", layout="wide")

st.title("📄 Invoice OCR Parser Pro+")

st.markdown("AI-powered invoice field extraction for finance operations.")

uploaded_file = st.file_uploader(
    "Upload Invoice Image",
    type=["png", "jpg", "jpeg"]
)

def find_match(pattern, text):
    m = re.search(pattern, text, re.I)
    return m.group(1).strip() if m else "Not Found"

def extract_fields(text):

    vendor = text.split("\n")[0].strip() if text else "Not Found"

    invoice_no = find_match(r"Invoice No\.?\s*[:\-]?\s*([A-Z0-9\-]+)", text)
    invoice_date = find_match(r"Invoice Date\s*[:\-]?\s*(\d{2}/\d{2}/\d{4})", text)
    due_date = find_match(r"Due Date\s*[:\-]?\s*(\d{2}/\d{2}/\d{4})", text)
    po_no = find_match(r"PO Number\s*[:\-]?\s*([A-Z0-9\-]+)", text)
    gstin = find_match(r"GSTIN[:\s]*([A-Z0-9]+)", text)

    amounts = re.findall(r"\d{1,3}(?:,\d{3})*(?:\.\d{2})", text)
    total_amount = amounts[-1] if amounts else "Not Found"

    return {
        "Vendor Name": vendor,
        "Invoice Number": invoice_no,
        "Invoice Date": invoice_date,
        "Due Date": due_date,
        "PO Number": po_no,
        "GSTIN": gstin,
        "Total Amount": total_amount
    }

if uploaded_file:

    image = Image.open(uploaded_file)

    st.subheader("🖼 Uploaded Invoice")
    st.image(image, use_container_width=True)

    text = pytesseract.image_to_string(image)

    fields = extract_fields(text)

    st.markdown("---")

    # KPI Cards
    c1, c2, c3 = st.columns(3)
    c1.metric("📄 Files Processed", 1)
    c2.metric("🔍 Fields Extracted", len(fields))
    c3.metric("💰 Amount", fields["Total Amount"])

    st.markdown("---")

    st.subheader("📝 OCR Extracted Text")
    st.text_area("Detected Text", text, height=250)

    st.subheader("📊 Parsed Invoice Data")

    df = pd.DataFrame({
        "Field": list(fields.keys()),
        "Value": list(fields.values())
    })

    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Parsed Report",
        csv,
        "invoice_parsed_report.csv",
        "text/csv"
    )