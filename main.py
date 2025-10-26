from PIL import Image
import numpy as np

# -----------------------------
# Step 1: Load Image
# -----------------------------
input_path = "input.jpg"        # your input image
output_path = "output_mask.jpg" # output mask

image = Image.open(input_path).convert("RGB")
img_array = np.array(image)

# -----------------------------
# Step 2: Convert to Grayscale
# -----------------------------
# Simple grayscale conversion (average of RGB channels)
gray = np.mean(img_array, axis=2)

# -----------------------------
# Step 3: Create Mask for Dark Lesions
# -----------------------------
# Threshold: pixels darker than this value are considered lesions
threshold = 120  # adjust 100-140 depending on image brightness
mask = gray < threshold

# Convert boolean mask to uint8 image (0 or 255)
mask_img = (mask * 255).astype(np.uint8)
mask_img_pil = Image.fromarray(mask_img)
mask_img_pil.save(output_path)

print(f"Mask saved successfully as {output_path}")
