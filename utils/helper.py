import os
from PIL import Image

# Function to generate 1:1 dimension images
def generate_1x1_images(input_image, num_copies, output_folder):

    # Create the output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)
    for i in range(1, num_copies + 1):
        img = Image.open(input_image)
        img.save(f"./{output_folder}/{i}-1x1.jpg")

# Function to generate 16:9 dimension images
def generate_16x9_images(input_image, num_copies, output_folder):
    
    # Create the output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)
    for i in range(1, num_copies + 1):
        img = Image.open(input_image)
        img.save(f"./{output_folder}/{i}-16x9.jpg")