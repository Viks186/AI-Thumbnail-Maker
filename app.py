import streamlit as st
import requests
import io
import os
from PIL import Image
from dotenv import load_dotenv

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN", "")

st.set_page_config(
  page_title="ThumbAI — AI Thumbnail Maker",
  layout="centered",
)

def load_css():
  css = """
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Outfit:wght@300;400;600;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet"/>
<style>
html, body, [class*="css"] { font-family: 'Outfit', sans-serif !important; }
.stApp { background: #030a0e !important; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 2rem; max-width: 860px; }
.logo-row { display:flex; align-items:center; justify-content:space-between; margin-bottom:8px; }
.logo-box { display:flex; align-items:center; gap:12px; }
.logo-icon { width:44px; height:44px; border-radius:12px; background:linear-gradient(135deg,#00e5cc,#b8ff3c); display:grid; place-items:center; font-size:22px; box-shadow:0 0 20px rgba(0,229,204,0.3); }
.logo-title { font-family:'Bebas Neue',sans-serif; font-size:1.9rem; letter-spacing:2px; color:#e8f4f0; }
.logo-title .ai { color:#00e5cc; text-shadow:0 0 16px #00e5cc; }
.header-tag { font-family:'Space Mono',monospace; font-size:0.68rem; color:#b8ff3c; border:1px solid rgba(184,255,60,0.3); border-radius:20px; padding:5px 12px; }
.hero { text-align:center; padding:48px 20px 32px; }
.hero-eye { font-family:'Space Mono',monospace; font-size:0.72rem; color:#00e5cc; letter-spacing:0.2em; text-transform:uppercase; margin-bottom:16px; }
.hero h2 { font-family:'Bebas Neue',sans-serif; font-size:clamp(2.6rem,7vw,4.8rem); line-height:0.95; letter-spacing:2px; margin-bottom:16px; }
.line1 { color:#e8f4f0; display:block; }
.line2 { display:block; background:linear-gradient(90deg,#00e5cc,#b8ff3c); -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text; }
.hero-sub { font-size:1rem; font-weight:300; color:#4a7a8a; max-width:400px; margin:0 auto; line-height:1.7; }
.hero-sub strong { color:#e8f4f0; }
.card { background:#07161d; border:1px solid #0e3347; border-radius:14px; padding:32px; position:relative; overflow:hidden; margin-bottom:20px; }
.card::before { content:''; position:absolute; top:0; left:0; right:0; height:1px; background:linear-gradient(90deg,transparent,#00e5cc,transparent); opacity:0.5; }
.sec-label { font-family:'Space Mono',monospace; font-size:0.65rem; color:#00e5cc; letter-spacing:0.18em; text-transform:uppercase; border-bottom:1px solid #0e3347; padding-bottom:8px; margin-bottom:16px; }
.plat-card { background:#030a0e; border:1.5px solid #0e3347; border-radius:12px; display:flex; flex-direction:column; align-items:center; gap:8px; padding:20px 12px; text-align:center; }
.plat-card.active { border-color:#00e5cc; background:rgba(0,229,204,0.06); box-shadow:0 0 24px rgba(0,229,204,0.15); }
.plat-icon { font-size:2rem; }
.plat-name { font-weight:700; font-size:0.95rem; color:#e8f4f0; }
.plat-card.active .plat-name { color:#00e5cc; }
.plat-size { font-family:'Space Mono',monospace; font-size:0.62rem; color:#4a7a8a; }
.stTextArea textarea, .stTextInput input { background:#030a0e !important; border:1.5px solid #0e3347 !important; border-radius:10px !important; color:#e8f4f0 !important; font-family:'Outfit',sans-serif !important; font-size:0.97rem !important; }
.stTextArea textarea:focus, .stTextInput input:focus { border-color:#00e5cc !important; box-shadow:0 0 10px rgba(0,229,204,0.2) !important; }
.stSelectbox > div > div { background:#030a0e !important; border:1.5px solid #0e3347 !important; color:#e8f4f0 !important; border-radius:10px !important; }
.stButton > button { width:100% !important; background:linear-gradient(135deg,#00e5cc,#00b89e) !important; color:#030a0e !important; font-family:'Bebas Neue',sans-serif !important; font-size:1.15rem !important; letter-spacing:2px !important; border:none !important; border-radius:12px !important; padding:16px !important; box-shadow:0 0 30px rgba(0,229,204,0.3) !important; }
.stButton > button:hover { box-shadow:0 0 50px rgba(0,229,204,0.5) !important; }
[data-testid="stDownloadButton"] > button { background:transparent !important; border:1.5px solid #00e5cc !important; color:#00e5cc !important; font-family:'Space Mono',monospace !important; font-size:0.8rem !important; letter-spacing:0.1em !important; border-radius:10px !important; padding:12px !important; box-shadow:none !important; }
.result-header { display:flex; align-items:center; gap:12px; margin-bottom:16px; }
.result-header h3 { font-family:'Bebas Neue',sans-serif; font-size:1.5rem; color:#e8f4f0; margin:0; }
.badge { font-family:'Space Mono',monospace; font-size:0.65rem; color:#030a0e; background:#00e5cc; border-radius:20px; padding:4px 12px; font-weight:700; }
.prompt-box { background:#0b2030; border:1px solid #0e3347; border-radius:10px; padding:14px 16px; font-size:0.82rem; color:#4a7a8a; line-height:1.7; margin-top:12px; }
.prompt-label { font-family:'Space Mono',monospace; font-size:0.6rem; color:#00e5cc; letter-spacing:0.12em; text-transform:uppercase; display:block; margin-bottom:6px; }
.err-box { background:rgba(255,107,107,0.1); border:1px solid rgba(255,107,107,0.4); border-radius:10px; padding:14px 16px; color:#ff6b6b; font-size:0.88rem; margin-top:10px; }
.divider { height:1px; background:linear-gradient(90deg,transparent,#0e3347,transparent); margin:20px 0; }
.footer { text-align:center; padding:24px 0 40px; font-family:'Space Mono',monospace; font-size:0.68rem; color:#4a7a8a; letter-spacing:0.12em; text-transform:uppercase; }
.footer .by { color:#00e5cc; text-shadow:0 0 10px rgba(0,229,204,0.5); font-weight:700; }
[data-testid="column"] { padding:4px !important; }
</style>
"""
  st.markdown(css, unsafe_allow_html=True)

load_css()

PLATFORM_INFO = {
  "YouTube":   {"icon": "▶️",  "size": "1280 × 720",  "w": 1280, "h": 720},
  "Facebook":  {"icon": "📘",  "size": "1200 × 630",  "w": 1200, "h": 630},
  "Instagram": {"icon": "📸",  "size": "1080 × 1080", "w": 1080, "h": 1080},
}

STYLES = {
  "🔥 Bold & Vibrant":   "eye-catching, bold text overlay, vibrant colors, high contrast, professional thumbnail",
  "⚪ Clean & Minimal":  "minimalist, clean composition, modern design, white space, simple typography",
  "🌑 Dark Cinematic":   "dark cinematic look, dramatic lighting, moody atmosphere, film-quality",
  "🎉 Fun & Playful":    "playful illustration style, bright cheerful colors, cartoon-like, energetic",
  "✨ Luxury & Premium": "luxury aesthetic, elegant composition, gold accents, premium feel, sophisticated",
  "🕹 Retro / Neon":     "retro 80s aesthetic, neon colors, synthwave vibe, glowing outlines",
}

HF_MODELS = {
  "FLUX.1-schnell  ⚡ Fast":              "black-forest-labs/FLUX.1-schnell",
  "FLUX.1-dev  ✨ High Quality":           "black-forest-labs/FLUX.1-dev",
  "Stable Diffusion XL  🎯 Balanced":     "stabilityai/stable-diffusion-xl-base-1.0",
  "Dreamshaper XL v1  🎨 Artistic":       "Lykon/dreamshaper-xl-1-0",
  "Dreamshaper XL v2 Turbo  🚀 Faster":  "Lykon/dreamshaper-xl-v2-turbo",
  "Dreamshaper XL Lightning  ⚡ Fastest": "Lykon/dreamshaper-xl-lightning",
}

HF_API_BASE = "https://router.huggingface.co/hf-inference/models/{model}"

def build_prompt(topic: str, platform: str, style_desc: str) -> str:
  info = PLATFORM_INFO[platform]
  return (
    f"Professional {platform} thumbnail, {info['w']}x{info['h']} aspect ratio. "
    f"Topic: {topic}. Style: {style_desc}. "
    f"Bold eye-catching design, clear focal point, striking composition, "
    f"high quality, no watermarks, no text artifacts."
  )

def query_hf(prompt: str, model_id: str, hf_token: str, w: int, h: int) -> bytes:
  headers = {"Authorization": f"Bearer {hf_token}"}
  safe_w  = min(w, 1024)
  safe_h  = min(h, 1024)

  is_turbo = any(x in model_id.lower() for x in ["turbo", "lightning", "schnell"])
  steps    = 6   if is_turbo else 30
  guidance = 2.0 if is_turbo else 7.5

  payload = {
    "inputs": prompt,
    "parameters": {
      "width": safe_w, "height": safe_h,
      "num_inference_steps": steps,
      "guidance_scale": guidance,
    },
    "options": {"wait_for_model": True},
  }

  response = requests.post(
    HF_API_BASE.format(model=model_id),
    headers=headers, json=payload, timeout=120
  )

  if response.status_code == 200:
    return response.content
  elif response.status_code == 401:
    raise ValueError("❌ Invalid Hugging Face token. Update HF_TOKEN in your .env file.")
  elif response.status_code == 403:
    raise ValueError("❌ Access denied. Accept the model license on Hugging Face first.")
  elif response.status_code == 503:
    raise ValueError("⏳ Model is loading. Wait ~30 seconds and try again.")
  else:
    try:
      err = response.json().get("error", response.text[:300])
    except Exception:
      err = response.text[:300]
    raise ValueError(f"❌ HF API Error {response.status_code}: {err}")

def resize_to_platform(img_bytes: bytes, w: int, h: int) -> bytes:
  img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
  img = img.resize((w, h), Image.LANCZOS)
  buf = io.BytesIO()
  img.save(buf, format="PNG", optimize=True)
  return buf.getvalue()

if "platform" not in st.session_state:
  st.session_state.platform = "YouTube"
if "result" not in st.session_state:
  st.session_state.result = None

if not HF_TOKEN:
  st.error("⚠ HF_TOKEN not set. Add it to your .env file:  HF_TOKEN=hf_your_token_here")
  st.stop()

st.markdown("""
<div class="logo-row">
  <div class="logo-box">
  <div class="logo-icon">🎨</div>
  <div class="logo-title">THUMB<span class="ai">AI</span></div>
  </div>
  <span class="header-tag">✦ AI IMAGE GENERATOR</span>
</div>""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="hero-eye">✦ Next-Gen Thumbnail Studio</div>
  <h2>
  <span class="line1">CREATE THUMBNAILS</span>
  <span class="line2">THAT STOP THE SCROLL</span>
  </h2>
  <p class="hero-sub">
  Perfect sizes for <strong>YouTube, Facebook &amp; Instagram</strong>
  — no design skills needed.
  </p>
</div>""", unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)

st.markdown('<div class="sec-label">01 / Choose Platform</div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
for col, plat in zip([c1, c2, c3], PLATFORM_INFO.keys()):
  info       = PLATFORM_INFO[plat]
  active_cls = "active" if st.session_state.platform == plat else ""
  with col:
    st.markdown(f"""
    <div class="plat-card {active_cls}">
      <span class="plat-icon">{info['icon']}</span>
      <span class="plat-name">{plat}</span>
      <span class="plat-size">{info['size']}</span>
    </div>""", unsafe_allow_html=True)
    if st.button(f"Select {plat}", key=f"plat_{plat}", use_container_width=True):
      st.session_state.platform = plat
      st.rerun()

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

st.markdown('<div class="sec-label">02 / Describe Your Content</div>', unsafe_allow_html=True)
topic = st.text_area(
  "Topic",
  placeholder="e.g. Top 10 Python tips for beginners, Summer workout routine, Healthy meal prep...",
  height=100,
  label_visibility="collapsed",
)
style_label = st.selectbox("Visual Style", list(STYLES.keys()), label_visibility="collapsed")

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

st.markdown('<div class="sec-label">03 / AI Model</div>', unsafe_allow_html=True)
model_label = st.selectbox(
  "Model",
  list(HF_MODELS.keys()),
  label_visibility="collapsed",
)

generate_clicked = st.button("✦ GENERATE THUMBNAIL", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

error_msg = None

if generate_clicked:
  if not topic.strip():
    error_msg = "⚠ Please describe your video or post topic."
  else:
    platform = st.session_state.platform
    info     = PLATFORM_INFO[platform]
    model_id = HF_MODELS[model_label]
    prompt   = build_prompt(topic.strip(), platform, STYLES[style_label])
    name     = model_label.split("  ")[0]

    with st.spinner(f"🎨 Generating with {name}… (~15–40 sec)"):
      try:
        raw_bytes = query_hf(prompt, model_id, HF_TOKEN, info["w"], info["h"])
        png_bytes = resize_to_platform(raw_bytes, info["w"], info["h"])
        st.session_state.result = {
          "png_bytes": png_bytes,
          "prompt":    prompt,
          "platform":  platform,
          "label":     f"{platform}  {info['size']}",
          "model":     name,
        }
      except ValueError as ve:
        error_msg = str(ve)
      except requests.exceptions.Timeout:
        error_msg = "⏳ Request timed out. Please try again in 30 seconds."
      except Exception as ex:
        error_msg = f"❌ Unexpected error: {ex}"

if error_msg:
  st.markdown(f'<div class="err-box">{error_msg}</div>', unsafe_allow_html=True)

if st.session_state.result:
  r = st.session_state.result

  st.markdown(f"""
  <div class="result-header">
    <h3>✦ Your Thumbnail</h3>
    <span class="badge">{r['label']}</span>
  </div>""", unsafe_allow_html=True)

  st.markdown('<div class="card">', unsafe_allow_html=True)
  st.image(r["png_bytes"], use_container_width=True)
  st.download_button(
    label="⬇  Download PNG",
    data=r["png_bytes"],
    file_name=f"thumbnail-{r['platform'].lower()}.png",
    mime="image/png",
    use_container_width=True,
  )
  st.markdown(f"""
  <div class="prompt-box">
    <span class="prompt-label">✦ Prompt sent to {r['model']}</span>
    {r['prompt']}
  </div>""", unsafe_allow_html=True)
  st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div class="footer">
  Designed by <span class="by">Vikram</span> &nbsp;✦&nbsp; © 2026
</div>""", unsafe_allow_html=True)
