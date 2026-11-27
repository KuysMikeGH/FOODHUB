import base64
import re
from pathlib import Path

import streamlit as st


st.set_page_config(page_title="MICHAEL O. BUYAIN", page_icon="👤", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(ellipse at top, #172033 0%, #0b0f14 58%);
        color: #e5e7eb;
    }
    .block-container {
        max-width: 860px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    @keyframes gentle-float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-5px); }
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    h1 {
        background: linear-gradient(90deg, #f3f4f6 5%, #c4b5fd 55%, #93c5fd 100%);
        background-clip: text;
        -webkit-background-clip: text;
        color: transparent;
        font-weight: 750;
        letter-spacing: -0.035em;
    }
    h2, h3 {
        color: #f3f4f6;
        letter-spacing: -0.02em;
    }
    p, label, [data-testid="stMarkdownContainer"] {
        color: #d1d5db;
    }
    [data-testid="stCaptionContainer"] p {
        color: #9ca3af;
    }
    [data-testid="stImage"] img {
        border: 1px solid #374151;
        border-radius: 20px;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
        animation: gentle-float 5s ease-in-out infinite;
        transition: box-shadow 180ms ease, transform 180ms ease;
    }
    [data-testid="stImage"] img:hover {
        box-shadow: 0 0 24px rgba(129, 117, 255, 0.28);
        transform: scale(1.02);
    }
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-color: #293548;
        border-radius: 16px;
        background: rgba(17, 24, 39, 0.72);
        transition: border-color 180ms ease, box-shadow 180ms ease, transform 180ms ease;
    }
    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: #51458f;
        box-shadow: 0 8px 26px rgba(0, 0, 0, 0.18);
        transform: translateY(-1px);
    }
    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea,
    [data-testid="stNumberInput"] input {
        color: #f3f4f6;
        background: #111827;
        border-color: #374151;
        border-radius: 10px;
    }
    [data-testid="stFormSubmitButton"] button,
    [data-testid="stLinkButton"] a {
        color: #f9fafb;
        background: #6d5dfc;
        border: 1px solid #8175ff;
        border-radius: 10px;
        transition: transform 160ms ease, background 160ms ease;
    }
    [data-testid="stFormSubmitButton"] button:hover,
    [data-testid="stLinkButton"] a:hover {
        color: #fff;
        background: #5848e8;
        transform: translateY(-1px);
    }
    [data-testid="stTab"] {
        color: #9ca3af;
    }
    .sticker-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin-top: 0.7rem;
    }
    .profile-sticker {
        padding: 0.3rem 0.65rem;
        border: 1px solid #3b365f;
        border-radius: 999px;
        background: #17172a;
        color: #c4b5fd;
        font-size: 0.72rem;
        font-weight: 650;
        letter-spacing: 0.06em;
    }
    .hobby-card {
        display: flex;
        align-items: flex-end;
        min-height: 190px;
        padding: 0.8rem;
        border: 1px solid #293548;
        border-radius: 14px;
        background-position: center;
        background-size: cover;
        overflow: hidden;
        transition: transform 180ms ease, border-color 180ms ease;
    }
    .hobby-card:hover {
        border-color: #8175ff;
        transform: translateY(-3px);
    }
    .hobby-card-copy {
        width: 100%;
        padding: 0.65rem 0.75rem;
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 10px;
        background: rgba(8, 12, 20, 0.78);
        backdrop-filter: blur(5px);
    }
    .hobby-card-title {
        color: #fff;
        font-size: 1rem;
        font-weight: 700;
    }
    .hobby-card-description {
        margin-top: 0.2rem;
        color: #d1d5db;
        font-size: 0.78rem;
    }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            scroll-behavior: auto !important;
            transition-duration: 0.01ms !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def render_hobby_card(title: str, description: str, image_name: str) -> None:
    image_path = Path(__file__).parent / "assets" / "hobbies" / image_name
    image_data = base64.b64encode(image_path.read_bytes()).decode("ascii")
    st.markdown(
        f"""
        <div class="hobby-card" role="img" aria-label="{title}: {description}"
             style="background-image:
             linear-gradient(180deg, rgba(8, 12, 20, 0.05), rgba(8, 12, 20, 0.72)),
             url('data:image/webp;base64,{image_data}')">
            <div class="hobby-card-copy">
                <div class="hobby-card-title">{title}</div>
                <div class="hobby-card-description">{description}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


if "profile" not in st.session_state:
    st.session_state.profile = {
        "name": "MICHAEL O. BUYAIN",
        "age": 18,
        "email": "michaelbuyain00@gmail.com",
        "skills": "Sleeping and eating",
        "hobbies": "Drawing, painting, playing sudoku",
    }
else:
    if not st.session_state.profile.get("name"):
        st.session_state.profile["name"] = "MICHAEL O. BUYAIN"
    st.session_state.profile.setdefault("age", 18)
    if not st.session_state.profile.get("email"):
        st.session_state.profile["email"] = "michaelbuyain00@gmail.com"
    st.session_state.profile.setdefault("skills", "Sleeping and eating")
    st.session_state.profile.setdefault("hobbies", "Drawing, painting, playing sudoku")

photo_column, title_column = st.columns([1, 3], vertical_alignment="center")
with photo_column:
    st.image("piksur.jpeg", caption="Profile photo", width=150)
with title_column:
    st.title("MICHAEL O. BUYAIN")
    st.caption("A little space for the things that make you, you.")
    st.markdown(
        """
        <div class="sticker-row">
            <span class="profile-sticker">✦ CREATIVE</span>
            <span class="profile-sticker">♡ FOOD LOVER</span>
            <span class="profile-sticker">♫ MUSIC FAN</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

profile_tab, favorites_tab, impression_tab = st.tabs(
    ["👤 Profile", "🍜 Favorites", "💬 First impression"]
)

with profile_tab:
    with st.expander("Edit profile", expanded=False):
        with st.form("profile_form"):
            name = st.text_input("Full name", value=st.session_state.profile["name"])
            age = st.number_input(
                "Age",
                min_value=1,
                max_value=120,
                value=st.session_state.profile["age"],
                step=1,
            )
            email = st.text_input(
                "Gmail address", value=st.session_state.profile["email"]
            )
            skills = st.text_input("Skills", value=st.session_state.profile["skills"])
            hobbies = st.text_input("Hobbies", value=st.session_state.profile["hobbies"])
            submitted = st.form_submit_button("Save profile", type="primary")

        if submitted:
            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()):
                st.error("Please enter a valid Gmail address.")
            else:
                st.session_state.profile = {
                    "name": name.strip(),
                    "age": age,
                    "email": email.strip(),
                    "skills": skills.strip(),
                    "hobbies": hobbies.strip(),
                }
                st.success("Your profile has been saved for this session.")
                st.balloons()

    profile = st.session_state.profile
    with st.container(border=True):
        st.subheader("About")
        name_column, age_column = st.columns(2)
        name_column.markdown("**NAME**")
        name_column.write(profile["name"] or "Not provided")
        age_column.markdown("**AGE**")
        age_column.write(profile["age"])

        st.markdown("**GMAIL**")
        st.write(profile["email"])
        skills_column, hobbies_column = st.columns(2)
        skills_column.markdown("**SKILLS**")
        skills_column.write(profile["skills"] or "Not provided")
        hobbies_column.markdown("**HOBBIES**")
        hobbies_column.write(profile["hobbies"] or "Not provided")

    st.subheader("Hobbies")
    hobby_columns = st.columns(3)
    hobbies = [
        ("Drawing", "Pencil sketches and ideas", "drawing.webp"),
        ("Painting", "Color, texture, and canvas", "painting.webp"),
        ("Playing Sudoku", "Puzzles and number patterns", "sudoku.webp"),
    ]
    for column, (title, description, image_name) in zip(hobby_columns, hobbies):
        with column:
            render_hobby_card(title, description, image_name)

with favorites_tab:
    food_column, music_column = st.columns(2)
    with food_column:
        with st.container(border=True):
            st.subheader("Favorite food")
            st.markdown("🌶️ **Buldak**")
            st.markdown("🍲 **Adobo**")
            st.markdown("🌭 **Corndog**")
    with music_column:
        with st.container(border=True):
            st.subheader("Favorite music")
            st.markdown("🎧 **“Risk It All”**")
            st.caption("Bruno Mars · 30-second preview")
            st.audio(
                "https://audio-ssl.itunes.apple.com/itunes-assets/AudioPreview221/v4/61/fc/d7/"
                "61fcd7e8-ea20-2f90-3672-09516cd050e6/"
                "mzaf_12696195794831485731.plus.aac.p.m4a"
            )
            st.link_button(
                "Open full song on Apple Music",
                "https://music.apple.com/us/album/risk-it-all/1866732792?i=1866732797",
            )
            st.link_button(
                "Search on Spotify",
                "https://open.spotify.com/search/Risk%20It%20All%20Bruno%20Mars",
            )

with impression_tab:
    with st.container(border=True):
        st.subheader("First Impression")
        st.caption("Leave a rating and a comment about the profile.")
        with st.form("first_impression_form"):
            rating = st.select_slider(
                "Rating",
                options=[1, 2, 3, 4, 5],
                value=5,
                format_func=lambda value: f"{value} ⭐",
            )
            comment = st.text_area(
                "Comments", placeholder="Share your first impression..."
            )
            feedback_submitted = st.form_submit_button("Submit rating")

        if feedback_submitted:
            st.session_state.first_impression = {
                "rating": rating,
                "comment": comment.strip(),
            }
            st.success("Thanks for sharing your first impression!")
            st.balloons()

        if "first_impression" in st.session_state:
            feedback = st.session_state.first_impression
            st.write(f"**Your rating:** {feedback['rating']} / 5 ⭐")
            if feedback["comment"]:
                st.write(f"**Your comment:** {feedback['comment']}")
