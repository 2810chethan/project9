import streamlit as st

st.set_page_config(
    page_title="AI Skin Disease Detection",
    page_icon="🩺",
    layout="wide"
)

# Background Color
st.markdown("""
<style>
.stApp {
    background-color: #f5f7fa;
}
</style>
""", unsafe_allow_html=True)

# Main Title
st.title("🩺 AI Skin Disease Detection System")

st.write("""
Welcome to the AI-powered skin disease detection application.

### Features
- Upload skin images
- Detect skin diseases using AI
- View confidence score
- Simple and user-friendly interface
""")

# Image
st.image(
    "https://images.unsplash.com/photo-1584515933487-779824d29309",
    use_container_width=True
)

st.success("Use the sidebar to navigate through pages.")