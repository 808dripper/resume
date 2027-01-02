import streamlit as st
import cv2
import numpy as np
import pandas as pd
import tempfile
import zipfile
import io

st.title("Stitch Deviation Analyzer")

uploaded_file = st.file_uploader("Upload Video", type=["mp4", "avi", "mov"])

if uploaded_file is not None:

    threshold = st.slider("Threshold", 0, 255, 30)
    min_area = st.slider("Min Area", 0, 500, 50)
    tolerance = st.slider("Tolerance", 0, 200, 20)
    roi_half_width = st.slider("ROI Half Width", 10, 400, 100)
    capture_height = st.slider("Capture Height (dy threshold)", 50, 1000, 200)

    process_button = st.button("Start Processing")

    if process_button:

        frame_placeholder = st.empty()
        progress_bar = st.progress(0)

        # Save uploaded video temporarily
        tfile = tempfile.NamedTemporaryFile(delete=False)
        tfile.write(uploaded_file.read())

        cap = cv2.VideoCapture(tfile.name)

        if not cap.isOpened():
            st.error("Cannot open video")
            st.stop()

        ret, first_frame = cap.read()
        if not ret:
            st.error("Cannot read video")
            st.stop()

        frame_height, frame_width = first_frame.shape[:2]

        prev_gray = cv2.cvtColor(first_frame, cv2.COLOR_BGR2GRAY)
        prev_gray = cv2.GaussianBlur(prev_gray, (5,5), 0)
        prev_gray = np.float32(prev_gray)

        accumulated_dy = 0.0
        deviation_history = []
        results = []
        frame_capture_count = 0
        captured_images = []

        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        current_frame_no = 0

        while True:

            ret, frame = cap.read()
            if not ret:
                break

            current_frame_no += 1
            progress_bar.progress(min(current_frame_no / total_frames, 1.0))

            result = frame.copy()

            # -------- PHASE CORRELATION --------
            ref_x = frame_width // 2
            x1 = max(ref_x - roi_half_width, 0)
            x2 = min(ref_x + roi_half_width, frame_width)

            gray_motion = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray_motion = cv2.GaussianBlur(gray_motion, (5,5), 0)
            gray_motion = np.float32(gray_motion)

            curr_roi = gray_motion[:, x1:x2]
            prev_roi = prev_gray[:, x1:x2]

            shift, response = cv2.phaseCorrelate(prev_roi, curr_roi)
            dy = shift[1]

            if abs(dy) > 100:
                dy = 0

            accumulated_dy += abs(dy)
            prev_gray = gray_motion.copy()

            # -------- STITCH DETECTION --------
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (5,5), 0)

            _, binary = cv2.threshold(gray, threshold, 255, cv2.THRESH_BINARY_INV)

            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3,3))
            binary = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)

            num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(binary, 8)

            clean = np.zeros(binary.shape, dtype="uint8")
            for i in range(1, num_labels):
                if stats[i, cv2.CC_STAT_AREA] >= min_area:
                    clean[labels == i] = 255

            binary = clean
            ys, xs = np.where(binary > 0)

# ==============================
# VISUAL STACK (ORDERED)
# ==============================

# 1️⃣ GREEN STITCH OVERLAY
            mask_colored = np.zeros_like(result)
            mask_colored[binary > 0] = [0, 255, 0]
            result = cv2.addWeighted(result, 1.0, mask_colored, 0.7, 0)

# 2️⃣ RED REFERENCE LINE
            cv2.line(result, (ref_x, 0), (ref_x, frame_height), (0, 0, 255), 2)

# 3️⃣ ROI RECTANGLE (MAGENTA)
            cv2.rectangle(result, (x1, 0), (x2, frame_height), (255, 0, 255), 2)

# 4️⃣ TOLERANCE BAND (YELLOW LINES)
            cv2.line(result, (ref_x - tolerance, 0),
                     (ref_x - tolerance, frame_height), (0, 255, 255), 2)

            cv2.line(result, (ref_x + tolerance, 0),
                     (ref_x + tolerance, frame_height), (0, 255, 255), 2)

            # -------- CAPTURE LOGIC --------
            if accumulated_dy >= capture_height:

                frame_capture_count += 1
                timestamp = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000.0

                if len(xs) > 0:
                    deviation = np.abs(xs - ref_x)
                    mean_dev = np.mean(deviation)
                else:
                    mean_dev = 0

                    

                deviation_history.append(mean_dev)
                results.append([frame_capture_count, timestamp, mean_dev])

                # Save image in memory
                captured_images.append(result.copy())

                accumulated_dy = 0.0

            rgb_frame = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)
            frame_placeholder.image(rgb_frame)

        cap.release()

        # ---------------- RESULTS ----------------
        if len(results) > 0:

            df = pd.DataFrame(results, columns=["Frame", "Timestamp (sec)", "Deviation"])
            st.subheader("Results Table")
            st.dataframe(df)

            final_mean = np.mean(deviation_history)
            st.success(f"Final Mean Deviation: {final_mean:.2f}")

            # ---------- CSV DOWNLOAD ----------
            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download CSV",
                data=csv,
                file_name="stitch_results.csv",
                mime="text/csv"
            )

            # ---------- ZIP IMAGE DOWNLOAD ----------
            zip_buffer = io.BytesIO()

            with zipfile.ZipFile(zip_buffer, "w") as zf:
                for i, img in enumerate(captured_images):
                    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                    _, img_encoded = cv2.imencode(".jpg", img_rgb)
                    zf.writestr(f"frame_{i+1}.jpg", img_encoded.tobytes())

            st.download_button(
                label="Download Captured Frames (ZIP)",
                data=zip_buffer.getvalue(),
                file_name="captured_frames.zip",
                mime="application/zip"
            )

            # ---------- IMAGE GALLERY ----------
            st.subheader("Captured Frame Gallery")

            cols = st.columns(3)

            for i, img in enumerate(captured_images):
                img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                cols[i % 3].image(img_rgb, caption=f"Frame {i+1}")

        else:
            st.warning("No frames captured.")