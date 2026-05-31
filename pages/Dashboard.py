import streamlit as st
from database import (
    get_history,
    get_emotion_counts,
    get_total_conversations
)

st.set_page_config(
    page_title="Q-MIND Dashboard",
    page_icon="📊"
)

st.title("📊 Q-MIND Dashboard")

# Total Conversations
total = get_total_conversations()

st.metric(
    "Total Conversations",
    total
)

st.divider()

# Emotion Statistics
st.subheader("Emotion Distribution")

emotion_data = get_emotion_counts()

if len(emotion_data) == 0:

    st.info("No emotion data available.")

else:

    for emotion, count in emotion_data:

        st.write(
            f"**{emotion}** : {count}"
        )

st.divider()

# Recent History
st.subheader("Recent Conversations")

history = get_history()

if len(history) == 0:

    st.info("No history found.")

else:

    for message, emotion, risk in history:

        st.write(f"**Message:** {message}")
        st.write(f"**Emotion:** {emotion}")
        st.write(f"**Risk:** {risk}")

        st.divider()