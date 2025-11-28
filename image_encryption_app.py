import streamlit as st
import numpy as np
import cv2
from PIL import Image
import io

# --------------------------------
# IMAGE ENCRYPTION FUNCTIONS
# --------------------------------
def encrypt_image(img_array, key):
    """Encrypt the image using XOR operation."""
    encrypted_array = np.bitwise_xor(img_array, key)
    return encrypted_array

def decrypt_image(img_array, key):
    """Decrypt the image using XOR operation."""
    decrypted_array = np.bitwise_xor(img_array, key)
    return decrypted_array

def convert_to_bytes(img_array):
    """Convert NumPy array to bytes for download."""
    success, buffer = cv2.imencode('.png', img_array)
    if not success:
        raise ValueError("Could not encode image for download.")
    return io.BytesIO(buffer)

# --------------------------------
# STREAMLIT FRONTEND
# --------------------------------
st.set_page_config(page_title="🔒 Image Encryption App", page_icon="🔐")

st.title("🔒 Image Encryption Using Pixel Manipulation")
st.markdown("Upload an image, choose a key, and encrypt/decrypt it using XOR-based pixel manipulation.")

# Sidebar for key input
st.sidebar.header("Encryption Settings")
key = st.sidebar.number_input("Enter Encryption Key (0–255):", min_value=0, max_value=255, value=123)

# File uploader
uploaded_file = st.file_uploader("📁 Upload an image file", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Convert uploaded file to image array
    image = Image.open(uploaded_file)
    image = np.array(image)
    
    st.subheader("🖼️ Original Image")
    st.image(image, channels="RGB", use_container_width=True)

    # Encrypt Button
    if st.button("🔐 Encrypt Image"):
        encrypted_img = encrypt_image(image, key)
        st.subheader("🔒 Encrypted Image")
        st.image(encrypted_img, channels="RGB", use_container_width=True)

        # Download option
        encrypted_bytes = convert_to_bytes(encrypted_img)
        st.download_button(
            label="⬇️ Download Encrypted Image",
            data=encrypted_bytes,
            file_name="encrypted_image.png",
            mime="image/png"
        )

        # Save to session for decryption
        st.session_state["encrypted_img"] = encrypted_img

    # Decrypt Button
    if st.button("🔓 Decrypt Image"):
        if "encrypted_img" in st.session_state:
            decrypted_img = decrypt_image(st.session_state["encrypted_img"], key)
            st.subheader("✅ Decrypted Image")
            st.image(decrypted_img, channels="RGB", use_container_width=True)

            decrypted_bytes = convert_to_bytes(decrypted_img)
            st.download_button(
                label="⬇️ Download Decrypted Image",
                data=decrypted_bytes,
                file_name="decrypted_image.png",
                mime="image/png"
            )
        else:
            st.warning("Please encrypt an image first before decrypting.")
else:
    st.info("Please upload an image file to start encryption/decryption.")