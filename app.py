import streamlit as st
from PIL import Image
from checker import check_invoice

st.title("Invoice Completeness Checker")

strict_mode = st.checkbox("Strict Mode (10x cost for partial invoices)", value=True)
uploaded = st.file_uploader("Upload an invoice image", type=["png", "jpg", "jpeg"])

if uploaded is not None:
    img = Image.open(uploaded)
    st.image(img, width=350)

    score, reasons = check_invoice(img)
    min_score = 3 if strict_mode else 2

    if score >= min_score:
        st.success(f"ACCEPTED (Score: {score}/4, needed {min_score}/4)")
    else:
        st.error(f"REJECTED (Score: {score}/4, needed {min_score}/4)")

    for r in reasons:
        st.write("- " + r)