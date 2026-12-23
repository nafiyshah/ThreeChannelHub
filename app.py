
import streamlit as st

st.set_page_config(
    page_title="ThreeChannelHub",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 ThreeChannelHub")
st.caption("One dashboard. Three brands. Six destinations.")

brands = {
    "Curious Realm": [
        "Everyday Facts",
        "How Things Work",
        "How To",
        "What, Where, Why & How",
        "Science Around Us",
        "History & Discoveries"
    ],
    "Bloxville": [
        "Funny Stories",
        "School Comedy",
        "Friendship Stories",
        "Unexpected Twists"
    ],
    "Daily Hidayah": [
        "Quranic Reminders",
        "Authentic Hadith",
        "Islamic History",
        "Duas",
        "Daily Deen Lessons"
    ]
}

brand = st.selectbox("Choose your brand", list(brands))

st.subheader(brand)
category = st.selectbox("Content category", brands[brand])

topic = st.text_input("Enter a video topic")

if st.button("Create content plan"):
    if topic.strip():
        st.success("Your content brief is ready!")
        st.write("Brand:", brand)
        st.write("Category:", category)
        st.write("Topic:", topic)
        st.info("Next: connect the AI script generator.")
    else:
        st.warning("Please enter a topic.")

st.divider()
st.subheader("Publishing destinations")

col1, col2 = st.columns(2)

with col1:
    st.write("📸 Instagram")
    st.write("3 brand accounts")

with col2:
    st.write("▶️ YouTube")
    st.write("3 brand channels")

st.caption("ThreeChannelHub • Development version 1.0")
