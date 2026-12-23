
import streamlit as st

st.set_page_config(
    page_title="ThreeChannelHub",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 ThreeChannelHub")
st.subheader("Three channels. One destination.")

st.markdown("---")

tab1, tab2, tab3 = st.tabs([
    "🔭 Curious Realm",
    "🎮 Bloxville",
    "🌙 Daily Hidayah"
])

with tab1:
    st.header("🔭 Curious Realm")
    st.write("Discover science, space and everyday facts.")

with tab2:
    st.header("🎮 Bloxville")
    st.write("Funny animated stories and adventures.")

with tab3:
    st.header("🌙 Daily Hidayah")
    st.write("Islamic knowledge, reminders and inspiration.")

st.markdown("---")
st.caption("ThreeChannelHub © 2026")
