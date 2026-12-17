<<<<<<< HEAD

import os
import streamlit as st
import torch
import torch.nn.functional as F

import numpy as np

from PIL import Image, ImageOps
from model import DigitCNN


# 1. Streamlit configuration
st.set_page_config(
    page_title="Handwritten Digit Recognition",
    page_icon="✍️"
)

st.title("Handwritten Digit Recognition")

st.write("Upload an image containing one handwritten digit (0-9).")


# 2. Device
DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

MODEL_PATH = "artifacts/digit_cnn.pth"


# 3. Load trained model
@st.cache_resource
def load_model():

    if not os.path.exists(MODEL_PATH):
        return None

    model = DigitCNN().to(DEVICE)

    state = torch.load(
        MODEL_PATH,
        map_location=DEVICE
    )

    model.load_state_dict(state)

    model.eval()

    return model


model = load_model()


# 4. Preprocess uploaded image
def preprocess_image(image):

    image = ImageOps.exif_transpose(image).convert("L")

    image = ImageOps.autocontrast(image)

    arr = np.array(image)

    # Invert if background is predominantly white
    if arr.mean() > 127:
        image = ImageOps.invert(image)

    # Thresholding
    image = image.point(
        lambda p: 255 if p > 50 else 0
    )

    bbox = image.getbbox()

    if bbox is None:
        raise ValueError("No digit detected")

    digit = image.crop(bbox)

    # Resize while maintaining aspect ratio
    digit.thumbnail(
        (20, 20),
        Image.Resampling.LANCZOS
    )

    # Create 28x28 black canvas
    canvas = Image.new("L", (28, 28), 0)

    x = (28 - digit.width) // 2
    y = (28 - digit.height) // 2

    canvas.paste(digit, (x, y))

    # Convert image into tensor
    tensor = torch.tensor(
        np.array(canvas),
        dtype=torch.float32
    )

    tensor = tensor.unsqueeze(0).unsqueeze(0)

    tensor = tensor / 255.0

    # Normalize using MNIST statistics
    tensor = (
        tensor - 0.1307
    ) / 0.3081

    return tensor.to(DEVICE), canvas


# 5. Check model
if model is None:

    st.warning("Model not found. Train your model first.")

    st.code("python train.py")

else:

    # 6. Upload image
    uploaded_file = st.file_uploader(
        "Upload handwritten digit",
        type=["png", "jpg", "jpeg", "bmp"]
    )

    if uploaded_file is not None:

        try:

            original = Image.open(uploaded_file)

            input_tensor, processed = preprocess_image(
                original
            )

            # Display images
            col1, col2 = st.columns(2)

            with col1:

                st.subheader("Original Image")

                st.image(
                    original,
                    use_container_width=True
                )

            with col2:

                st.subheader("Processed Image")

                st.image(
                    processed.resize((280, 280)),
                    use_container_width=True
                )


            # 7. Prediction
            with torch.no_grad():

                outputs = model(input_tensor)

                probabilities = F.softmax(
                    outputs,
                    dim=1
                )[0]

                prediction = torch.argmax(
                    probabilities
                ).item()

                confidence = probabilities[
                    prediction
                ].item()


            # 8. Display result
            st.success(
                f"Predicted Digit: {prediction}"
            )

            st.metric(
                "Confidence",
                f"{confidence * 100:.2f}%"
            )


            # 9. Display all class probabilities
            st.subheader("Prediction Probabilities")

            chart_data = {
                "Digit": [str(i) for i in range(10)],
                "Probability": [
                    p.item() for p in probabilities
                ]
            }

            st.bar_chart(
                chart_data,
                x="Digit",
                y="Probability"
            )

        except Exception as e:

            st.error(f"Error: {e}")


st.caption("Built using PyTorch CNN and MNIST")
=======

import os
import streamlit as st
import torch
import torch.nn.functional as F

import numpy as np

from PIL import Image, ImageOps
from model import DigitCNN


# 1. Streamlit configuration
st.set_page_config(
    page_title="Handwritten Digit Recognition",
    page_icon="✍️"
)

st.title("Handwritten Digit Recognition")

st.write("Upload an image containing one handwritten digit (0-9).")


# 2. Device
DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

MODEL_PATH = "artifacts/digit_cnn.pth"


# 3. Load trained model
@st.cache_resource
def load_model():

    if not os.path.exists(MODEL_PATH):
        return None

    model = DigitCNN().to(DEVICE)

    state = torch.load(
        MODEL_PATH,
        map_location=DEVICE
    )

    model.load_state_dict(state)

    model.eval()

    return model


model = load_model()


# 4. Preprocess uploaded image
def preprocess_image(image):

    image = ImageOps.exif_transpose(image).convert("L")

    image = ImageOps.autocontrast(image)

    arr = np.array(image)

    # Invert if background is predominantly white
    if arr.mean() > 127:
        image = ImageOps.invert(image)

    # Thresholding
    image = image.point(
        lambda p: 255 if p > 50 else 0
    )

    bbox = image.getbbox()

    if bbox is None:
        raise ValueError("No digit detected")

    digit = image.crop(bbox)

    # Resize while maintaining aspect ratio
    digit.thumbnail(
        (20, 20),
        Image.Resampling.LANCZOS
    )

    # Create 28x28 black canvas
    canvas = Image.new("L", (28, 28), 0)

    x = (28 - digit.width) // 2
    y = (28 - digit.height) // 2

    canvas.paste(digit, (x, y))

    # Convert image into tensor
    tensor = torch.tensor(
        np.array(canvas),
        dtype=torch.float32
    )

    tensor = tensor.unsqueeze(0).unsqueeze(0)

    tensor = tensor / 255.0

    # Normalize using MNIST statistics
    tensor = (
        tensor - 0.1307
    ) / 0.3081

    return tensor.to(DEVICE), canvas


# 5. Check model
if model is None:

    st.warning("Model not found. Train your model first.")

    st.code("python train.py")

else:

    # 6. Upload image
    uploaded_file = st.file_uploader(
        "Upload handwritten digit",
        type=["png", "jpg", "jpeg", "bmp"]
    )

    if uploaded_file is not None:

        try:

            original = Image.open(uploaded_file)

            input_tensor, processed = preprocess_image(
                original
            )

            # Display images
            col1, col2 = st.columns(2)

            with col1:

                st.subheader("Original Image")

                st.image(
                    original,
                    use_container_width=True
                )

            with col2:

                st.subheader("Processed Image")

                st.image(
                    processed.resize((280, 280)),
                    use_container_width=True
                )


            # 7. Prediction
            with torch.no_grad():

                outputs = model(input_tensor)

                probabilities = F.softmax(
                    outputs,
                    dim=1
                )[0]

                prediction = torch.argmax(
                    probabilities
                ).item()

                confidence = probabilities[
                    prediction
                ].item()


            # 8. Display result
            st.success(
                f"Predicted Digit: {prediction}"
            )

            st.metric(
                "Confidence",
                f"{confidence * 100:.2f}%"
            )


            # 9. Display all class probabilities
            st.subheader("Prediction Probabilities")

            chart_data = {
                "Digit": [str(i) for i in range(10)],
                "Probability": [
                    p.item() for p in probabilities
                ]
            }

            st.bar_chart(
                chart_data,
                x="Digit",
                y="Probability"
            )

        except Exception as e:

            st.error(f"Error: {e}")


st.caption("Built using PyTorch CNN and MNIST")
>>>>>>> ea4a908561890aaa7e754a68f5bdf7a3b23462f2
