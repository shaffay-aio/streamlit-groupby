#### main.py
import os
import zipfile
import shutil
from PIL import Image
import streamlit as st
from utils.helper import generate_16x9_images, generate_1x1_images

# Streamlit UI
st.title("AIO Image's Copies Generator")

# Image uploaders
st.subheader("Upload 1x1 Image:")
image_1x1 = st.file_uploader("Choose an image for 1x1", type=["jpg", "jpeg", "png"])

st.subheader("Upload 16x9 Image:")
image_16x9 = st.file_uploader("Choose an image for 16x9", type=["jpg", "jpeg", "png"])

# User input for number of copies and output folder name
num_copies = st.number_input("Enter number of copies to generate:", min_value=1, max_value=10000, step=1)
output_folder_name = st.text_input("Enter name of the output folder (without extension):", "generated_images")

# Process button
if st.button('Process'):
    # Create a local folder to store the images
    output_folder = f"./{output_folder_name}"  # Store in the current directory

    if image_1x1 is not None:
        image_1x1_path = f"./{output_folder_name}_1x1.jpg"
        with open(image_1x1_path, "wb") as f:
            f.write(image_1x1.getbuffer())
        generate_1x1_images(image_1x1_path, num_copies, output_folder)

    if image_16x9 is not None:
        image_16x9_path = f"./{output_folder_name}_16x9.jpg"
        with open(image_16x9_path, "wb") as f:
            f.write(image_16x9.getbuffer())
        generate_16x9_images(image_16x9_path, num_copies, output_folder)

    # Zip the images
    zip_filename = f'./{output_folder_name}.zip'
    with zipfile.ZipFile(zip_filename, 'w') as zipf:
        for root, dirs, files in os.walk(output_folder):
            for file in files:
                zipf.write(os.path.join(root, file), arcname=file)

    # Provide the zip file for download
    with open(zip_filename, 'rb') as f:
        st.download_button(label="Download ZIP File", data=f.read(), 
                           file_name=f"{output_folder_name}.zip", mime="application/zip")

    # Cleanup: delete the created folder & input images
    if os.path.exists(output_folder):
        shutil.rmtree(output_folder)   # delete folder with contents

    if os.path.exists(image_1x1_path):
        os.remove(image_1x1_path)

    if os.path.exists(image_16x9_path):
        os.remove(image_16x9_path)

    if os.path.exists(zip_filename):
        os.remove(zip_filename)  # ✅ delete the zip as well

    st.success("Images processed, zipped, and temporary files deleted successfully!")
