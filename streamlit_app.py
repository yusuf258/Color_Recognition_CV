import streamlit as st
import numpy as np
from PIL import Image
import os
from utils import load_color_lookup_table, recognize_color

# Page Configuration
st.set_page_config(page_title="Color Recognition", layout="wide", page_icon="🎨")
st.title("🎨 Color Recognition from Image")

# Load color data
colors_df = load_color_lookup_table()

# Sidebar instructions
st.sidebar.header("Instructions")
st.sidebar.info(
    "1. Upload an image.\n"
    "2. Use the sliders to select a pixel coordinate.\n"
    "3. The system will identify the color at that point."
)

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    # Open and convert image
    image = Image.open(uploaded_file).convert("RGB")
    img_np = np.array(image)
    h, w, _ = img_np.shape

    st.success(f"Image loaded: {w}x{h} pixels")

    # Layout with columns
    col1, col2 = st.columns([2, 1])

    with col2:
        st.subheader("📍 Select Point")
        # Sliders for coordinate selection
        x = st.slider("X Coordinate", 0, w - 1, w // 2)
        y = st.slider("Y Coordinate", 0, h - 1, h // 2)

        # Get color at selected point
        rgb = img_np[y, x]
        color_name, distance = recognize_color(rgb, colors_df)

        # Display result
        st.markdown("---")
        st.metric("Detected Color", color_name)
        st.markdown(f"**RGB Values:** ({rgb[0]}, {rgb[1]}, {rgb[2]})")
        
        # Show a small box with the selected color
        color_patch = np.zeros((100, 100, 3), dtype=np.uint8)
        color_patch[:, :] = rgb
        st.image(color_patch, caption="Selected Color Patch")

    with col1:
        st.subheader("🖼️ Preview")
        # Draw a small marker on the preview image (optional but helpful)
        # Using a copy to avoid modifying original array
        preview_img = img_np.copy()
        # Draw a crosshair or simple dot
        cv2_available = False
        try:
            import cv2
            cv2_available = True
        except ImportError:
            pass

        if cv2_available:
            # Draw crosshair
            length = 20
            color = (255, 255, 255) if np.mean(rgb) < 128 else (0, 0, 0)
            cv2.line(preview_img, (x - length, y), (x + length, y), color, 2)
            cv2.line(preview_img, (x, y - length), (x, y + length), color, 2)
        
        st.image(preview_img, caption="Image Preview (Crosshair marks selection)", use_container_width=True)

    st.markdown("---")
    with st.expander("📊 Color Lookup Table"):
        st.dataframe(colors_df)

else:
    st.info("Please upload an image to continue.")
