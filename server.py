from flask import Flask, render_template, request, jsonify
import requests
import io
import base64
import os
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, template_folder='templates')

HF_TOKEN = os.getenv("HF_TOKEN", "")

PLATFORM_INFO = {
    "youtube": {"label": "YouTube 1280 × 720", "w": 1280, "h": 720},
    "facebook": {"label": "Facebook 1200 × 630", "w": 1200, "h": 630},
    "instagram": {"label": "Instagram 1080 × 1080", "w": 1080, "h": 1080},
}

HF_MODELS = {
    "FLUX.1-schnell": "black-forest-labs/FLUX.1-schnell",
    "FLUX.1-dev": "black-forest-labs/FLUX.1-dev",
    "Stable Diffusion XL": "stabilityai/stable-diffusion-xl-base-1.0",
    "Dreamshaper XL": "Lykon/dreamshaper-xl-1-0",
}

HF_API_BASE = "https://router.huggingface.co/hf-inference/models/{model}"


def build_prompt(topic: str, platform: str, style: str) -> str:
    info = PLATFORM_INFO[platform]
    w, h = info["w"], info["h"]
    return (
        f"Professional {platform} thumbnail, {w}x{h} aspect ratio. "
        f"Topic: {topic}. "
        f"Style: {style}. "
        f"Bold eye-catching design, clear focal point, striking composition, "
        f"high quality, no watermarks, no text artifacts."
    )


def query_hf(prompt: str, model_id: str, platform: str) -> bytes:
    info = PLATFORM_INFO[platform]
    w, h = info["w"], info["h"]
    safe_w = min(w, 1024)
    safe_h = min(h, 1024)
    
    is_fast = "schnell" in model_id.lower()
    steps = 6 if is_fast else 30
    guidance = 2.0 if is_fast else 7.5
    
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    payload = {
        "inputs": prompt,
        "parameters": {
            "width": safe_w,
            "height": safe_h,
            "num_inference_steps": steps,
            "guidance_scale": guidance,
        },
        "options": {"wait_for_model": True},
    }
    
    url = HF_API_BASE.format(model=model_id)
    response = requests.post(url, headers=headers, json=payload, timeout=120)
    
    if response.status_code == 200:
        return response.content
    elif response.status_code == 401:
        raise ValueError("❌ Invalid HF token")
    elif response.status_code == 403:
        raise ValueError("❌ Accept model license on HuggingFace first")
    elif response.status_code == 503:
        raise ValueError("⏳ Model loading. Retry in 30 seconds")
    else:
        try:
            err = response.json().get("error", response.text[:200])
        except:
            err = response.text[:200]
        raise ValueError(f"❌ API Error: {err}")


def resize_image(img_bytes: bytes, w: int, h: int) -> bytes:
    img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    img = img.resize((w, h), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/models', methods=['GET'])
def get_models():
    return jsonify(list(HF_MODELS.keys()))


@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.json
        topic = data.get('topic', '').strip()
        platform = data.get('platform', 'youtube').lower()
        style = data.get('style', '').strip()
        model_name = data.get('model', 'FLUX.1-schnell')
        
        if not topic:
            return jsonify({"detail": "⚠ Please describe your topic"}), 400
        if platform not in PLATFORM_INFO:
            return jsonify({"detail": "❌ Invalid platform"}), 400
        if not style:
            return jsonify({"detail": "⚠ Please select a style"}), 400
        if model_name not in HF_MODELS:
            return jsonify({"detail": "❌ Invalid model"}), 400
        
        prompt = build_prompt(topic, platform, style)
        model_id = HF_MODELS[model_name]
        info = PLATFORM_INFO[platform]
        
        raw_bytes = query_hf(prompt, model_id, platform)
        png_bytes = resize_image(raw_bytes, info["w"], info["h"])
        
        img_b64 = base64.b64encode(png_bytes).decode('utf-8')
        
        return jsonify({
            "image_b64": img_b64,
            "label": info["label"],
            "revised_prompt": prompt,
        })
    
    except ValueError as ve:
        return jsonify({"detail": str(ve)}), 400
    except Exception as ex:
        return jsonify({"detail": f"❌ Error: {str(ex)}"}), 500


if __name__ == '__main__':
    from pathlib import Path
    Path('templates').mkdir(exist_ok=True)
    
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV', 'development') == 'development'
    
    app.run(host='0.0.0.0', port=port, debug=debug)
