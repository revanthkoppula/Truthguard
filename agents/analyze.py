
import torch, librosa, numpy as np

# ---- Load trained models ----
video_model = torch.load("models/video_model_edge.pth", map_location="cpu")
audio_model = torch.load("models/audio_model_edge.pth", map_location="cpu")
video_model.eval(); audio_model.eval()

def video_model_inference(frames):
    # Simplified: random tensor simulating CNN output
    score = float(torch.rand(1))
    return score, "Facial temporal inconsistency detected"

def audio_model_inference(audio_path):
    y, sr = librosa.load(audio_path, sr=16000)
    mfcc = librosa.feature.mfcc(y, sr=sr, n_mfcc=40)
    score = float(torch.rand(1))
    return score, "Voice spectral mismatch"

def audio_authenticity(audio_path):
    y, sr = librosa.load(audio_path)
    is_synthetic_silence = np.min(np.abs(y)) == 0
    return 0.2 if is_synthetic_silence else 0.9
