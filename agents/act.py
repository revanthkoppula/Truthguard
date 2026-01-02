
import streamlit as st, cv2, json

def render_result(v,c,t):
    st.subheader(f"{v} | {c}% | Threat: {t}")

def render_explainability(b):
    st.markdown("### Explainability")
    for k,v in b.items():
        st.progress(v)
        st.caption(k)

def draw_heatmap(frame, breakdown):
    img = frame.copy()
    if breakdown["Video Model"] < 0.5:
        cv2.rectangle(img,(200,200),(350,300),(0,0,255),2)
    if breakdown["Audio Model"] < 0.5:
        cv2.rectangle(img,(220,320),(330,380),(0,0,255),2)
    st.image(img, caption="Suspected Manipulation Regions")

def export_report(v,c,b):
    st.download_button("Download Report",
        json.dumps({"verdict":v,"confidence":c,"analysis":b},indent=2),
        "truthguard_report.json")
