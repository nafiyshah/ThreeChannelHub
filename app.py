
import streamlit as st

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="ThreeChannelHub",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- DARK THEME ----------------

st.markdown("""
<style>
.stApp {
    background-color: #0b1020;
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #263247;
}

h1, h2, h3 {
    color: #f8fafc;
}

p, li, label {
    color: #cbd5e1;
}

.hero {
    background: linear-gradient(120deg, #172554, #312e81);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 34px;
    margin-bottom: 8px;
}

.card {
    background: #151f33;
    border: 1px solid #29364d;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 15px;
}

.card h3 {
    margin-top: 0;
}

.small {
    color: #94a3b8;
    font-size: 14px;
}

.stButton button {
    background: #4f46e5;
    color: white;
    border: none;
    border-radius: 9px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- CHANNEL DATA ----------------

channels = {
    "Curious Realm": {
        "icon": "🔭",
        "description": "Explore the world, science and unbelievable discoveries.",
        "color": "#38bdf8",
        "topics": [
            "Space and Astronomy",
            "Science and Technology",
            "History and Mysteries",
            "Everyday Facts",
            "Amazing Discoveries",
            "Nature and Wildlife",
            "Human Body and Psychology",
            "Inventions and Innovation"
        ]
    },

    "Bloxville": {
        "icon": "🎮",
        "description": "Funny animated adventures and entertaining Roblox stories.",
        "color": "#a78bfa",
        "topics": [
            "Funny Roblox Stories",
            "Character Adventures",
            "Unexpected Twists",
            "Comedy Episodes",
            "School Adventures",
            "Friendship Stories",
            "Mystery Adventures"
        ]
    },

    "Daily Hidayah": {
        "icon": "🕌",
        "description": "Learn, reflect and grow through Islamic knowledge.",
        "color": "#34d399",
        "topics": [
            "Quran and Learning",
            "Prophetic Stories",
            "Daily Reminders",
            "Islamic History",
            "Good Character",
            "Duas and Reflections",
            "Lessons from Islam"
        ]
    }
}

# ---------------- SIDEBAR ----------------

st.sidebar.markdown("# 🌐 ThreeChannelHub")
st.sidebar.caption("Your three-channel control centre")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Curious Realm",
        "Bloxville",
        "Daily Hidayah",
        "Content Library",
        "About"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Three channels. One hub.")
st.sidebar.caption("Version 2.0")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to ThreeChannelHub 🌐</h1>
        <p>Your central workspace for managing three creative channels.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Channels", "3")

    with col2:
        st.metric(
            "Content Categories",
            str(sum(len(c["topics"]) for c in channels.values()))
        )

    with col3:
        st.metric("Platform", "Online")

    st.markdown("---")
    st.subheader("Your Channels")

    cols = st.columns(3)

    for col, (name, data) in zip(cols, channels.items()):
        with col:
            st.markdown(f"""
            <div class="card">
                <h2>{data['icon']}</h2>
                <h3>{name}</h3>
                <p>{data['description']}</p>
                <p class="small">{len(data['topics'])} categories</p>
            </div>
            """, unsafe_allow_html=True)

    st.info("Select a channel from the sidebar to explore its workspace.")

# ---------------- CHANNEL PAGES ----------------

elif page in channels:

    data = channels[page]

    st.markdown(f"""
    <div class="hero">
        <h1>{data['icon']} {page}</h1>
        <p>{data['description']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Content Categories")

    for topic in data["topics"]:
        st.markdown(f"""
        <div class="card">
            <h3>{topic}</h3>
            <p class="small">Content category</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("Workspace")

    st.info(
        "Your channel workspace is ready. "
        "Content creation and publishing tools can be added next."
    )

# ---------------- CONTENT LIBRARY ----------------

elif page == "Content Library":

    st.markdown("""
    <div class="hero">
        <h1>📚 Content Library</h1>
        <p>Explore categories across all three channels.</p>
    </div>
    """, unsafe_allow_html=True)

    search = st.text_input(
        "Search content categories",
        placeholder="Try science, stories, Quran..."
    )

    found = 0

    for channel_name, data in channels.items():

        matching_topics = [
            topic for topic in data["topics"]
            if search.lower() in topic.lower()
        ]

        if matching_topics:
            st.subheader(f"{data['icon']} {channel_name}")

            for topic in matching_topics:
                st.markdown(f"- {topic}")
                found += 1

    if found == 0:
        st.warning("No matching categories found.")

# ---------------- ABOUT ----------------

elif page == "About":

    st.markdown("""
    <div class="hero">
        <h1>About ThreeChannelHub</h1>
        <p>One platform connecting three different creative worlds.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    ### 🔭 Curious Realm
    Knowledge, science, technology, history and everyday discoveries.

    ### 🎮 Bloxville
    Funny animated stories and Roblox adventures.

    ### 🕌 Daily Hidayah
    Islamic knowledge, learning and daily reminders.

    ---
    **ThreeChannelHub**

    Built with Python and Streamlit.
    """)

