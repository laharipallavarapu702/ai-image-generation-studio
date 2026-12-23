import streamlit as st
import io
from huggingface_hub import InferenceClient

st.set_page_config(
    page_title="AI Image Generation Studio",
    page_icon="🎨",
    layout="wide"
)

st.title("🎨 AI Image Generation Studio")
st.write("Transform your imagination into beautiful images!")

st.subheader("✨ Create Your Image")

prompt = st.text_area(
    "Enter Your Image Description",
    placeholder="Describe your dream image..."
)

extra_prompt = st.text_input(
    "Extra Prompt Details",
    "high quality, beautiful details"
)

st.subheader("⚙️ Image Settings")

image_size = st.selectbox(
    "Select Image Size",
    ["256x256", "512x512"]
)

if st.button("✨ Generate Image"):

    if not prompt.strip():
        st.warning("Please enter an image description.")

    else:
        try:
            token = st.secrets["HF_TOKEN"]

            client = InferenceClient(
                model="stabilityai/stable-diffusion-xl-base-1.0",
                token=token
            )

            with st.spinner("Generating your image..."):

                image = client.text_to_image(
                    prompt=prompt + ", " + extra_prompt,
                    width=int(image_size.split("x")[0]),
                    height=int(image_size.split("x")[1])
                )

            st.success("Image Generated Successfully!")

            st.image(
                image,
                caption="AI Generated Image",
                use_container_width=True
            )

            buffer = io.BytesIO()
            image.save(buffer, format="PNG")

            st.download_button(
                "⬇️ Download Image",
                buffer.getvalue(),
                "AI_Generated_Image.png",
                "image/png"
            )

        except Exception as e:
            st.error(f"Generation Error: {e}")
