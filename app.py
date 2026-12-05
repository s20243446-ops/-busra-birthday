
import streamlit as st

st.set_page_config(
    page_title="BÜŞRA.exe | Birthday",
    page_icon="🎂",
    layout="centered"
)

if "surprise" not in st.session_state:
    st.session_state.surprise = False

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;800&family=Poppins:wght@400;600;700&display=swap');

.stApp {
    background: radial-gradient(circle at top, #292929, #090909 55%, #000);
    color: white;
}

.block-container {
    max-width: 760px;
    padding-top: 3rem;
}

.neon {
    font-family: 'Orbitron', sans-serif;
    text-align: center;
    color: white;
    text-shadow: 0 0 10px white, 0 0 25px #999;
}

.subtitle {
    text-align: center;
    color: #ccc;
    letter-spacing: 4px;
    font-family: 'Orbitron', sans-serif;
    font-size: 12px;
}

.panel {
    background: #111;
    border: 1px solid #aaa;
    box-shadow: 0 0 20px #ffffff22;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    margin: 22px 0;
}

.terminal {
    background: #050505;
    border: 1px solid white;
    border-radius: 12px;
    padding: 20px;
    color: #eee;
    font-family: monospace;
    line-height: 2;
    font-size: 13px;
    box-shadow: 0 0 18px #ffffff33;
}

.cake {
    font-size: 75px;
    text-align: center;
    animation: bounce 2s infinite;
    filter: grayscale(1);
}

.signature {
    color: white;
    font-size: 17px;
    font-weight: bold;
    text-shadow: 0 0 12px white;
}

.stButton > button {
    background: white;
    color: black;
    border: 1px solid white;
    border-radius: 12px;
    font-weight: bold;
    width: 100%;
    padding: 14px;
    transition: .3s;
}

.stButton > button:hover {
    background: black;
    color: white;
    border: 1px solid white;
    box-shadow: 0 0 25px white;
}

.footer {
    text-align: center;
    color: #888;
    font-size: 11px;
    letter-spacing: 2px;
}

@keyframes bounce {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-12px); }
}

@media (max-width: 500px) {
    .neon { font-size: 27px; }
    .panel { padding: 17px; }
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 class="neon">BÜŞRA.exe</h1>
<p class="subtitle">BIRTHDAY SPECIAL EDITION</p>
""", unsafe_allow_html=True)

st.markdown("""
<div class="terminal">
> Initializing birthday system...<br>
> Loading happiness.exe...<br>
> Searching for special person...<br>
> PERSON FOUND: BÜŞRA<br>
> Happiness level: INFINITY<br>
> Birthday mode: ACTIVATED ✓
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("""
<h1 class="neon">HAPPY BIRTHDAY</h1>
<h2 class="subtitle">BÜŞRA 🎂</h2>
<div class="cake">🎂</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="panel">
<h2 class="neon">SYSTEM NOTIFICATION</h2>
<p>Bugün çok özel bir gün tespit edildi!</p>
<h3>KULLANICI: BÜŞRA</h3>
<p>Mutluluk seviyesi: ∞</p>
<p>Gülümseme modu: AKTİF</p>
<p>Üzüntü: 404 NOT FOUND</p>
<p>Güzel anılar yükleniyor...</p>
</div>
""", unsafe_allow_html=True)

if st.button("GİZLİ SÜRPRİZİ AÇ"):
    st.session_state.surprise = True

if st.session_state.surprise:
    st.markdown("""
    <div class="panel">
        <h1 class="neon">SURPRISE!</h1>
        <div class="cake">🎂</div>
        <h2 class="neon">İYİ Kİ DOĞDUN BÜŞRA!</h2>
        <p>
        Yeni yaşında bütün hayallerinin gerçekleşmesini,
        mutluluk ve başarı dolu günler yaşamanı diliyorum.
        </p>
        <p>
        Hayatın boyunca yüzünden gülümseme,
        kalbinden mutluluk eksik olmasın.
        </p>
        <h2 class="neon">404: ÜZÜNTÜ BULUNAMADI</h2>
        <p class="signature">
        İyi ki varsın hayatımın anlamı 🫰🏻🎀
        </p>
        <h3>♡ ♡ ♡</h3>
    </div>
    """, unsafe_allow_html=True)

    st.snow()

st.markdown("""
<br><br>
<div class="footer">
MADE WITH PYTHON ♥ JUST FOR BÜŞRA
<br>
BÜŞRA.exe | VERSION 1.0
</div>
""", unsafe_allow_html=True)
  
