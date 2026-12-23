
import streamlit as st
from datetime import date
from openai import OpenAI
from supabase import create_client

st.set_page_config(
    page_title="ThreeChannelHub",
    page_icon="🌐",
    layout="wide"
)
# SUPABASE CONNECTION
supabase = create_client(
    st.secrets["SUPABASE_URL"],
    st.secrets["SUPABASE_KEY"]
)
# ---------------- CHANNELS ----------------

CHANNELS = {
    "Curious Realm": {
        "icon": "🔭",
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

STATUSES = ["Idea", "In Progress", "Ready", "Published"]

# ---------------- STYLE ----------------

st.markdown("""
<style>
.stApp {
    background: #0b1020;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #111827;
}
.card {
    background: #151f33;
    border: 1px solid #29364d;
    padding: 20px;
    border-radius: 14px;
    margin-bottom: 12px;
}
.hero {
    background: linear-gradient(120deg,#172554,#312e81);
    padding: 28px;
    border-radius: 16px;
    margin-bottom: 24px;
}
h1, h2, h3 {
    color: #f8fafc;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TEMPORARY CONTENT STORAGE ----------------

if "content_items" not in st.session_state:
    st.session_state.content_items = []

items = st.session_state.content_items

# ---------------- SIDEBAR ----------------

st.sidebar.title("🌐 ThreeChannelHub")
st.sidebar.caption("Your creative control centre")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Create Content",
        "Content Library",
        "Content Planner",
        "Curious Realm",
        "Bloxville",
        "Daily Hidayah",
        "About"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Version 3.0")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to ThreeChannelHub 🌐</h1>
        <p>Your central workspace for three creative channels.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Channels", 3)

    with col2:
        st.metric("Total Content", len(items))

    with col3:
        published = sum(
            1 for item in items
            if item["status"] == "Published"
        )
        st.metric("Published", published)

    st.subheader("Your Channels")

    for name, data in CHANNELS.items():
        st.markdown(f"""
        <div class="card">
            <h3>{data['icon']} {name}</h3>
            <p>{len(data['topics'])} content categories</p>
        </div>
        """, unsafe_allow_html=True)

    st.info("Use the sidebar to create and manage your content.")

# ---------------- CREATE CONTENT ----------------

elif page == "Create Content":

    st.title("📝 Create New Content")
    st.write("Add a new idea, video or story to your workspace.")

    with st.form("create_content_form"):

        channel = st.selectbox(
            "Choose Channel",
            list(CHANNELS.keys())
        )

        title = st.text_input(
            "Content Title",
            placeholder="Enter your video or story title"
        )

        category = st.selectbox(
            "Category",
            CHANNELS[channel]["topics"]
        )

        description = st.text_area(
            "Description",
            placeholder="Describe your content..."
        )

        script = st.text_area(
            "Script / Notes",
            placeholder="Write your script or important notes..."
        )

        planned_date = st.date_input(
            "Planned Publishing Date",
            value=date.today()
        )

        status = st.selectbox(
            "Content Status",
            STATUSES
        )

        submitted = st.form_submit_button(
            "Save Content",
            use_container_width=True
        )

        if submitted:
            if not title.strip():
                st.error("Please enter a content title.")
            else:
                new_item = {
                    "id": max(
                        [x["id"] for x in items],
                        default=0
                    ) + 1,
                    "channel": channel,
                    "title": title.strip(),
                    "category": category,
                    "description": description,
                    "script": script,
                    "date": planned_date,
                    "status": status
                }

                items.append(new_item)
                st.success("Content added successfully! 🎉")
                st.rerun()

# ---------------- CONTENT LIBRARY ----------------

elif page == "Content Library":

    st.title("📚 Content Library")
    st.write("Manage all your saved content.")

    search = st.text_input("Search by title or description")

    channel_filter = st.selectbox(
        "Filter Channel",
        ["All Channels"] + list(CHANNELS.keys())
    )

    status_filter = st.selectbox(
        "Filter Status",
        ["All Statuses"] + STATUSES
    )

    filtered = items

    if channel_filter != "All Channels":
        filtered = [
            x for x in filtered
            if x["channel"] == channel_filter
        ]

    if status_filter != "All Statuses":
        filtered = [
            x for x in filtered
            if x["status"] == status_filter
        ]

    if search:
        filtered = [
            x for x in filtered
            if search.lower() in (
                x["title"] + " " + x["description"]
            ).lower()
        ]

    if not filtered:
        st.info("No matching content found. Create your first item!")

    for item in filtered:

        with st.expander(
            f"{CHANNELS[item['channel']]['icon']} {item['title']} — {item['status']}"
        ):

            st.write("**Channel:**", item["channel"])
            st.write("**Category:**", item["category"])
            st.write("**Planned Date:**", item["date"])
            st.write("**Description:**", item["description"])
            st.write("**Script / Notes:**", item["script"])

            new_status = st.selectbox(
                "Update Status",
                STATUSES,
                index=STATUSES.index(item["status"]),
                key=f"status_{item['id']}"
            )

            if st.button(
                "Update Status",
                key=f"update_{item['id']}"
            ):
                item["status"] = new_status
                st.rerun()

            if st.button(
                "Delete Content",
                key=f"delete_{item['id']}"
            ):
                st.session_state.content_items.remove(item)
                st.rerun()

# ---------------- CONTENT PLANNER ----------------

elif page == "Content Planner":

    st.title("📅 Content Planner")
    st.write("See your upcoming publishing schedule.")

    upcoming = sorted(
        items,
        key=lambda x: x["date"]
    )

    if not upcoming:
        st.info("Your planner is empty. Create content first.")

    for item in upcoming:

        st.markdown(f"""
        <div class="card">
            <h3>{item['title']}</h3>
            <p>{CHANNELS[item['channel']]['icon']} {item['channel']}</p>
            <p>📅 {item['date']}</p>
            <p>Status: {item['status']}</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------- INDIVIDUAL CHANNELS ----------------

elif page in CHANNELS:

    data = CHANNELS[page]

    st.title(f"{data['icon']} {page}")
    st.write("Your dedicated channel workspace.")

    st.subheader("Content Categories")

    for topic in data["topics"]:
        st.markdown(f"- {topic}")

    channel_items = [
        x for x in items
        if x["channel"] == page
    ]

    st.subheader("Your Saved Content")
    st.metric("Total Items", len(channel_items))

    for item in channel_items:
        st.write(
            f"• {item['title']} — {item['status']}"
        )

    if st.button("Create Content for This Channel"):
        st.session_state.selected_channel = page
        st.rerun()

    if st.session_state.get("selected_channel") == page:
        st.info(
            "Open Create Content from the sidebar "
            "and choose this channel."
        )

# ---------------- ABOUT ----------------

elif page == "About":

    st.title("About ThreeChannelHub")

    st.markdown("""
    ### 🔭 Curious Realm
    Science, space, technology, history and everyday facts.

    ### 🎮 Bloxville
    Funny animated stories and Roblox adventures.

    ### 🕌 Daily Hidayah
    Islamic knowledge, learning and reminders.

    ---

    **ThreeChannelHub v3.0**

    Built with Python and Streamlit.
    """)
