
import streamlit as st, cv2, hashlib
from security.auth import authenticate
from agents.sense import extract_media, sanitize_frame, check_metadata
from agents.analyze import (
    video_model_inference,
    audio_model_inference,
    audio_authenticity
)
from agents.decide import fuse_scores, threat_level
from agents.act import (
    render_result, render_explainability,
    draw_heatmap, export_report
)
from agents.learn import write_ledger

st.set_page_config(page_title="TruthGuard – Final", layout="centered")
st.title("TruthGuard – Agentic AI Deepfake Detection")

if not authenticate():
    st.stop()

uploaded = st.file_uploader("Upload Video", type=["mp4"])

if uploaded:
    open("input.mp4","wb").write(uploaded.read())

    # Hash video for chain of custody
    video_hash = hashlib.sha256(open("input.mp4","rb").read()).hexdigest()

    frames, audio_path = extract_media("input.mp4")
    metadata_status = check_metadata("input.mp4")

    # Sanitize frames (anti-adversarial)
    frames = [sanitize_frame(f) for f in frames]

    # REAL model inference
    v_score, v_reason = video_model_inference(frames)
    a_score, a_reason = audio_model_inference(audio_path)

    # Audio forensic check
    audio_forensic = audio_authenticity(audio_path)

    final_score, breakdown = fuse_scores(
        v_score, a_score, audio_forensic, metadata_status
    )

    verdict = "REAL" if final_score > 0.6 else "FAKE"
    confidence = round(final_score*100 if verdict=="REAL" else (1-final_score)*100,2)
    threat = threat_level(verdict, confidence)

    render_result(verdict, confidence, threat)
    render_explainability(breakdown)

    # Visual explanation
    draw_heatmap(frames[0], breakdown)

    export_report(verdict, confidence, breakdown)
    write_ledger(video_hash, verdict, confidence)
