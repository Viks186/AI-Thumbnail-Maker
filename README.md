# 🎨 AI Thumbnail Maker

Generate AI-powered thumbnails for **YouTube, Facebook & Instagram** using free **HuggingFace** models.

---

## 📋 Overview

Web application that generates optimized social media thumbnails using AI models (FLUX, SDXL) via HuggingFace Inference API. Built with Flask backend and modern HTML/CSS/JS frontend.

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Get HuggingFace Token (Free)
1. Sign up at [huggingface.co](https://huggingface.co)
2. Go to **Settings → Access Tokens**
3. Create new token with **Read** permission

### 3. Create `.env` File
```env
HF_TOKEN=hf_your_token_here
```

### 4. Run the Server
```bash
python server.py
```

Open **http://localhost:5000** in your browser.

---

## 📦 Tech Stack

- **Backend:** Flask 3.0.0+
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Image Processing:** Pillow 10.0.0+
- **API Client:** requests 2.31.0+
- **Python:** 3.8+

---

## 🎯 Features

- 3 Platforms: YouTube (1280×720), Facebook (1200×630), Instagram (1080×1080)
- 4 AI Models: FLUX.1-schnell, FLUX.1-dev, Stable Diffusion XL, Dreamshaper XL
- One-click PNG download
- Free (no paid plan required)

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Web interface |
| `/models` | GET | List available models |
| `/generate` | POST | Generate thumbnail |

**POST `/generate` Request:**
```json
{
  "topic": "Python tutorial",
  "platform": "youtube",
  "style": "Bold & Vibrant",
  "model": "black-forest-labs/FLUX.1-schnell"
}
```

---

## 🛡️ Troubleshooting

| Issue | Solution |
|---|---|
| Flask not found | Run `pip install -r requirements.txt` |
| Invalid token (401) | Check HuggingFace token in `.env` |
| Access denied (403) | Accept model license on HuggingFace |
| Model loading (503) | Wait 20-30s and retry |
| Port 5000 in use | Change port in `server.py` |

---

## 📁 Project Structure

```
├── server.py           ← Flask backend
├── templates/
│   └── index.html      ← Web interface
├── requirements.txt    ← Dependencies
├── .env               ← API token (create this)
└── README.md          ← This file
```

---

## 🔒 Security

- Store API token in `.env` (never commit to git)
- Add `.env` to `.gitignore`

---

**Start generating:** `python server.py` 🎨
cd "V:\AI Thumbnail maker"; .\.venv\Scripts\python.exe server.py

