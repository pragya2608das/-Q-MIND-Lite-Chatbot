import streamlit as st
from chatbot import get_response
from database import save_mood, get_history
from emotion_detector import detect_emotion
from risk_detector import detect_risk

st.set_page_config(
    page_title="Q-MIND 2.0",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 Q-MIND 2.0")
st.subheader("AI Mental Health Assistant")

user_text = st.text_area("How are you feeling today?")

if st.button("Analyze"):

    if user_text.strip() == "":
        st.warning("Please enter some text.")

    else:
        emotion = detect_emotion(user_text)
        risk = detect_risk(user_text)

        save_mood(user_text,emotion,risk)

        response = get_response(
            emotion,
            user_text
        )

        st.success(f"Detected Emotion: {emotion}")

        if risk == "HIGH":
            st.error(
                "⚠ High Risk Detected. Please consider seeking support from a trusted person or professional."
            )
        else:
            st.info(f"Risk Level: {risk}")

        st.markdown("### AI Response")
        st.write(response)

st.divider()

if st.button("Mood History"):

    history = get_history()

    st.markdown("### Mood History")

    if len(history) == 0:
        st.info("No history found.")
    else:
        for message, emotion, risk in history:
            st.write(f"Message: {message}")
            st.write(f"Emotion: {emotion}")
            st.write(f"Risk: {risk}")

            st.divider()
    
    

    