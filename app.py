
import streamlit as st
import cv2
import numpy as np
from urllib.parse import urlparse, parse_qs
import re

st.title("UPI QR Code Extractor")

st.write("Upload a QR code image to extract the UPI ID.")

uploaded_file = st.file_uploader(
    "Upload QR Code Image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    st.image(uploaded_file, caption="Uploaded QR Code")

    if st.button("Extract UPI ID"):

        # Convert uploaded file into image data
        file_bytes = np.frombuffer(
            uploaded_file.getvalue(),
            dtype=np.uint8
        )

        image = cv2.imdecode(
            file_bytes, cv2.IMREAD_COLOR
        )

        if image is None:
            st.error("Invalid image file.")

        else:
            # Detect and decode QR code
            detector = cv2.QRCodeDetector()

            qr_data, points, _ = detector.detectAndDecode(image)

            if qr_data:

                # Extract UPI payment information
                parsed_data = urlparse(qr_data)
                parameters = parse_qs(parsed_data.query)

                upi_id = parameters.get("pa", [""])[0]

                if (
                    parsed_data.scheme.lower() == "upi"
                    and parsed_data.netloc.lower() == "pay"
                    and re.fullmatch(
                        r"[A-Za-z0-9._-]+@[A-Za-z0-9.-]+",
                        upi_id
                    )
                ):
                    st.success("UPI ID extracted successfully!")
                    st.code(upi_id, language=None)

                else:
                    st.warning("No valid UPI ID found.")

            else:
                st.error("Unable to read the QR code.")
