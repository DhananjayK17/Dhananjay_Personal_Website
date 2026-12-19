import streamlit as st
import csv
from pathlib import Path
from datetime import datetime

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

from services.email_service import send_contact_notification
from services.whatsapp_service import send_whatsapp_notification
from services.sms_service import send_sms_notification


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Dhananjay Kharat  | IITian | IIT Bombay",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="auto"
)


# =========================================================
# 2. HTML RENDERING FUNCTION
# =========================================================

def render_html(content):

    cleaned_content = "\n".join(
        line.lstrip() for line in content.splitlines()
    )

    st.markdown(
        cleaned_content,
        unsafe_allow_html=True
    )


# =========================================================
# 3. CUSTOM CSS
# =========================================================

st.markdown("""
<style>
/* =====================================================
   PROFESSIONAL NAVY + GOLD THEME
   ===================================================== */

:root {
    --page-bg: #0B1220;
    --surface: #142238;
    --surface-light: #1B2D46;
    --gold: #D6B36A;
    --gold-light: #F0D99B;
    --text: #E8EDF5;
    --muted: #B8C4D6;
    --border: #344963;
}

/* Remove Streamlit's white top header / toolbar area. */
header[data-testid="stHeader"],
[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
#MainMenu,
footer {
    display: none !important;
    visibility: hidden !important;
    height: 0 !important;
}

/* Apply the page background to the full browser canvas. */
html,
body,
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
section.main {
    background: var(--page-bg) !important;
    color: var(--text) !important;
    font-family: "Segoe UI", Arial, sans-serif;
}

/* Keep vertical page scrolling available and style its scrollbar. */
html,
body,
[data-testid="stAppViewContainer"] {
    min-height: 100% !important;
    overflow-y: auto !important;
    scrollbar-width: auto;
    scrollbar-color: var(--gold) var(--page-bg);
}

html::-webkit-scrollbar,
body::-webkit-scrollbar,
[data-testid="stAppViewContainer"]::-webkit-scrollbar,
[data-testid="stMain"]::-webkit-scrollbar {
    width: 12px !important;
    display: block !important;
}
html::-webkit-scrollbar-track,
body::-webkit-scrollbar-track,
[data-testid="stAppViewContainer"]::-webkit-scrollbar-track,
[data-testid="stMain"]::-webkit-scrollbar-track {
    background: var(--page-bg) !important;
}
html::-webkit-scrollbar-thumb,
body::-webkit-scrollbar-thumb,
[data-testid="stAppViewContainer"]::-webkit-scrollbar-thumb,
[data-testid="stMain"]::-webkit-scrollbar-thumb {
    background: var(--gold) !important;
    border-radius: 10px;
    border: 2px solid var(--page-bg);
}
html::-webkit-scrollbar-thumb:hover,
body::-webkit-scrollbar-thumb:hover,
[data-testid="stAppViewContainer"]::-webkit-scrollbar-thumb:hover,
[data-testid="stMain"]::-webkit-scrollbar-thumb:hover {
    background: var(--gold-light) !important;
}

.block-container {
    width: min(96vw, 1650px) !important;
    max-width: 1650px !important;
    padding-top: 1.0rem !important;
    padding-bottom: 3rem !important;
    padding-left: clamp(14px, 2vw, 32px) !important;
    padding-right: clamp(14px, 2vw, 32px) !important;
    margin-left: auto !important;
    margin-right: auto !important;
    box-sizing: border-box !important;
}

h1, h2, h3, h4 {
    color: var(--gold) !important;
    font-family: "Segoe UI", Arial, sans-serif;
}
p, li, label {
    color: var(--text);
    line-height: 1.7;
}
.stMarkdown, [data-testid="stCaptionContainer"] {
    color: var(--text);
}

/* Navigation */
.custom-nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    background: var(--surface);
    padding: 18px 22px;
    border: 1px solid var(--gold);
    border-radius: 18px;
    margin-bottom: 32px;
    width: 100%;
    box-sizing: border-box;
}
.custom-nav .brand {
    color: var(--gold-light);
    font-size: 25px;
    font-weight: 750;
    letter-spacing: 1px;
    white-space: nowrap;
}
.custom-nav a {
    color: var(--text) !important;
    text-decoration: none !important;
    font-size: 15px;
    font-weight: 600;
    padding: 9px 12px;
    border-radius: 8px;
    border: 1px solid var(--border);
    transition: all 0.2s ease;
}
.custom-nav a:hover {
    color: var(--page-bg) !important;
    background: var(--gold);
    border-color: var(--gold);
}

/* Hero / home: use the full page width with two supporting side panels. */
.hero {
    padding: clamp(28px, 4vw, 58px);
    background: radial-gradient(circle at 50% 0%, #294361 0%, #203752 42%, #142238 100%);
    border: 1px solid var(--gold);
    border-radius: 22px;
    margin-bottom: 30px;
    box-shadow: 0 18px 45px rgba(0, 0, 0, 0.18);
}
.hero-layout {
    display: grid;
    grid-template-columns: minmax(155px, 0.75fr) minmax(0, 2.8fr) minmax(155px, 0.75fr);
    align-items: center;
    gap: clamp(18px, 3vw, 48px);
}
.hero-main {
    text-align: center;
    min-width: 0;
}
.hero h1 {
    color: var(--gold-light) !important;
    font-size: clamp(30px, 4vw, 54px);
    letter-spacing: 1px;
    line-height: 1.18;
    margin-bottom: 18px;
}
.hero h3 {
    color: var(--text) !important;
    font-weight: 500;
    font-size: clamp(17px, 1.7vw, 23px);
}
.hero p {
    color: var(--muted);
    font-size: clamp(15px, 1.25vw, 18px);
    max-width: 850px;
    margin-left: auto;
    margin-right: auto;
}
.hero-side-card {
    padding: 22px 16px;
    text-align: center;
    background: rgba(8, 17, 31, 0.38);
    border: 1px solid rgba(214, 179, 106, 0.55);
    border-radius: 15px;
}
.hero-side-card .side-icon {
    display: block;
    font-size: 30px;
    margin-bottom: 10px;
}
.hero-side-card strong {
    display: block;
    color: var(--gold-light);
    font-size: 13px;
    letter-spacing: 1.2px;
    margin-bottom: 8px;
}
.hero-side-card span {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.5;
}
/* Subtle side accents make use of the wider canvas without clutter. */
[data-testid="stAppViewContainer"] {
    background-image:
        radial-gradient(ellipse at 3% 18%, rgba(214, 179, 106, 0.055), transparent 24%),
        radial-gradient(ellipse at 97% 42%, rgba(74, 115, 158, 0.09), transparent 26%);
    background-attachment: fixed;
}

/* Featured quotation */
.quote-card {
    text-align: center;
    background: linear-gradient(135deg, #172942, #101C2E);
    border-left: 5px solid var(--gold);
    border-radius: 14px;
    padding: 26px 30px;
    margin: 12px 0 42px 0;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.18);
}
.quote-card blockquote {
    margin: 0;
    padding: 0;
    border: 0;
    color: var(--gold-light);
    font-family: Georgia, "Times New Roman", serif;
    font-size: clamp(20px, 2.5vw, 28px);
    font-style: italic;
    line-height: 1.5;
}
.quote-card .quote-credit {
    color: var(--muted);
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 14px;
    margin-top: 14px;
    letter-spacing: 1px;
}

/* Content cards */
.section-card {
    background: var(--surface);
    padding: 24px;
    border: 1px solid var(--border);
    border-radius: 16px;
    min-height: 185px;
    margin-bottom: 15px;
}
.section-card h3 {
    font-size: 23px;
}
.gold-text {
    color: var(--gold-light) !important;
    font-weight: 700;
}
hr {
    border-color: var(--border) !important;
    margin-top: 32px;
    margin-bottom: 32px;
}

/* Buttons */
.stLinkButton > a,
.stFormSubmitButton button,
[data-testid="stPageLink"] a {
    background: var(--gold) !important;
    color: #101827 !important;
    border: 1px solid var(--gold) !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    transition: all 0.2s ease;
}
.stLinkButton > a:hover,
.stFormSubmitButton button:hover,
[data-testid="stPageLink"] a:hover {
    background: var(--gold-light) !important;
    color: #101827 !important;
    border-color: var(--gold-light) !important;
    transform: translateY(-2px);
}

/* Contact form labels and fields */
.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stCheckbox label,
[data-testid="stWidgetLabel"] {
    color: var(--text) !important;
    font-weight: 650 !important;
}
.stTextInput input,
.stTextArea textarea {
    background: #F8FAFC !important;
    color: #101827 !important;
    -webkit-text-fill-color: #101827 !important;
    border: 1px solid var(--gold) !important;
    border-radius: 9px !important;
}
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}
.stSelectbox [data-baseweb="select"] > div {
    background: #F8FAFC !important;
    color: #101827 !important;
    border: 1px solid var(--gold) !important;
    border-radius: 9px !important;
}
.stSelectbox [data-baseweb="select"] * {
    color: #101827 !important;
}
.stCheckbox p {
    color: var(--text) !important;
}
[data-testid="stAlert"] {
    color: var(--text) !important;
    background: var(--surface) !important;
}

/* Media feature */
.media-feature-card {
    background: linear-gradient(135deg, var(--surface), var(--surface-light));
    border: 1px solid var(--gold);
    border-radius: 16px;
    padding: 26px;
    margin: 12px 0 18px 0;
    text-align: left;
}
.media-feature-card h3 {
    color: var(--gold-light) !important;
    margin-top: 0;
    font-size: 24px;
}
.media-feature-card p {
    color: var(--text) !important;
    margin-bottom: 8px;
}
.media-publication {
    color: var(--gold-light) !important;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    font-size: 12px !important;
}

/* Footer */
.footer {
    text-align: center;
    padding: 32px 18px;
    border-top: 1px solid var(--border);
    margin-top: 48px;
}
.footer p {
    color: var(--muted);
}

/* Mobile layout */
@media screen and (max-width: 768px) {
    .custom-nav {
        justify-content: center;
    }
    .custom-nav .brand {
        width: 100%;
        text-align: center;
        font-size: 21px;
    }
    .custom-nav a {
        font-size: 13px;
        padding: 8px 10px;
    }
    .hero {
        padding: 30px 16px;
    }
    .hero-layout {
        grid-template-columns: 1fr;
        gap: 16px;
    }
    .hero-side-card {
        padding: 15px;
    }
    .hero h3 {
        font-size: 17px;
    }
    .hero p {
        font-size: 15px;
    }
    .block-container {
        width: 100% !important;
        max-width: 100% !important;
        padding-left: 14px !important;
        padding-right: 14px !important;
    }
    .quote-card {
        padding: 22px 16px;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 4. NAVIGATION BAR
# =========================================================

# Streamlit page link to the separate Admin Dashboard.
# Keep this outside the HTML navbar so Streamlit handles page routing.
admin_col_left, admin_col_right = st.columns([5, 1])

with admin_col_right:
    st.page_link(
        "pages/1_Admin_Dashboard.py",
        label="Admin Login",
        icon="🔐",
        use_container_width=True
    )

render_html("""
<div class="custom-nav">

    <div class="brand">DHANANJAY KHARAT</div>

    <a href="#home">Home</a>
    <a href="#about">About Me</a>
    <a href="#journey">My Journey</a>
    <a href="#achievements">Achievements</a>
    <a href="#media">Media Feature</a>
    <a href="#podcast">Podcast</a>
    <a href="#contact">Contact</a>

</div>
""")


# =========================================================
# 5. HOME / HERO SECTION
# =========================================================

render_html("""
<div id="home"></div>

<div class="hero">
    <div class="hero-layout">

        <div class="hero-side-card">
            <span class="side-icon">🎓</span>
            <strong>ACADEMIC FOUNDATION</strong>
            <span>BTech-Mechanical Engineering<br>MTech-Technology & Development<br>IIT Bombay</span>
        </div>

        <div class="hero-main">
            <h1>DHANANJAY KHARAT -MTech IITB</h1>
            <h3>Engineer | IIT Bombay Alumnus | Technology Professional</h3>
            <p><strong>Connecting Technology, People, Ideas and Experiences.</strong></p>
            <p>
                Welcome to my personal digital space. Explore my professional journey,
                academic experiences, achievements, podcast conversations and memories.
            </p>
        </div>

        <div class="hero-side-card">
            <span class="side-icon">🚀</span>
            <strong>AREAS OF INTEREST</strong>
            <span>Technology &amp; Innovation<br>Project Management<br>Podcasting</span>
        </div>

    </div>
</div>
""")


render_html("""
<div class="quote-card">
    <blockquote>
        “Keep learning. Keep building. Keep connecting.”
    </blockquote>
    <div class="quote-credit">-Dhananjay Kharat</div>
</div>
""")


# =========================================================
# 6. ABOUT ME
# =========================================================

render_html('<div id="about"></div>')

st.header("A Little About Me")

st.write("""
Hello! I am Dhananjay Kharat from Ratnagiri, Maharashtra, India.

I completed my Bachelor's degree in Mechanical Engineering from
Dr. Babasaheb Ambedkar Technological University, Lonere, and then
earned my Master's degree from IIT Bombay (Technology & Development).

Currently working in the technology domain at Tata AIA, I am interested
in technology project management, digital transformation and Generative AI.

I also host the IIT Bombay Alumni Podcast Series, where I connect with
accomplished alumni and bring their experiences and journeys to a wider audience.
""")

st.divider()


# =========================================================
# 7. MY JOURNEY
# =========================================================

render_html('<div id="journey"></div>')

st.header("My Journey")

col1, col2, col3 = st.columns(3)

with col1:

    render_html("""
    <div class="section-card">

        <h3>🎓 Education</h3>

        <p class="gold-text">IIT Bombay</p>
        <p>Master of Technology</p>
        <p>Technology &amp; Development</p>
        <p>Mechanical Engineering</p>

    </div>
    """)

with col2:

    render_html("""
    <div class="section-card">

        <h3>💼 Professional Career</h3>

        <p class="gold-text">Tata AIA</p>
        <p>Assistant Manager – Technology</p>
        <p>Technology Project Management</p>
        <p>Digital Transformation</p>

    </div>
    """)

with col3:

    render_html("""
    <div class="section-card">

        <h3>🎙️ Podcast Journey</h3>

        <p class="gold-text">IIT Bombay Alumni</p>
        <p>Podcast Host</p>
        <p>Founder & Executive Producer</p>
        <p>Connecting Inspiring People</p>

    </div>
    """)

st.divider()


# =========================================================
# PROFESSIONAL JOURNEY TIMELINE
# =========================================================

st.header("🚀 My Professional & Academic Timeline")

timeline = [

    {
        "year": "2014-2018",
        "title": "Bachelor of Technology",
        "organization": "Mechanical Engineering",
        "description": "Started my engineering journey at Dr. BATU, Lonere, Raigad."
    },

    {
        "year": "2022–2023",
        "title": "Student Leadership",
        "organization": "IIT Bombay",
        "description": "Served as H17 Maintenance Councillor and Placement Office Interview Coordinator."
    },

    {
        "year": "2022-2024",
        "title": "Master of Technology",
        "organization": "IIT Bombay – Technology and Development",
        "description": "Completed MTech and worked on an engineering innovation project."
    },

    {
        "year": "August 2024",
        "title": "Professional Career",
        "organization": "Tata AIA",
        "description": "Joined through the RISE 6.0 Management Trainee programme."
    },

    {
        "year": "Sept 2025 - Present",
        "title": "Assistant Manager",
        "organization": "Tata AIA",
        "description": "Confirmed in the organisation and continued my technology career."
    },

    {
        "year": "2025–2028",
        "title": "Alumni Association",
        "organization": "IIT Bombay Alumni Association – Mumbai Chapter",
        "description": "Serving as Executive Committee Member."
    },

    {
        "year": "2025–Present",
        "title": "Podcast Journey",
        "organization": "IIT Bombay Alumni Podcast Series",
        "description": "Hosting conversations with accomplished alumni and professionals."
    }

]

for item in timeline:

    with st.container(border=True):

        col1, col2 = st.columns([1, 4])

        with col1:
            st.subheader(item["year"])

        with col2:
            st.markdown(f"### {item['title']}")
            st.markdown(f"**{item['organization']}**")
            st.write(item["description"])


# =========================================================
# 8. ACHIEVEMENTS
# =========================================================

render_html('<div id="achievements"></div>')

st.header("🏆 Highlights & Achievements")

col1, col2 = st.columns(2)

with col1:

    render_html("""
    <div class="section-card">

        <h3>Leadership & Recognition</h3>

        <p>• IIT Bombay Alumni Association – Mumbai Chapter EC Member</p>
        <p>• H17 Maintenance Councillor</p>
        <p>• IIT Bombay Placement Office Interview Coordinator</p>
        <p>• IITB-TUM-SEED O&M Coordinator</p>

    </div>
    """)

with col2:

    render_html("""
    <div class="section-card">

        <h3>Technology & Innovation</h3>

        <p>• Engineering Research and Prototyping</p>
        <p>• Technology Project Management</p>
        <p>• Generative AI Application Development</p>
        <p>• Digital Transformation Initiatives</p>

    </div>
    """)

st.divider()


# =========================================================
# FEATURED IN THE INDIAN EXPRESS
# =========================================================

render_html('<div id="media"></div>')

st.header("📰 Featured in the Media")

render_html("""
<div class="media-feature-card">
    <p class="media-publication">The Indian Express · Education</p>
    <h3>Life in an IIT Bombay Fellowship</h3>
    <p>
        Read my feature in The Indian Express about my experience
        at IIT Bombay and my MTech journey.
    </p>
</div>
""")

st.link_button(
    "📰 Read My Indian Express Feature",
    "https://indianexpress.com/article/education/life-in-an-iit-bombay-fellowship-mtech-maharashtra-student-jee-main-advanced-9519867/",
    use_container_width=True
)

st.divider()


# =========================================================
# SOCIAL MEDIA INTEGRATION
# =========================================================

st.header("🌐 Connect With Me")

st.write(
    "Let's connect professionally and socially. "
    "Follow my podcast conversations and updates."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.link_button(
        "🅾 Instagram",
        "https://www.instagram.com/dhananjay_kharat_iitb?knvt=MXdsYjBudmR6NHRsbQ%3D%3D&utm_source=qr",
        use_container_width=True
    )

with col2:
    st.link_button(
        "✉️ Email Me",
        "mailto:dhananjaykharat001@gmail.com",
        use_container_width=True
    )

with col3:
    st.link_button(
        "💬 WhatsApp Me",
        "https://wa.me/919137722624",
        use_container_width=True
    )


# =========================================================
# 9. YOUTUBE & PODCAST
# =========================================================

render_html('<div id="podcast"></div>')

st.divider()

st.header("🎙️ IIT Bombay Alumni Podcast & YouTube")

st.write(
    "Explore my podcast conversations, interviews, "
    "and experiences with accomplished professionals and IIT Bombay alumni."
)

videos = [

    {
        "title": "Dr. Viral Acharya: Journey Before, During & After IIT Bombay | RBI Exit | Dhananjay Kharat Podcast",
        "url": "https://www.youtube.com/watch?v=lngyQ8LKTNg"
    },

    {
        "title": "From IIT Bombay to IAS | AIR 12 UPSC Journey | IAS Ashima Mittal | Podcast | Dhananjay Kharat",
        "url": "https://www.youtube.com/watch?v=bRdKyIoMj3Y"
    },

    {
        "title": "IIT Bombay to First Indian President of USA University | Exclusive Podcast with Dr. Beheruz Sethna",
        "url": "https://www.youtube.com/watch?v=X-Bp-YxOFq4"
    }

]

col1, col2, col3 = st.columns(3)

columns = [col1, col2, col3]

for column, video in zip(columns, videos):

    with column:

        st.subheader(video["title"])

        st.video(video["url"])

st.write("")

st.link_button(
    "▶ Visit My YouTube Channel",
    "https://www.youtube.com/@DhananjayKharat_IITB",
    use_container_width=True
)


# =========================================================
# 10. CONNECT WITH ME
# =========================================================

render_html('<div id="contact"></div>')

st.header("🤝 Let's Connect")

st.write("""
Have an interesting idea, professional opportunity,
podcast invitation or simply want to have a conversation?

I would be happy to hear from you.
""")

col1, col2, col3 = st.columns(3)

with col1:

    render_html("""
    <div class="section-card">

        <h3>💼 Professional Discussions</h3>

        <p>
            Technology, project management
            and career discussions.
        </p>

    </div>
    """)

with col2:

    render_html("""
    <div class="section-card">

        <h3>🎙️ Podcast Collaborations</h3>

        <p>
            Podcast invitations, guest interactions
            and collaborations.
        </p>

    </div>
    """)

with col3:

    render_html("""
    <div class="section-card">

        <h3>🎓 Mentorship</h3>

        <p>
            Knowledge sharing and academic
            or professional guidance.
        </p>

    </div>
    """)


# =========================================================
# 11. PROFESSIONAL CONTACT FORM
# =========================================================

st.divider()

st.header("📩 Send Me a Message")

st.write(
    "Have an opportunity, collaboration idea, professional query, "
    "or simply want to connect? Feel free to reach out."
)


# =========================================================
# DATABASE AND FILE CONFIGURATION
# =========================================================

PROJECT_DIR = Path(__file__).resolve().parent
DATABASE_DIR = PROJECT_DIR / "database"

DATABASE_DIR.mkdir(
    parents=True,
    exist_ok=True
)

CONTACT_FILE = DATABASE_DIR / "contact_submissions.csv"

EXCEL_FILE = DATABASE_DIR / "contact_submissions.xlsx"

CONTACT_HEADERS = [
    "Submission Date",
    "Full Name",
    "Email",
    "Organisation",
    "Phone",
    "Purpose",
    "Message"
]


# =========================================================
# CONTACT FORM
# =========================================================

with st.form("professional_contact_form"):

    st.subheader("Your Details")

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input(
            "Full Name *",
            placeholder="Enter your full name"
        )

    with col2:

        email = st.text_input(
            "Email Address *",
            placeholder="Enter your email address"
        )

    col1, col2 = st.columns(2)

    with col1:

        organisation = st.text_input(
            "Organisation",
            placeholder="Company / College / Organisation"
        )

    with col2:

        phone = st.text_input(
            "Contact Number (Optional)",
            placeholder="Enter your contact number"
        )

    purpose = st.selectbox(
        "Purpose of Contact *",
        [
            "Select an option",
            "Professional Networking",
            "Career Opportunity",
            "Podcast Invitation",
            "Speaking Engagement",
            "IIT Bombay Alumni Connect",
            "Mentorship / Guidance",
            "Business Collaboration",
            "Other"
        ]
    )

    message = st.text_area(
        "Your Message *",
        placeholder="Write your message here...",
        height=150
    )

    consent = st.checkbox(
        "I agree to be contacted regarding my enquiry."
    )

    submitted = st.form_submit_button(
        "Submit Message",
        use_container_width=True
    )


# =========================================================
# FORM VALIDATION AND DATA STORAGE
# =========================================================

if submitted:

    if not name.strip():

        st.error("Please enter your full name.")

    elif (
        not email.strip()
        or "@" not in email
        or "." not in email.split("@")[-1]
    ):

        st.error("Please enter a valid email address.")

    elif purpose == "Select an option":

        st.error("Please select the purpose of contact.")

    elif not message.strip():

        st.error("Please enter your message.")

    elif not consent:

        st.error("Please provide your consent before submitting.")

    else:

        submission_data = [
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            name.strip(),
            email.strip(),
            organisation.strip(),
            phone.strip(),
            purpose,
            message.strip()
        ]

        # --------------------------------------------
        # 1. SAVE DATA IN CSV AND EXCEL
        # --------------------------------------------

        try:

            file_exists = CONTACT_FILE.exists()

            with open(
                CONTACT_FILE,
                mode="a",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                if not file_exists:
                    writer.writerow(CONTACT_HEADERS)

                writer.writerow(submission_data)

            if EXCEL_FILE.exists():

                workbook = load_workbook(EXCEL_FILE)
                sheet = workbook.active

            else:

                workbook = Workbook()
                sheet = workbook.active
                sheet.title = "Contact Submissions"

                sheet.append(CONTACT_HEADERS)

                for cell in sheet[1]:

                    cell.font = Font(
                        bold=True,
                        color="FFFFFF"
                    )

                    cell.fill = PatternFill(
                        start_color="17365D",
                        end_color="17365D",
                        fill_type="solid"
                    )

                    cell.alignment = Alignment(
                        horizontal="center"
                    )

                sheet.freeze_panes = "A2"

            sheet.append(submission_data)

            for column in sheet.columns:

                max_length = max(
                    len(str(cell.value or ""))
                    for cell in column
                )

                sheet.column_dimensions[
                    column[0].column_letter
                ].width = min(max_length + 4, 50)

            workbook.save(EXCEL_FILE)
            workbook.close()

            st.success(
                "Thank you! Your message has been submitted successfully."
            )

            st.info(
                "Your submission has been recorded in CSV and Excel files."
            )

        except Exception as error:

            st.error(
                f"An error occurred while saving your submission: {error}"
            )

        else:

            # --------------------------------------------
            # 2. PREPARE NOTIFICATION DATA
            # --------------------------------------------

            email_data = {
                "full_name": name.strip(),
                "email": email.strip(),
                "organisation": organisation.strip(),
                "contact_number": phone.strip(),
                "purpose": purpose,
                "message": message.strip()
            }

            # --------------------------------------------
            # 3. SEND EMAIL NOTIFICATION
            # --------------------------------------------

            try:

                send_contact_notification(email_data)

                st.success(
                    "📧 Email notification sent successfully!"
                )

            except Exception as email_error:

                st.warning(
                    "Your submission is saved, but the email notification "
                    "could not be sent. Please check the email configuration."
                )

                print(
                    "Email notification error:",
                    email_error
                )

            # --------------------------------------------
            # 4. SEND WHATSAPP NOTIFICATION
            # --------------------------------------------

            try:

                send_whatsapp_notification(
                    "New contact form submission received on your website."
                )

                st.success(
                    "📱 WhatsApp notification sent successfully!"
                )

            except Exception as whatsapp_error:

                st.warning(
                    "Your submission is saved, but the WhatsApp notification "
                    "could not be sent. Please check the WhatsApp configuration."
                )

                print(
                    "WhatsApp notification error:",
                    whatsapp_error
                )

            # --------------------------------------------
            # 5. GENERATE SMS NOTIFICATION
            # --------------------------------------------

            try:

                send_sms_notification(email_data)

                st.success(
                    "💬 SMS notification generated successfully!"
                )

            except Exception as sms_error:

                st.warning(
                    "Your submission is saved, but the SMS notification "
                    "could not be generated."
                )

                print(
                    "SMS notification error:",
                    sms_error
                )

            st.balloons()


st.caption(
    "Your information will be used only to respond to your enquiry."
)


# =========================================================
# 12. FOOTER
# =========================================================

render_html(f"""
<div class="footer">

    <h3>DHANANJAY KHARAT</h3>

    <p>
        Connecting Technology, People, Ideas and Experiences.
    </p>

    <p>
        © {datetime.now().year} Dhananjay Kharat. All Rights Reserved.
    </p>

</div>
""")