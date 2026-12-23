import streamlit as st


def generate_birthday_message(name, interests, personality, memory):
    personality = personality.lower()

    if "funny" in personality:
        opening = f"Life becomes more joyful with someone like you, {name}!"
        wish = "May your year be filled with laughter, fun adventures and unforgettable moments."
    elif "kind" in personality or "caring" in personality:
        opening = f"The world is brighter because of your kindness, {name}!"
        wish = "May all the kindness you share return to you as happiness."
    elif "creative" in personality:
        opening = f"Your creativity makes the world more beautiful, {name}!"
        wish = "May this year bring you inspiration, exciting ideas and wonderful opportunities."
    else:
        opening = f"Today is a special celebration of you, {name}!"
        wish = "May your year be filled with happiness, success and beautiful surprises."

    return f"""
Dear {name},

Happy Birthday! ♡

{opening}

Your love for {interests} makes you even more interesting.

One special memory to cherish:
{memory}

{wish}

Keep shining and creating beautiful memories!

With warm wishes ♡
"""


st.set_page_config(
    page_title="BirthdayVerse AI",
    page_icon="🤎",
    layout="wide",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700&family=Poppins:wght@300;400;500;600&display=swap');

.stApp {
    background: #F4EBDD;
}

.block-container {
    max-width: 1200px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

header, footer {
    visibility: hidden;
}

.brand {
    text-align: center;
    font-family: 'Poppins', sans-serif;
    color: #76563E;
    letter-spacing: 9px;
    font-size: 13px;
    padding: 12px;
}

.topline {
    height: 1px;
    background: #C8AE8D;
    margin: 15px 0 35px 0;
}

.hero-box {
    background: linear-gradient(120deg, #E7D5BF, #F8F1E7);
    border: 1px solid #CDB393;
    border-radius: 24px;
    padding: 55px 45px;
    box-shadow: 0 15px 40px rgba(73, 48, 31, 0.10);
}

.eyebrow {
    color: #A17A52;
    font-family: 'Poppins', sans-serif;
    letter-spacing: 4px;
    font-size: 11px;
    font-weight: 600;
}

.hero-title {
    color: #493124 !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 52px !important;
    line-height: 1.2;
    margin: 18px 0;
}

.hero-description {
    color: #735943;
    font-family: 'Poppins', sans-serif;
    font-size: 14px;
    line-height: 2;
    max-width: 500px;
}

.art-card {
    background: #76563E;
    border-radius: 20px;
    padding: 30px 20px;
    text-align: center;
    color: #F8EBDD;
    min-height: 270px;
    border: 1px solid #B99870;
    box-shadow: 0 12px 25px rgba(40, 25, 16, 0.15);
}

.art-card .number {
    font-family: 'Poppins', sans-serif;
    font-size: 11px;
    letter-spacing: 4px;
    color: #D8BD9B;
}

.art-card .big {
    font-family: 'Playfair Display', serif;
    font-size: 76px;
    color: #F1DFC7;
    margin: 22px 0 5px;
}

.art-card .quote {
    font-family: 'Playfair Display', serif;
    font-size: 21px;
    color: #F8EBDD;
}

.section-title {
    text-align: center;
    color: #563B2D !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 34px !important;
    margin-top: 30px;
}

.section-subtitle {
    text-align: center;
    color: #987A5D;
    font-family: 'Poppins', sans-serif;
    font-size: 13px;
    letter-spacing: 1px;
}

.feature {
    background: #FBF7F0;
    border: 1px solid #DDCBB5;
    border-radius: 17px;
    padding: 25px 20px;
    min-height: 175px;
    box-shadow: 0 8px 22px rgba(73, 48, 31, 0.06);
}

.feature-icon {
    font-size: 27px;
}

.feature h3 {
    color: #63442F !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 21px;
}

.feature p {
    color: #856B52;
    font-family: 'Poppins', sans-serif;
    font-size: 12px;
    line-height: 1.8;
}

.stButton > button {
    background: #62432F;
    color: #FFF8EC;
    border: 1px solid #B99A72;
    border-radius: 30px;
    padding: 15px 20px;
    font-family: 'Poppins', sans-serif;
    letter-spacing: 1px;
}

.stButton > button:hover {
    background: #402B20;
    color: white;
    border: 1px solid #B99A72;
}

.footer {
    text-align: center;
    color: #987A5D;
    font-family: 'Poppins', sans-serif;
    font-size: 11px;
    letter-spacing: 3px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown(
    "<div class='brand'>B I R T H D A Y V E R S E</div>",
    unsafe_allow_html=True,
)
st.markdown("<div class='topline'></div>", unsafe_allow_html=True)

# HERO SECTION
left, right = st.columns([1.5, 1], gap="large")

with left:
    st.markdown("""
    <div class="hero-box">
        <div class="eyebrow">✦ THE ART OF CELEBRATING SOMEONE ✦</div>
        <div class="hero-title">A Birthday<br>Made of Memories.</div>
        <div class="hero-description">
            Not just another birthday wish. A whole little
            universe created around their personality,
            favourite things and beautiful memories.
            <br><br>
            Because everyone deserves a day that feels
            like their own story.
        </div>
    </div>
    """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="art-card">
        <div class="number">A LITTLE WORLD OF MAGIC</div>
        <div class="big">✧</div>
        <div class="quote">Made just for you.</div>
        <div style="color:#D8BD9B; margin-top:20px; letter-spacing:5px;">
            ♡ &nbsp; ✦ &nbsp; ♡
        </div>
        <div style="font-size:11px; color:#E6D2B7; margin-top:25px;">
            MEMORIES • MOMENTS • SURPRISES
        </div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# BIRTHDAY CREATION FORM
if "show_form" not in st.session_state:
    st.session_state.show_form = False

a, b, c = st.columns([1, 2, 1])

with b:
    if st.button("✧ CREATE YOUR BIRTHDAY UNIVERSE ✧", use_container_width=True):
        st.session_state.show_form = True

if st.session_state.show_form:
    st.write("")
    st.markdown(
        "<h2 style='text-align:center;'>Let's Create Something Special</h2>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p style='text-align:center;'>Tell us a little about the birthday person ♡</p>",
        unsafe_allow_html=True,
    )

    with st.form("birthday_form"):
        name = st.text_input("🎂 Birthday Person's Name")
        relationship = st.selectbox(
            "♡ Your Relationship",
            ["Friend", "Sister", "Brother", "Mother", "Father", "Cousin", "Other"],
        )
        interests = st.text_input(
            "✧ What do they love?",
            placeholder="Books, music, travelling, art...",
        )
        personality = st.selectbox(
            "🌷 Describe their personality",
            [
                "Kind and Caring",
                "Funny and Cheerful",
                "Creative and Dreamy",
                "Calm and Simple",
                "Adventurous",
                "Other",
            ],
        )
        favourite_things = st.text_input(
            "🎁 Their Favourite Things",
            placeholder="Favourite food, colour, hobbies...",
        )
        memory = st.text_area(
            "📜 A Special Memory",
            placeholder="Write a beautiful memory you share...",
        )
        photo = st.file_uploader(
            "📷 Upload a Birthday Photo (Optional)",
            type=["png", "jpg", "jpeg"],
        )
        submitted = st.form_submit_button(
            "CREATE THEIR SPECIAL EXPERIENCE ✨",
            use_container_width=True,
        )

        if submitted:
            if name.strip() == "":
                st.warning("Please enter the birthday person's name.")
            else:
                st.session_state.birthday_data = {
                    "name": name,
                    "relationship": relationship,
                    "interests": interests,
                    "personality": personality,
                    "favourite_things": favourite_things,
                    "memory": memory,
                }
                st.session_state.birthday_photo = photo
                st.session_state.form_submitted = True

# BIRTHDAY UNIVERSE & PERSONALIZED LETTER
if st.session_state.get("form_submitted", False):
    data = st.session_state.birthday_data

    st.markdown("""
    <div style="
        background:#654735;
        padding:30px;
        border-radius:20px;
        text-align:center;
        margin-top:25px;
        border:1px solid #B99A72;
    ">
        <p style="color:#E8D2B5; letter-spacing:4px;">
            ✧ A SPECIAL WORLD ✧
        </p>
        <h1 style="
            color:#FFF4E5;
            font-family:Georgia;
            font-size:38px;
        ">
            Birthday Universe
        </h1>
        <p style="color:#F3E4D0;">
            A little world created just for someone special.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.markdown(
        f"<h2 style='color:#563B2D !important;'>Dear {data['name']} ♡</h2>",
        unsafe_allow_html=True,
    )

    details = [
        ("♡ Relationship", data["relationship"]),
        ("✧ Interests", data["interests"]),
        ("🌷 Personality", data["personality"]),
        ("🎁 Favourite Things", data["favourite_things"]),
        ("📜 Special Memory", data["memory"]),
    ]

    for label, value in details:
        st.markdown(
            f"""
            <div style="
                background:#FBF7F0;
                border:1px solid #D8C3A9;
                border-radius:12px;
                padding:15px 20px;
                margin:10px 0;
            ">
                <div style="color:#A17A52; font-size:13px; letter-spacing:1px;">{label}</div>
                <div style="color:#493124; font-size:17px; margin-top:7px;">{value if value else "Not provided"}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if st.session_state.get("birthday_photo") is not None:
        st.write("")
        st.markdown(
            "<h2 style='color:#563B2D !important;'>Our Special Memory ♡</h2>",
            unsafe_allow_html=True,
        )
        st.image(st.session_state.birthday_photo, width=450)

    st.write("")
    st.divider()
    st.markdown(
        "<h2 style='text-align:center;'>A Letter Just For You ♡</h2>",
        unsafe_allow_html=True,
    )

    letter = generate_birthday_message(
        data["name"],
        data["interests"] if data["interests"] else "many lovely things",
        data["personality"],
        data["memory"] if data["memory"] else "All the beautiful moments we have shared.",
    )
    letter += f"\n\nWith lots of good wishes,\nYour {data['relationship']}"

    st.markdown(
        f"""
        <div style="
            background:#F9F1E5;
            border:2px solid #B99A72;
            border-radius:18px;
            padding:35px;
            color:#563B2D;
            font-family:Georgia,serif;
            font-size:17px;
            line-height:2;
            white-space:pre-wrap;
        ">{letter}</div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    st.download_button(
        "📜 Download Birthday Letter",
        data=letter,
        file_name=f"{data['name']}_Birthday_Letter.txt",
        mime="text/plain",
    )

# VINTAGE BIRTHDAY SURPRISE
if st.session_state.get("form_submitted", False):
    st.markdown("""
    <style>
    .vintage-scene {
        background: #F1E5D3;
        border: 1px solid #C6A77E;
        border-radius: 22px;
        padding: 35px 18px;
        text-align: center;
        color: #563B2D;
        overflow: hidden;
    }

    .vintage-envelope {
        width: 280px;
        height: 175px;
        margin: 35px auto 20px;
        position: relative;
        background: #A77C4F;
        border-radius: 5px;
        box-shadow: 0 15px 30px #76563E40;
    }

    .vintage-envelope:before {
        content: "";
        position: absolute;
        inset: 0;
        background: #C09A6B;
        clip-path: polygon(0 0, 50% 58%, 100% 0);
    }

    .vintage-envelope:after {
        content: "♡";
        position: absolute;
        top: 65px;
        left: 125px;
        color: #F7EBD9;
        font-size: 30px;
    }

    .ribbon {
        position: absolute;
        width: 100%;
        height: 8px;
        top: 85px;
        background: #E0C39A;
        transform: rotate(-2deg);
    }

    .surprise-heading {
        font-family: Georgia, serif;
        font-size: 32px;
        color: #63452F;
        font-style: italic;
    }

    .surprise-subtitle {
        font-family: Georgia, serif;
        color: #987653;
        font-size: 16px;
    }

    .teddy-stage {
        position: relative;
        height: 270px;
        margin: 20px auto;
    }

    .teddy {
        position: absolute;
        left: 50%;
        bottom: 0;
        transform: translateX(-50%);
        font-size: 125px;
        animation: teddy-pop 1.2s ease-out both;
        z-index: 2;
    }

    .balloon {
        position: absolute;
        width: 43px;
        height: 55px;
        border-radius: 50%;
        bottom: 80px;
        animation: float-away 5s ease-in infinite;
    }

    .balloon:after {
        content: "";
        position: absolute;
        height: 65px;
        border-left: 1px solid #987653;
        left: 21px;
        top: 53px;
    }

    .b1 { left: 18%; background: #A87950; animation-delay: 0s; }
    .b2 { left: 34%; background: #E6D2B5; animation-delay: .7s; }
    .b3 { left: 52%; background: #76563E; animation-delay: 1.2s; }
    .b4 { left: 69%; background: #C69D70; animation-delay: .4s; }
    .b5 { left: 82%; background: #F2E6D2; animation-delay: 1.5s; }

    @keyframes float-away {
        0% { transform: translateY(0) rotate(0deg); opacity: 1; }
        100% { transform: translateY(-350px) rotate(15deg); opacity: 0; }
    }

    @keyframes teddy-pop {
        from { transform: translate(-50%, 100px) scale(.5); opacity: 0; }
        to { transform: translate(-50%, 0) scale(1); opacity: 1; }
    }

    .parchment {
        max-width: 700px;
        margin: 30px auto;
        padding: 42px 30px;
        background:
            radial-gradient(ellipse at top left, #E9D5B7, transparent 45%),
            #F8EEDC;
        border: 1px solid #C6A77E;
        box-shadow: 0 12px 35px #65452B25;
        color: #503522;
        text-align: left;
        line-height: 2;
        font-family: Georgia, serif;
        white-space: pre-wrap;
        animation: paper-reveal 1.5s ease both;
    }

    .parchment-title {
        text-align: center;
        font-family: cursive;
        font-size: 30px;
        color: #70472D;
    }

    @keyframes paper-reveal {
        from { opacity: 0; transform: translateY(35px); }
        to { opacity: 1; transform: translateY(0); }
    }
    </style>
    """, unsafe_allow_html=True)

    if not st.session_state.get("surprise_open", False):
        st.markdown("""
        <div class="vintage-scene">
            <div class="surprise-heading">A Little Something for You</div>
            <div class="vintage-envelope">
                <div class="ribbon"></div>
            </div>
            <div class="surprise-subtitle">
                A beautiful memory is waiting inside...
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Untie the Ribbon ♡", key="open_vintage_surprise"):
            st.session_state.surprise_open = True
            st.rerun()
    else:
        data = st.session_state.birthday_data
        letter = generate_birthday_message(
            data["name"],
            data["interests"] or "many lovely things",
            data["personality"],
            data["memory"] or "All our beautiful shared moments.",
        )
        letter += f"\n\nWith warm wishes,\nYour {data['relationship']} ♡"

        st.markdown("""
        <div class="vintage-scene">
            <div class="surprise-heading">A Beautiful Surprise Awaits</div>
            <div class="teddy-stage">
                <div class="balloon b1"></div>
                <div class="balloon b2"></div>
                <div class="balloon b3"></div>
                <div class="balloon b4"></div>
                <div class="balloon b5"></div>
                <div class="teddy">🧸</div>
            </div>
            <div class="surprise-subtitle">
                A little happiness, wrapped with love ♡
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class="parchment">
                <div class="parchment-title">A Letter Just For You ♡</div>
                {letter}
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open My Memory Scrapbook ♡"):
            st.session_state.show_scrapbook = True
            st.rerun()
        if st.button("Close Surprise", key="close_vintage_surprise"):
            st.session_state.surprise_open = False
            st.rerun()

# FEATURES
st.markdown("<div class='section-title'>The Little Details</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='section-subtitle'>THOUGHTFULLY CREATED. BEAUTIFULLY PERSONAL.</div>",
    unsafe_allow_html=True,
)
st.write("")

f1, f2, f3 = st.columns(3, gap="medium")

with f1:
    st.markdown("""
    <div class="feature">
        <div class="feature-icon">📜</div>
        <h3>The Memory Vault</h3>
        <p>A beautiful collection of photographs,
        favourite moments and special memories.</p>
    </div>
    """, unsafe_allow_html=True)

with f2:
    st.markdown("""
    <div class="feature">
        <div class="feature-icon">✉</div>
        <h3>Words from the Heart</h3>
        <p>A personal birthday letter created
        around their unique personality and story.</p>
    </div>
    """, unsafe_allow_html=True)

with f3:
    st.markdown("""
    <div class="feature">
        <div class="feature-icon">🎁</div>
        <h3>The Secret Reveal</h3>
        <p>A little surprise waiting to make
        their birthday even more memorable.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")
st.markdown("<div class='topline'></div>", unsafe_allow_html=True)
st.markdown(
    "<div class='footer'>MADE OF MEMORIES &nbsp; ♡ &nbsp; BIRTHDAYVERSE AI</div>",
    unsafe_allow_html=True,
)

# CUSTOM MEMORY SCRAPBOOK
if st.session_state.get("show_scrapbook", False):
    st.markdown("""
    <style>
    div[data-testid="stImage"] {
        background: #E8D9C3;
        padding: 12px;
        border: 1px solid #B99A72;
        box-shadow: 0 7px 18px rgba(76, 48, 29, 0.18);
        margin-bottom: 18px;
    }

    div[data-testid="stImage"] img {
        border: 5px solid #F8F0E5;
        border-radius: 2px;
    }

    div[data-testid="stFileUploader"] label {
        color: #674B35;
        font-family: Georgia, serif;
    }

    .scrapbook-heading {
        text-align: center;
        color: #62432F;
        font-family: Georgia, serif;
        font-size: 34px;
        font-style: italic;
    }

    .scrapbook-note {
        background: #E9DCC8;
        border: 1px solid #C6AD8E;
        padding: 18px;
        border-radius: 5px;
        color: #674B35;
        text-align: center;
        font-family: Georgia, serif;
        font-style: italic;
    }

    div[data-testid="stFileUploader"] {
        background: #F8F0E5;
        border: 1px dashed #A98763;
        border-radius: 12px;
        padding: 15px;
    }

    div[data-testid="stTextArea"] textarea,
    div[data-testid="stTextInput"] input {
        background: #FBF7F0;
        border: 1px solid #C6AD8E;
        color: #563B2D;
        font-family: Georgia, serif;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h2 style="text-align:center; color:#63452F; font-family:Georgia;">
    Create Your Own Memory Scrapbook ♡
    </h2>
    <p style="text-align:center; color:#987653;">
    Add your favourite pictures and write your own beautiful memories.
    </p>
    """, unsafe_allow_html=True)

    scrapbook_photos = st.file_uploader(
        "Upload Your Favourite Photos",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
        key="scrapbook_photos",
    )

    scrapbook_message = st.text_area(
        "Write Your Personal Birthday Message",
        placeholder="Write your own beautiful birthday wishes here...",
        height=150,
        key="scrapbook_message",
    )

    st.markdown("### Your Photo Captions")
    scrapbook_captions = []

    if scrapbook_photos:
        for i, photo in enumerate(scrapbook_photos):
            caption = st.text_input(
                f"Caption for Photo {i + 1}",
                placeholder="Write something special about this picture...",
                key=f"scrapbook_caption_{i}",
            )
            scrapbook_captions.append(caption)

    st.markdown("---")

    # SCRAPBOOK PREVIEW
    if scrapbook_photos:
        st.markdown("""
        <h2 style="text-align:center; color:#63452F; font-family:Georgia;">
        Your Beautiful Memories ♡
        </h2>
        """, unsafe_allow_html=True)

        for start in range(0, len(scrapbook_photos), 2):
            columns = st.columns(2)
            for offset, column in enumerate(columns):
                index = start + offset
                if index < len(scrapbook_photos):
                    with column:
                        st.image(scrapbook_photos[index], use_container_width=True)
                        if scrapbook_captions[index]:
                            st.markdown(
                                f"""
                                <p style="
                                    text-align:center;
                                    color:#70472D;
                                    font-family:Georgia,serif;
                                    font-style:italic;
                                    padding:10px;
                                ">{scrapbook_captions[index]}</p>
                                """,
                                unsafe_allow_html=True,
                            )

    if scrapbook_message.strip():
        st.markdown(
            f"""
            <div style="
                background:#F8EEDC;
                border:1px solid #C6A77E;
                padding:25px;
                border-radius:12px;
                color:#563B2D;
                font-family:Georgia,serif;
                line-height:2;
                white-space:pre-wrap;
            ">
            <h3 style="text-align:center;">A Message From The Heart ♡</h3>
            {scrapbook_message}
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")
    exp_col, rst_col = st.columns(2)

    with exp_col:
        b_name = st.session_state.get("birthday_data", {}).get("name", "Friend")
        lines = [f"Memory Scrapbook for {b_name}", ""]
        if scrapbook_photos:
            for idx, photo in enumerate(scrapbook_photos):
                cap = (
                    scrapbook_captions[idx]
                    if idx < len(scrapbook_captions) and scrapbook_captions[idx]
                    else "No caption"
                )
                lines.append(f"Photo {idx + 1} ({photo.name}): {cap}")
            lines.append("")
        if scrapbook_message.strip():
            lines.append("Message:")
            lines.append(scrapbook_message.strip())

        st.download_button(
            "💾 Download Scrapbook (.txt)",
            data="\n".join(lines),
            file_name="memory_scrapbook.txt",
            mime="text/plain",
            use_container_width=True,
        )

    with rst_col:
        if st.button("🔄 Reset / Create Another", use_container_width=True):
            for key in [
                "show_form",
                "form_submitted",
                "birthday_data",
                "birthday_photo",
                "surprise_open",
                "show_scrapbook",
            ]:
                st.session_state.pop(key, None)
            st.rerun()
