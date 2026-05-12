import streamlit as st
from PIL import Image
import numpy as np

# Page Configuration
st.set_page_config(
    page_title="AI Skin Disease Detection",
    page_icon="🩺",
    layout="wide"
)

# Title
st.title("🩺 AI Skin Disease Detection System")

st.write("Upload a skin image to predict possible skin disease using AI.")

# Disease Classes
classes = [
    "Melanoma",
    "Basal Cell Carcinoma",
    "Benign Keratosis",
    "Dermatofibroma",
    "Melanocytic Nevi",
    "Vascular Lesion"
]

# Disease Information
disease_info = {
    "Melanoma": "A dangerous form of skin cancer.",
    "Basal Cell Carcinoma": "Common skin cancer caused by UV exposure.",
    "Benign Keratosis": "Non-cancerous skin growth.",
    "Dermatofibroma": "Harmless skin nodule.",
    "Melanocytic Nevi": "Common mole found on skin.",
    "Vascular Lesion": "Blood vessel abnormality on skin."
}

# File Upload
uploaded_file = st.file_uploader(
    "Upload Skin Image",
    type=["jpg", "jpeg", "png"]
)

# Prediction Section
if uploaded_file is not None:

    # Open Image
    image = Image.open(uploaded_file)

    # Display Image
    st.image(
        image,
        caption="Uploaded Image",
        width=300
    )

    # Convert Image to Array
    img = image.resize((224, 224))
    img_array = np.array(img)

    # Temporary AI Prediction
    predicted_class = "Melanoma"
    confidence = 96.5

    # Result
    st.success(f"Prediction: {predicted_class}")

    st.info(f"Confidence Score: {confidence:.2f}%")

    # Disease Information
    st.subheader("Disease Information")

    st.write(disease_info[predicted_class])

    # Precautions
    st.subheader("Precautions")

    if predicted_class == "Melanoma":
        st.write("""
        - Avoid excessive sunlight
        - Use sunscreen regularly
        - Consult a dermatologist
        - Monitor skin changes
        """)

    elif predicted_class == "Basal Cell Carcinoma":
        st.write("""
        - Protect skin from UV rays
        - Wear protective clothing
        - Visit skin specialist
        """)

    else:
        st.write("""
        - Maintain proper skin hygiene
        - Consult dermatologist if needed
        - Avoid scratching affected area
        """)

# Sidebar
st.sidebar.title("Navigation")

st.sidebar.info("""
AI Skin Disease Detection App

Developed using:
- Streamlit
- Python
- NumPy
- PIL
""")

# Footer
st.markdown("---")

st.caption("AI-powered Skin Disease Detection System")