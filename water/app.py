import streamlit as st
from PIL import Image
import numpy as np
import io
# Assuming you have a custom enhancement function in 'enhancement.py'
from enhancement import enhance_image

def main():
    st.title("Underwater Image Enhancement")
    st.markdown("Upload your underwater image for enhancement.")

    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        # Open and display the uploaded image
        original_image = Image.open(uploaded_file)
        st.image(original_image, caption='Original Image', use_container_width=True)

        # Enhance the image
        enhanced_image = enhance_image(np.array(original_image))

        # Display enhanced image
        st.image(enhanced_image, caption='Enhanced Image', use_container_width=True)

        # Create a BytesIO stream to hold the enhanced image
        buffered = io.BytesIO()
        enhanced_pil_image = Image.fromarray(enhanced_image)  # Convert back to PIL Image
        enhanced_pil_image.save(buffered, format="PNG")  # Save the image to the buffer
        buffered.seek(0)  # Seek to the beginning of the stream 

        # Create a download button
        st.download_button(
            label="Download Enhanced Image",
            data=buffered,
            file_name="enhanced_image.png",
            mime="image/png"
        )

# Corrected _name_ and _main_ with double underscores
if __name__ == "__main__":

    main()