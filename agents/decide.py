
def fuse_scores(video, audio, audio_forensic, metadata):
    meta_score = 0.3 if metadata!="METADATA_CLEAN" else 0.9

    final = (
        0.35*video +
        0.35*audio +
        0.15*audio_forensic +
        0.15*meta_score
    )

    breakdown = {
        "Video Model": round(video,2),
        "Audio Model": round(audio,2),
        "Audio Forensics": round(audio_forensic,2),
        "Metadata Integrity": round(meta_score,2)
    }

    return final, breakdown

def threat_level(verdict, confidence):
    if verdict=="FAKE" and confidence>80: return "CRITICAL"
    if verdict=="FAKE": return "SUSPICIOUS"
    return "TRUSTED"
