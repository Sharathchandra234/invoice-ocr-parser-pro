import streamlit as st
import pandas as pd
from PIL import Image

st.set_page_config(page_title="Invoice OCR Parser Pro+", layout="wide")

st.title("📄 Invoice OCR Parser Pro+")

st.markdown("AI-powered invoice field extraction demo for finance operations.")

uploaded_file = st.file_uploader(
    "Upload Invoice Image",
    type=["png", "jpg", "jpeg"]
)

def extract_demo_fields():
    return {
        "Vendor Name": "Techno Soft Solutions Pvt. Ltd.",
        "Invoice Number": "INV2024-0758",
        "Invoice Date": "15/05/2024",
        "Due Date": "29/05/2024",
        "PO Number": "PO-5521",
        "GSTIN": "06AABCT1234Q1Z6",
        "Total Amount": "69,053.60"
    }

if uploaded_file:
    image = Image.open(uploaded_file)

    st.subheader("🖼 Uploaded Invoice")
    st.image(image, use_container_width=True)

    st.success("Invoice processed successfully.")

    fields = extract_demo_fields()

    c1, c2, c3 = st.columns(3)
    c1.metric("📄 Files Processed", 1)
    c2.metric("🔍 Fields Extracted", len(fields))
    c3.metric("💰 Amount", fields["Total Amount"])

    st.markdown("---")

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
else:
    st.info("Upload an invoice image to begin.")
