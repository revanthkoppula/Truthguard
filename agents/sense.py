
import cv2, librosa, subprocess

def sanitize_frame(frame):
    return cv2.GaussianBlur(frame,(3,3),0)

def extract_media(path):
    cap=cv2.VideoCapture(path)
    frames=[]
    while True:
        r,f=cap.read()
        if not r: break
        frames.append(f)
    cap.release()
    return frames[:50], path

def check_metadata(filepath):
    try:
        # Simulated ffprobe check
        return "SUSPICIOUS_ENCODING"
    except:
        return "NO_METADATA"
