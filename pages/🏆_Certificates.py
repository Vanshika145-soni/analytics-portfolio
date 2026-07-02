import streamlit as st
import os
import base64

st.set_page_config(page_title="Certificates", page_icon="🏆", layout="wide")

# ---------------- TITLE ----------------
st.title("🏆 Certifications")
st.write("Professional certifications demonstrating skills in Data Analytics, Python, SQL, Power BI and more.")

# ---------------- FUNCTION TO DISPLAY PDF ----------------
def show_pdf(file_path):
    with open(file_path, "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode("utf-8")

    pdf_display = f"""
    <iframe 
        src="data:application/pdf;base64,{base64_pdf}" 
        width="100%" 
        height="300px"
        type="application/pdf">
    </iframe>
    """
    return pdf_display


# ---------------- FOLDER PATH ----------------
CERT_FOLDER = "certificates"

cert_files = os.listdir(CERT_FOLDER)

# sort files (optional clean order)
cert_files = sorted(cert_files)

# ---------------- GRID LAYOUT ----------------
cols = st.columns(3)

for i, file in enumerate(cert_files):
    file_path = os.path.join(CERT_FOLDER, file)

    with cols[i % 3]:
        st.markdown(f"### 📜 {file.replace('.pdf','')}")

        # show PDF preview
        st.markdown(show_pdf(file_path), unsafe_allow_html=True)

        # download button
        with open(file_path, "rb") as f:
            st.download_button(
                label="⬇ Download Certificate",
                data=f,
                file_name=file,
                mime="application/pdf"
            )

        st.markdown("---")