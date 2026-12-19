import html
import hmac
import io
import os
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Admin Dashboard | Dhananjay Kharat",
    page_icon="🔐",
    layout="wide",
)


# =========================================================
# 2. PROJECT PATHS AND ENVIRONMENT
# =========================================================

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
DATABASE_FOLDER = PROJECT_FOLDER / "database"
CSV_FILE = DATABASE_FOLDER / "contact_submissions.csv"

load_dotenv(PROJECT_FOLDER / ".env")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


# =========================================================
# 3. CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>
    .stApp,
    [data-testid="stMain"] {
        background-color: #101827 !important;
        color: #F8FAFC !important;
    }

    h1, h2, h3, h4 {
        color: #E5C16B !important;
    }

    p, li, label {
        color: #F1F5F9;
    }

    [data-testid="stWidgetLabel"],
    [data-testid="stWidgetLabel"] p,
    .stTextInput label,
    .stSelectbox label {
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }

    .stTextInput input {
        background-color: #FFFFFF !important;
        color: #101827 !important;
        -webkit-text-fill-color: #101827 !important;
        border: 1px solid #D4AF37 !important;
        border-radius: 8px !important;
    }

    .stTextInput input::placeholder {
        color: #64748B !important;
        -webkit-text-fill-color: #64748B !important;
        opacity: 1 !important;
    }

    .stSelectbox [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #101827 !important;
        border: 1px solid #D4AF37 !important;
    }

    .stSelectbox [data-baseweb="select"] * {
        color: #101827 !important;
    }

    .stButton button,
    .stDownloadButton button,
    .stFormSubmitButton button {
        background-color: #D4AF37 !important;
        color: #101827 !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        padding: 10px 16px !important;
    }

    .stButton button:hover,
    .stDownloadButton button:hover,
    .stFormSubmitButton button:hover {
        background-color: #E5C16B !important;
        color: #101827 !important;
    }

    [data-testid="stForm"] {
        background-color: #1B293D;
        padding: 25px;
        border: 1px solid #34445B;
        border-radius: 12px;
    }

    .login-card {
        background: linear-gradient(135deg, #101827, #1C2B40);
        padding: 36px 24px;
        border-radius: 18px;
        border: 1px solid #D4AF37;
        margin: 24px auto 28px auto;
        max-width: 850px;
        text-align: center;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.25);
    }

    .login-icon {
        font-size: 46px;
        margin-bottom: 8px;
    }

    .login-title {
        color: #D4AF37 !important;
        font-size: 36px;
        font-weight: 750;
        margin: 0 0 8px 0;
    }

    .login-subtitle {
        color: #FFFFFF !important;
        font-size: 19px;
        margin: 0;
    }

    .login-description {
        color: #C5CEDA !important;
        font-size: 12px;
        letter-spacing: 2px;
        margin-top: 16px;
    }

    .gold-line {
        width: 65px;
        height: 3px;
        background-color: #D4AF37;
        margin: 18px auto 0 auto;
        border-radius: 5px;
    }

    [data-testid="stMetric"] {
        background-color: #1B293D !important;
        padding: 20px !important;
        border-radius: 12px !important;
        border: 1px solid #D4AF37 !important;
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] * {
        color: #FFFFFF !important;
    }

    [data-testid="stMetricValue"] {
        color: #E5C16B !important;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #D4AF37;
        border-radius: 10px;
        overflow: hidden;
    }

    [data-testid="stAlert"] {
        background-color: #1B293D !important;
        color: #FFFFFF !important;
    }

    hr {
        border-color: #34445B !important;
    }

    .message-card {
        background-color: #1B293D;
        border: 1px solid #D4AF37;
        border-radius: 10px;
        padding: 20px;
        color: #FFFFFF;
        white-space: pre-wrap;
        overflow-wrap: anywhere;
        line-height: 1.7;
        margin-top: 10px;
    }

    .footer {
        text-align: center;
        color: #CBD5E1;
        padding: 20px;
    }

    .footer p {
        color: #CBD5E1 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# 4. SESSION STATE AND PASSWORD CONFIGURATION
# =========================================================

if "admin_authenticated" not in st.session_state:
    st.session_state.admin_authenticated = False

if not ADMIN_PASSWORD:
    st.error(
        "ADMIN_PASSWORD is missing. Add ADMIN_PASSWORD to your "
        "project's .env file, then restart the Streamlit app."
    )
    st.stop()


# =========================================================
# 5. ADMIN LOGIN PAGE
# =========================================================

if not st.session_state.admin_authenticated:

    st.markdown(
        """
<div class="login-card">
    <div class="login-icon">🔐</div>
    <h1 class="login-title">Admin Portal</h1>
    <p class="login-subtitle">
        Dhananjay Kharat – Personal Digital Hub
    </p>
    <p class="login-description">
        SECURE ADMINISTRATION ACCESS
    </p>
    <div class="gold-line"></div>
</div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("admin_login_form"):
        entered_password = st.text_input(
            "Enter Admin Password",
            type="password",
            placeholder="Enter your admin password",
        )

        login_button = st.form_submit_button(
            "🔐 Login to Dashboard",
            use_container_width=True,
        )

    if login_button:
        if hmac.compare_digest(entered_password, ADMIN_PASSWORD):
            st.session_state.admin_authenticated = True
            st.rerun()
        else:
            st.error("Incorrect password. Please try again.")

    st.stop()


# =========================================================
# 6. DASHBOARD HEADER AND LOGOUT
# =========================================================

header_col, logout_col = st.columns([4, 1])

with header_col:
    st.title("📊 Admin Dashboard")
    st.caption("Dhananjay Kharat | Website Enquiry Management")

with logout_col:
    st.write("")
    st.write("")
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.admin_authenticated = False
        st.rerun()

st.divider()


# =========================================================
# 7. LOAD CONTACT FORM SUBMISSIONS
# =========================================================

EXPECTED_COLUMNS = [
    "Submission Date",
    "Full Name",
    "Email",
    "Organisation",
    "Phone",
    "Purpose",
    "Message",
]

if CSV_FILE.exists():
    try:
        df = pd.read_csv(CSV_FILE)
        df.columns = df.columns.astype(str).str.strip()
    except Exception as error:
        st.error(f"Unable to read enquiry records: {error}")
        st.stop()
else:
    df = pd.DataFrame(columns=EXPECTED_COLUMNS)

# Add any expected columns missing from an older CSV file.
for column in EXPECTED_COLUMNS:
    if column not in df.columns:
        df[column] = ""

total_enquiries = len(df)


# =========================================================
# 8. ENQUIRY OVERVIEW
# =========================================================

st.subheader("📊 Enquiry Overview")

metric_col1, metric_col2 = st.columns(2)

with metric_col1:
    st.metric("📩 Total Enquiries", total_enquiries)

with metric_col2:
    st.metric("📋 Available Records", total_enquiries)

st.divider()


# =========================================================
# 9. ENQUIRIES BY PURPOSE
# =========================================================

st.subheader("📈 Enquiries by Purpose")

if total_enquiries > 0:
    purpose_values = (
        df["Purpose"]
        .fillna("Not specified")
        .astype(str)
        .replace("", "Not specified")
    )
    purpose_counts = purpose_values.value_counts()

    st.bar_chart(purpose_counts)

    st.dataframe(
        purpose_counts.rename("Number of Enquiries"),
        use_container_width=True,
    )
else:
    st.info("Purpose statistics will appear when a visitor submits an enquiry.")

st.divider()


# =========================================================
# 10. SEARCH AND FILTER ENQUIRIES
# =========================================================

st.subheader("🔍 Search Enquiries")

search_query = st.text_input(
    "Search by name, email, organisation, phone or any other field",
    placeholder="Enter your search keyword...",
)

filtered_df = df.copy()

if search_query.strip() and not filtered_df.empty:
    search_matches = filtered_df.astype(str).apply(
        lambda column: column.str.contains(
            search_query.strip(),
            case=False,
            na=False,
            regex=False,
        )
    )
    filtered_df = filtered_df[search_matches.any(axis=1)]

st.caption(f"Showing {len(filtered_df)} of {total_enquiries} enquiries")


# =========================================================
# 11. ENQUIRY RECORDS TABLE
# =========================================================

st.divider()
st.subheader("📋 Enquiry Records")

if filtered_df.empty:
    st.info("No enquiries found. Submit a test enquiry through the main website.")
else:
    display_df = filtered_df.reset_index(drop=True)

    styled_df = (
        display_df.style
        .set_properties(
            **{
                "background-color": "#FFFFFF",
                "color": "#101827",
                "border-color": "#D1D5DB",
                "text-align": "left",
            }
        )
        .set_table_styles(
            [
                {
                    "selector": "th",
                    "props": [
                        ("background-color", "#D4AF37"),
                        ("color", "#101827"),
                        ("font-weight", "bold"),
                        ("text-align", "left"),
                    ],
                }
            ]
        )
    )

    st.dataframe(
        styled_df,
        use_container_width=True,
        hide_index=True,
        height=350,
    )


# =========================================================
# 12. INDIVIDUAL ENQUIRY DETAILS
# =========================================================

st.divider()
st.subheader("🔎 View Individual Enquiry")

if not filtered_df.empty:

    # Keep original DataFrame indexes so the selected row maps correctly.
    enquiry_indexes = filtered_df.index.tolist()

    def format_enquiry(row_index):
        row = df.loc[row_index]
        visitor_name = str(row.get("Full Name", "Unknown"))
        visitor_email = str(row.get("Email", "No email"))
        return f"{visitor_name} | {visitor_email}"

    selected_index = st.selectbox(
        "Select an enquiry",
        options=enquiry_indexes,
        format_func=format_enquiry,
    )

    selected_data = df.loc[selected_index]

    details_col1, details_col2 = st.columns(2)

    with details_col1:
        st.markdown("**Full Name**")
        st.write(selected_data.get("Full Name", ""))

        st.markdown("**Email Address**")
        st.write(selected_data.get("Email", ""))

        st.markdown("**Organisation**")
        st.write(selected_data.get("Organisation", ""))

    with details_col2:
        st.markdown("**Contact Number**")
        st.write(selected_data.get("Phone", ""))

        st.markdown("**Purpose**")
        st.write(selected_data.get("Purpose", ""))

        st.markdown("**Submission Date**")
        st.write(selected_data.get("Submission Date", ""))

    st.markdown("### 💬 Visitor Message")

    visitor_message = selected_data.get("Message", "")
    if pd.isna(visitor_message) or not str(visitor_message).strip():
        visitor_message = "No message provided."

    safe_message = html.escape(str(visitor_message))

    st.markdown(
        f'<div class="message-card">{safe_message}</div>',
        unsafe_allow_html=True,
    )

else:
    st.info("Individual enquiry details will appear when records are available.")


# =========================================================
# 13. DOWNLOAD ENQUIRY RECORDS
# =========================================================

st.divider()
st.subheader("📥 Download Enquiry Records")

download_col1, download_col2 = st.columns(2)

with download_col1:
    csv_data = filtered_df.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="📄 Download CSV",
        data=csv_data,
        file_name="website_enquiries.csv",
        mime="text/csv",
        use_container_width=True,
        disabled=filtered_df.empty,
    )

with download_col2:
    excel_buffer = io.BytesIO()

    with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
        filtered_df.to_excel(
            writer,
            index=False,
            sheet_name="Website Enquiries",
        )

    st.download_button(
        label="📊 Download Excel",
        data=excel_buffer.getvalue(),
        file_name="website_enquiries.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True,
        disabled=filtered_df.empty,
    )


# =========================================================
# 14. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        <h3>DHANANJAY KHARAT</h3>
        <p>Personal Digital Hub | Administration Panel</p>
        <p>© 2026 Dhananjay Kharat. All Rights Reserved.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
