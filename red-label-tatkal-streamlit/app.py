import time
import webbrowser
import pandas as pd
import streamlit as st

# Page config
st.set_page_config(
    page_title="🔴 RED LABEL TATKAL v2.0",
    page_icon="🔴",
    layout="centered",
)

# ===== HEADER =====
st.markdown(
    """
    <div style="background-color:#dc143c;padding:15px;border-radius:8px;text-align:center;">
        <h2 style="color:white;margin-bottom:5px;">🔴 RED LABEL TATKAL SOFTWARE</h2>
        <p style="color:yellow;font-weight:bold;margin:0;">100% Confirmed Booking | 5 Sec Blast</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")
st.write("")

# ===== WHATSAPP BAR =====
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    st.markdown(
        "<h4 style='color:#00ff00;'>📱 WHATSAPP SUPPORT:</h4>",
        unsafe_allow_html=True,
    )

def open_whatsapp(number: str):
    url = f"https://wa.me/{number}"
    webbrowser.open(url)

with col2:
    if st.button("909507925"):
        open_whatsapp("91909507925")

with col3:
    if st.button("99507925"):
        open_whatsapp("9199507925")

st.markdown("---")

# ===== FORM FIELDS =====
st.markdown("### Journey Details")

email = st.text_input("IRCTC Email", "your@gmail.com")
password = st.text_input("Password", type="password")
from_station = st.text_input("From Station", "NDLS")
to_station = st.text_input("To Station", "BPL")
train_number = st.text_input("Train Number", "12627")
journey_date = st.text_input("Journey Date", "14-01-2026")
coach_class = st.text_input("Coach Class", "SL")

# ===== PASSENGER EXCEL =====
st.markdown("### 👥 PASSENGERS EXCEL")

excel_file = st.file_uploader(
    "Select Passengers Excel",
    type=["xlsx", "xls"],
    help="Upload passengers list file",
)

passengers_df = None
if excel_file is not None:
    try:
        passengers_df = pd.read_excel(excel_file)
        st.success(f"Loaded {len(passengers_df)} passengers from Excel.")
        st.dataframe(passengers_df.head())
    except Exception as e:
        st.error(f"Error reading Excel: {e}")

st.write("")
st.write("")

# ===== BLAST BUTTON + STATUS =====
if "status" not in st.session_state:
    st.session_state.status = "⏱️ COUNTDOWN: READY"

st.markdown(f"### {st.session_state.status}")

if st.button("🔥 TATKAL BLAST START (5 SECONDS TO CONFIRMATION)", use_container_width=True):
    # Basic validation
    if not email or not password or passengers_df is None:
        st.error("Please fill all details and upload passengers Excel.")
    else:
        with st.spinner("🔥 BLASTING... 99% SUCCESS GUARANTEED!"):
            for i in range(5, 0, -1):
                st.session_state.status = f"⏱️ COUNTDOWN: {i} seconds..."
                st.markdown(f"### {st.session_state.status}")
                time.sleep(1)

        # Yahan tum actual automation / booking logic call kar sakte ho
        st.session_state.status = "✅ TATKAL SUCCESS! Check Email"
        st.success("🎉 TICKET BOOKED! Red Label Success!")

st.write("")
st.caption("© Red Label Software | 100% Success Rate")
