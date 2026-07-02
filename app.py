import streamlit as st

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="Vanshika Soni | Data Analytics Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------
# LOAD CSS
# -------------------------------------------------
def load_css():
    with open("css/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
with st.sidebar:

    st.image("assets/profile.png", width=170)

    st.markdown(
        """
        <div style="text-align:center;">

        <h2 style="margin-bottom:0px;">
        Vanshika Soni
        </h2>

        <p style="color:#2563EB;font-size:17px;font-weight:600;">
        Data Analyst
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### 👩‍💻 About")

    st.write(
        """
        Passionate about transforming raw data into
        meaningful business insights using analytics,
        visualization, and machine learning.
        """
    )

    st.markdown("---")

    st.markdown("### 🛠 Tech Stack")

    st.markdown("""
- 🐍 Python
- 🗄 SQL
- 📊 Power BI
- 📈 Excel
- 🤖 Machine Learning
- 📉 Statistics
- 📦 Pandas
- 🔢 NumPy
- 🎨 Streamlit
""")

    st.markdown("---")

    st.markdown("### 📍 Location")

    st.write("Indore, Madhya Pradesh")

    st.markdown("### 📧 Email")

    st.write("sonivanshika14@gmail.com")

    st.markdown("---")

    st.markdown("### 🌐 Connect")

    st.markdown(
        "[💼 LinkedIn](https://www.linkedin.com/in/vanshika-soni-b58216328/)"
    )

    st.markdown(
        "[💻 GitHub](https://github.com/YOUR_USERNAME)"
    )

    st.markdown("---")

    st.caption("© 2026 Vanshika Soni")

# -------------------------------------------------
# HOME PAGE MESSAGE
# -------------------------------------------------

st.markdown(
"""
# 👋 Welcome

Welcome to my **Data Analytics Portfolio**.

Use the navigation menu on the left to explore:

- 🏠 Home
- 👩 About
- 🚀 Projects
- 🏆 Certifications
- 📄 Resume
- 📞 Contact

This portfolio showcases my work in **Data Analytics, Business Intelligence, Machine Learning, SQL, Python, and Power BI**, along with interactive dashboards and real-world analytics projects.
"""
)

st.info(
    "👈 Select a page from the sidebar to explore my portfolio."
)

st.markdown("---")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Projects", "7+")

with c2:
    st.metric("Dashboards", "15+")

with c3:
    st.metric("Certificates", "10+")

with c4:
    st.metric("CGPA", "3.83")

st.markdown("---")

st.markdown(
"""
<div class="footer">

Designed & Developed with ❤️ by <b>Vanshika Soni</b>

</div>
""",
unsafe_allow_html=True
)