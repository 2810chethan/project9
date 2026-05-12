import streamlit as st
from PIL import Image
import numpy as np

st.title("🔍 Skin Disease Prediction")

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

uploaded_file = st.file_uploader(
    "Upload Skin Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Image", width=300)

    # Temporary Prediction
    predicted_class = "Melanoma"
    confidence = 96.5

    st.success(f"Prediction: {predicted_class}")

    st.info(f"Confidence Score: {confidence:.2f}%")

    st.subheader("Disease Information")

    st.write(disease_info[predicted_class])