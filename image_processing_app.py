
import streamlit as st
import cv2
import numpy as np
import matplotlib.pyplot as plt
import io
from PIL import Image

st.set_page_config(
    page_title="Image Processing Studio",
    page_icon="✨",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;600;700;800&display=swap');

.stApp {
 background:
 radial-gradient(circle at 8% 5%,rgba(122,76,255,.20),transparent 27%),
 radial-gradient(circle at 92% 12%,rgba(27,190,255,.15),transparent 30%),
 linear-gradient(135deg,#070a14,#10162b 55%,#080d1b);
 color:#f4f7ff;
}

html,body,[class*="css"] {
 font-family:'DM Sans',sans-serif;
}

.block-container {
 max-width:1420px;
 padding:1.6rem 2.4rem 3rem;
}

[data-testid="stSidebar"] {
 background:linear-gradient(180deg,#131b32,#0b1121);
}

.hero {
 padding:38px 42px;
 border-radius:26px;
 background:linear-gradient(115deg,rgba(124,91,220,.27),rgba(24,112,143,.19),rgba(18,27,49,.96));
 border:1px solid rgba(183,160,255,.42);
 box-shadow:0 22px 65px rgba(0,0,0,.34);
 animation:enter .8s ease,glow 4s ease-in-out infinite alternate;
}

.hero h1 {
 font-size:clamp(2rem,4vw,3.3rem);
 font-weight:900;
 background:linear-gradient(95deg,#fff,#d9ccff,#8beafa,#c8ffe9);
 background-size:220% auto;
 -webkit-background-clip:text;
 -webkit-text-fill-color:transparent;
 animation:shine 6s linear infinite;
}

.hero p {color:#c1cce5;}

.eyebrow {
 color:#d8ceff;
 font-size:.75rem;
 letter-spacing:.2em;
 font-weight:800;
}

.section {
 font-size:1.05rem;
 font-weight:800;
 margin:32px 0 14px;
 color:#f1f4ff;
}

.section:before {
 content:"";
 display:inline-block;
 width:4px;
 height:20px;
 margin-right:11px;
 border-radius:8px;
 background:linear-gradient(#a78bfa,#42d9ff);
 vertical-align:middle;
}

.card,.metric {
 padding:18px;
 border:1px solid rgba(159,178,215,.22);
 border-radius:17px;
 background:linear-gradient(145deg,rgba(25,35,61,.91),rgba(14,23,42,.88));
 box-shadow:0 14px 34px rgba(0,0,0,.20);
 animation:enter .55s ease;
}

.metric {
 transition:.25s ease;
}

.metric:hover {
 transform:translateY(-4px);
 border-color:#67e8f9;
}

.metric small {
 color:#aebfda;
 font-weight:800;
 letter-spacing:.08em;
}

.metric strong {
 display:block;
 color:white;
 font-size:1.12rem;
 margin-top:5px;
}

.stButton>button,.stDownloadButton>button {
 min-height:44px;
 border-radius:12px;
 color:#081322!important;
 background:linear-gradient(105deg,#c4b5fd,#8be6f3,#9cebd0)!important;
 border:1px solid rgba(219,245,255,.65)!important;
 font-weight:800!important;
 transition:.25s ease;
}

.stButton>button:hover,.stDownloadButton>button:hover {
 transform:translateY(-2px);
 filter:brightness(1.08);
}

[data-testid="stFileUploader"] section {
 border:1.5px dashed rgba(139,220,238,.55);
 border-radius:18px;
 background:rgba(91,73,165,.10);
 padding:24px;
}

[data-testid="stImage"] img {
 border-radius:14px;
 border:1px solid rgba(148,163,184,.2);
}

div[data-baseweb="tab-list"] {
 gap:8px;
 padding:7px;
 background:rgba(11,17,32,.9);
 border-radius:15px;
}

button[data-baseweb="tab"] {
 padding:11px 18px;
 border-radius:10px!important;
 color:#c5d1e8!important;
 font-weight:700;
}

button[data-baseweb="tab"][aria-selected="true"] {
 color:white!important;
 background:linear-gradient(120deg,rgba(167,139,250,.30),rgba(103,232,249,.14));
}

.footer {
 text-align:center;
 color:#9eacc7;
 font-size:.76rem;
 letter-spacing:.08em;
 border-top:1px solid rgba(159,178,215,.18);
 margin-top:40px;
 padding:22px 0;
}

@keyframes enter {
 from {opacity:0;transform:translateY(14px)}
 to {opacity:1;transform:translateY(0)}
}

@keyframes shine {
 to {background-position:220% center}
}

@keyframes glow {
 from {box-shadow:0 18px 55px rgba(0,0,0,.25)}
 to {box-shadow:0 18px 55px rgba(0,0,0,.25),0 0 25px rgba(66,217,255,.12)}
}


/* SIDEBAR TEXT COLOR FIX */
[data-testid="stSidebar"] {
    color: #E8EEFF !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4,
[data-testid="stSidebar"] strong,
[data-testid="stSidebar"] b {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .stMarkdown,
[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] .stMarkdown li,
[data-testid="stSidebar"] .stCaption,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #D8CCFF !important;
}

[data-testid="stSidebar"] .stMarkdown p {
    line-height: 1.7;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(203, 213, 225, 0.38) !important;
}

[data-testid="stSidebar"] .stMarkdown p:hover,
[data-testid="stSidebar"] .stMarkdown li:hover {
    color: #67E8F9 !important;
    transition: color .2s ease;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #CBD5E1 !important;
}

</style>
""", unsafe_allow_html=True)


# IMAGE FUNCTIONS

def bgr_to_rgb(img):
    if img.ndim == 3:
        return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return img


def png_bytes(img):
    pil = Image.fromarray(bgr_to_rgb(img))
    buff = io.BytesIO()
    pil.save(buff, format="PNG")
    return buff.getvalue()


def pencil_sketch(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    inverted = 255 - gray
    blur = cv2.GaussianBlur(inverted, (21, 21), 0)
    return cv2.divide(gray, 255 - blur, scale=256)


def make_histogram(img, mode="All channels"):
    fig, ax = plt.subplots(figsize=(9, 3.3))
    fig.patch.set_facecolor("#11182b")
    ax.set_facecolor("#11182b")

    if img.ndim == 2:
        ax.hist(img.ravel(), bins=256, range=(0,256),
                color="#9b7bff", alpha=.9)

    elif mode == "Luminance":
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        ax.hist(gray.ravel(), bins=256, range=(0,256),
                color="#9b7bff")

    else:
        colors = [
            (0, "#42d9ff", "Blue"),
            (1, "#39d6a5", "Green"),
            (2, "#ff6b9d", "Red")
        ]

        for i, color, label in colors:
            hist = cv2.calcHist([img], [i], None, [256], [0,256])
            ax.plot(hist, color=color, linewidth=1.5, label=label)

        leg = ax.legend(facecolor="#18213a", edgecolor="#35415e")
        for t in leg.get_texts():
            t.set_color("#eef2ff")

    ax.set_title("Pixel intensity distribution", color="#eef2ff")
    ax.set_xlabel("Pixel intensity", color="#aab6d1")
    ax.set_ylabel("Pixel count", color="#aab6d1")
    ax.tick_params(colors="#aab6d1")

    for spine in ax.spines.values():
        spine.set_color("#35415e")

    ax.grid(alpha=.12, color="white")
    ax.set_xlim(0,255)
    fig.tight_layout()
    return fig

# ================= HEADER =================

st.markdown("""
<div class="hero">
 <div class="eyebrow">CREATIVE WORKSPACE · PRO</div>
 <h1>Image Processing Studio</h1>
 <p>
 Professional image enhancement, restoration,
 creative effects and visual analytics —
 powered by Python, OpenCV and Streamlit.
 </p>
</div>
""", unsafe_allow_html=True)


# ================= SIDEBAR =================

with st.sidebar:

    st.markdown("## ✦ Image Processing Studio")

    st.markdown("### CREATIVE WORKSPACE · PRO")

    st.markdown("---")

    st.markdown("**YOUR TOOLKIT**")

    st.markdown("""
    🪄 Enhancement & restoration

    🧽 Noise reduction

    🎨 Creative image effects

    📊 Histogram analytics

    📐 Transform & resize
    """)

    st.markdown("---")

    st.markdown("**QUICK TIP**")

    st.caption(
        "Use CLAHE to improve image contrast. "
        "Median filtering helps reduce salt-and-pepper noise."
    )

    st.markdown("---")

    st.caption("STUDIO EDITION · v3.1")
    st.caption("Python · OpenCV · Streamlit")


# ================= IMAGE UPLOAD =================

st.markdown(
    '<div class="section">01 / Upload image</div>',
    unsafe_allow_html=True
)

uploaded = st.file_uploader(
    "Choose or drop an image",
    type=["png", "jpg", "jpeg"]
)


if uploaded:

    pil = Image.open(uploaded).convert("RGB")

    original = cv2.cvtColor(
        np.array(pil),
        cv2.COLOR_RGB2BGR
    )

    processed = original.copy()

    h, w = original.shape[:2]

    file_kb = len(uploaded.getvalue()) / 1024


    # ================= IMAGE INFORMATION =================

    a, b, c, d = st.columns(4)

    information = [
        (a, "DIMENSIONS", f"{w} × {h} px"),
        (b, "FILE SIZE", f"{file_kb:.1f} KB"),
        (c, "FORMAT", uploaded.type.split("/")[-1].upper()),
        (d, "CHANNELS", "RGB · 3")
    ]

    for col, label, value in information:

        with col:

            st.markdown(
                f"""
                <div class="metric">
                    <small>{label}</small>
                    <strong>{value}</strong>
                </div>
                """,
                unsafe_allow_html=True
            )


    # ================= PROCESSING CONTROLS =================

    st.markdown(
        '<div class="section">02 / Processing controls</div>',
        unsafe_allow_html=True
    )

    tab1, tab2, tab3 = st.tabs([
        "✨ Enhance & Restore",
        "🎨 Creative Effects",
        "📐 Transform"
    ])


    # ================= TAB 1 =================

    with tab1:

        technique = st.selectbox(
            "Choose image technique",
            [
                "Original image",
                "Grayscale",
                "CLAHE enhancement",
                "Histogram equalization",
                "Brightness & contrast",
                "Median noise removal",
                "Gaussian noise removal",
                "Image restoration",
                "Sharpening",
                "Adaptive threshold"
            ]
        )


        if technique == "Grayscale":

            processed = cv2.cvtColor(
                original,
                cv2.COLOR_BGR2GRAY
            )


        elif technique == "CLAHE enhancement":

            lab = cv2.cvtColor(
                original,
                cv2.COLOR_BGR2LAB
            )

            l, a1, b1 = cv2.split(lab)

            clahe = cv2.createCLAHE(
                clipLimit=2.0,
                tileGridSize=(8, 8)
            )

            l = clahe.apply(l)

            processed = cv2.cvtColor(
                cv2.merge((l, a1, b1)),
                cv2.COLOR_LAB2BGR
            )


        elif technique == "Histogram equalization":

            ycrcb = cv2.cvtColor(
                original,
                cv2.COLOR_BGR2YCrCb
            )

            y, cr, cb = cv2.split(ycrcb)

            y = cv2.equalizeHist(y)

            processed = cv2.cvtColor(
                cv2.merge((y, cr, cb)),
                cv2.COLOR_YCrCb2BGR
            )


        elif technique == "Brightness & contrast":

            x, y = st.columns(2)

            with x:

                bright = st.slider(
                    "Brightness",
                    -100, 100, 0
                )

            with y:

                contrast = st.slider(
                    "Contrast",
                    0.5, 3.0, 1.0, 0.1
                )

            processed = cv2.convertScaleAbs(
                original,
                alpha=contrast,
                beta=bright
            )


        elif technique == "Median noise removal":

            k = st.select_slider(
                "Kernel size",
                [3, 5, 7, 9],
                value=5
            )

            processed = cv2.medianBlur(
                original, k
            )


        elif technique == "Gaussian noise removal":

            k = st.select_slider(
                "Kernel size",
                [3, 5, 7, 9],
                value=5
            )

            processed = cv2.GaussianBlur(
                original,
                (k, k),
                0
            )


        elif technique == "Image restoration":

            clean = cv2.medianBlur(
                original, 3
            )

            kernel = np.array([
                [0, -1, 0],
                [-1, 5, -1],
                [0, -1, 0]
            ])

            processed = cv2.filter2D(
                clean, -1, kernel
            )


        elif technique == "Sharpening":

            amount = st.slider(
                "Sharpening strength",
                1.0, 3.0, 1.5, 0.1
            )

            soft = cv2.GaussianBlur(
                original,
                (0, 0),
                2
            )

            processed = cv2.addWeighted(
                original,
                amount,
                soft,
                1 - amount,
                0
            )


        elif technique == "Adaptive threshold":

            gray = cv2.cvtColor(
                original,
                cv2.COLOR_BGR2GRAY
            )

            block = st.select_slider(
                "Block size",
                [11, 15, 21, 31, 41],
                value=15
            )

            processed = cv2.adaptiveThreshold(
                gray,
                255,
                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY,
                block,
                2
            )


    # ================= TAB 2 =================

    with tab2:

        effect = st.selectbox(
            "Choose creative effect",
            [
                "No creative effect",
                "Pencil sketch",
                "Black & white threshold"
            ]
        )


        if effect == "Pencil sketch":

            processed = pencil_sketch(original)


        elif effect == "Black & white threshold":

            threshold = st.slider(
                "Threshold level",
                0, 255, 127
            )

            gray = cv2.cvtColor(
                original,
                cv2.COLOR_BGR2GRAY
            )

            _, processed = cv2.threshold(
                gray,
                threshold,
                255,
                cv2.THRESH_BINARY
            )


    # ================= TAB 3 =================

    with tab3:

        transform = st.selectbox(
            "Choose transformation",
            [
                "No transformation",
                "Rotate 90° clockwise",
                "Rotate 90° counter-clockwise",
                "Rotate 180°",
                "Flip horizontal",
                "Flip vertical",
                "Resize image"
            ]
        )


        if transform == "Rotate 90° clockwise":

            processed = cv2.rotate(
                original,
                cv2.ROTATE_90_CLOCKWISE
            )


        elif transform == "Rotate 90° counter-clockwise":

            processed = cv2.rotate(
                original,
                cv2.ROTATE_90_COUNTERCLOCKWISE
            )


        elif transform == "Rotate 180°":

            processed = cv2.rotate(
                original,
                cv2.ROTATE_180
            )


        elif transform == "Flip horizontal":

            processed = cv2.flip(
                original, 1
            )


        elif transform == "Flip vertical":

            processed = cv2.flip(
                original, 0
            )


        elif transform == "Resize image":

            scale = st.slider(
                "Resize percentage",
                10, 200, 100, 10
            )

            processed = cv2.resize(
                original,
                None,
                fx=scale / 100,
                fy=scale / 100,
                interpolation=(
                    cv2.INTER_AREA
                    if scale < 100
                    else cv2.INTER_CUBIC
                )
            )

    # ================= BEFORE & AFTER PREVIEW =================

    st.markdown(
        '<div class="section">03 / Before & after preview</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2, gap="large")

    with left:

        st.markdown(
            '<div class="card">01 · ORIGINAL IMAGE</div>',
            unsafe_allow_html=True
        )

        st.image(
            cv2.cvtColor(original, cv2.COLOR_BGR2RGB),
            use_container_width=True
        )

    with right:

        st.markdown(
            '<div class="card">02 · PROCESSED IMAGE</div>',
            unsafe_allow_html=True
        )

        st.image(
            bgr_to_rgb(processed),
            use_container_width=True
        )


    # ================= IMAGE HISTOGRAM =================

    st.markdown(
        '<div class="section">04 / Image analytics</div>',
        unsafe_allow_html=True
    )

    hist_mode = st.radio(
        "Histogram view",
        ["All channels", "Luminance"],
        horizontal=True
    )

    fig = make_histogram(
        processed,
        hist_mode
    )

    st.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)


    # ================= IMAGE STATISTICS =================

    if processed.ndim == 2:

        gray_for_stats = processed

    else:

        gray_for_stats = cv2.cvtColor(
            processed,
            cv2.COLOR_BGR2GRAY
        )

    mean_value = float(
        np.mean(gray_for_stats)
    )

    std_value = float(
        np.std(gray_for_stats)
    )

    q1, q2, q3 = st.columns(3)

    statistics = [
        (q1, "MEAN INTENSITY", f"{mean_value:.2f}"),
        (q2, "CONTRAST (STD DEV)", f"{std_value:.2f}"),
        (
            q3,
            "OUTPUT SIZE",
            f"{processed.shape[1]} × {processed.shape[0]} px"
        )
    ]

    for col, title, value in statistics:

        with col:

            st.markdown(
                f"""
                <div class="metric">
                    <small>{title}</small>
                    <strong>{value}</strong>
                </div>
                """,
                unsafe_allow_html=True
            )


    # ================= DOWNLOAD IMAGE =================

    st.markdown(
        '<div class="section">05 / Export result</div>',
        unsafe_allow_html=True
    )

    st.download_button(
        "⬇️ Download processed image (PNG)",
        data=png_bytes(processed),
        file_name="image_processing_studio_result.png",
        mime="image/png",
        use_container_width=True
    )


else:

    st.markdown("""
    <div class="card">
      <h3>✨ Welcome to your creative workspace</h3>

      <p>
      Upload an image to explore enhancement,
      restoration, creative effects, transformations
      and histogram analytics.
      </p>

      <p style="color:#9b7bff;font-weight:800">
      JPG · JPEG · PNG SUPPORTED
      </p>
    </div>
    """, unsafe_allow_html=True)


# ================= FOOTER =================

st.markdown("""
<div class="footer">
IMAGE PROCESSING STUDIO
<br>
IMAGE PROCESSING & VISUAL ANALYTICS
<br>
PYTHON + OPENCV + STREAMLIT
</div>
""", unsafe_allow_html=True)
