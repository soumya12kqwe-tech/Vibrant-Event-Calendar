import streamlit as st
from streamlit_calendar import calendar

# 1. Page Config
st.set_page_config(page_title="Vibrant Event Tracker", layout="wide")

# 2. Vibrant Red & Yellow Styling
st.markdown("""
    <style>
    .stApp { background-color: #121212; color: #FFFFFF; }
    h1 { color: #FFD700 !important; text-shadow: 2px 2px #FF0000; } /* Yellow text, Red shadow */
    .stButton>button { 
        background-color: #FF0000; color: #FFD700; 
        border: 2px solid #FFD700; border-radius: 10px; font-weight: bold;
    }
    .stButton>button:hover { background-color: #FFD700; color: #FF0000; }
    </style>
    """, unsafe_allow_html=True)

st.title("🗓️ My Vibrant Life Calendar")
st.write("Mark birthdays in **Yellow** and Holidays/Important dates in **Red**!")

# 3. Calendar Data (Holidays & Birthdays)
if 'events' not in st.session_state:
    st.session_state.events = [
        {"title": "Mom's Birthday 🎂", "start": "2026-05-15", "end": "2026-05-15", "color": "#FFD700"},
        {"title": "Public Holiday 🏖️", "start": "2026-05-01", "end": "2026-05-01", "color": "#FF0000"},
        {"title": "Bestie's Bday 🥳", "start": "2026-06-10", "end": "2026-06-10", "color": "#FFD700"},
    ]

# 4. Add New Event Form
with st.sidebar:
    st.header("➕ Add New Event")
    new_title = st.text_input("Event Name")
    new_date = st.date_input("Select Date")
    event_type = st.selectbox("Type", ["Birthday (Yellow)", "Holiday/Special (Red)"])
    
    if st.button("Add to Calendar"):
        color = "#FFD700" if "Birthday" in event_type else "#FF0000"
        st.session_state.events.append({
            "title": new_title,
            "start": str(new_date),
            "end": str(new_date),
            "color": color
        })
        st.success("Event Added!")

# 5. Display Calendar
calendar_options = {
    "editable": "true",
    "headerToolbar": {
        "left": "prev,next today",
        "center": "title",
        "right": "dayGridMonth,timeGridWeek",
    },
}

state = calendar(events=st.session_state.events, options=calendar_options)

# 6. Reminder Section
st.divider()
st.subheader("🔔 Upcoming Reminders")
for e in st.session_state.events:
    if "#FFD700" in e['color']:
        st.warning(f"Don't forget: **{e['title']}** is on {e['start']}!")
    else:
        st.error(f"Important: **{e['title']}** is coming up on {e['start']}!")
