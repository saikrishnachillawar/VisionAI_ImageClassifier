# ◈ VisionAI — AI Image Classification Tool

A production-ready Flask web application that classifies images into 1 000 real-world
categories using **MobileNetV2** pretrained on ImageNet.

---

## 📁 Project Structure

```
ai_image_classifier/
├── app.py                  ← Main Flask application
├── requirements.txt        ← Python dependencies
├── README.md
├── templates/
│   ├── index.html          ← Home / upload page
│   ├── result.html         ← Prediction results page
│   └── about.html          ← About / documentation page
├── static/
│   ├── css/
│   │   └── style.css       ← Custom dark-theme stylesheet
│   └── uploads/            ← Uploaded images saved here (auto-created)
└── model/                  ← (Optional) place a saved .h5 model here
```

---

## ⚙️ Prerequisites

- **Python 3.9 – 3.11** (TensorFlow requires this range)
- **pip** (comes with Python)
- An active internet connection on first run (downloads ~14 MB ImageNet weights)

> **Windows users**: run all commands in **PowerShell** or **CMD**.  
> **Mac/Linux users**: use **Terminal**.

---

## 🚀 Setup & Run

### 1. Clone / unzip the project

```bash
cd ai_image_classifier
```

### 2. Create a virtual environment (recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> First install may take 2–5 minutes (TensorFlow is ~400 MB).

### 4. Run the Flask app

```bash
python app.py
```

You should see:

```
[INFO] Loading MobileNetV2 model (ImageNet weights)...
[INFO] Model loaded successfully!
 * Running on http://0.0.0.0:5000
```

> On the **very first run** TensorFlow will download ~14 MB of ImageNet weights and
> cache them locally. Subsequent starts are instant.

### 5. Open in your browser

```
http://localhost:5000
```

---

## 🧠 How It Works

| Step | Detail |
|------|--------|
| Upload | User selects a JPG / PNG / WEBP image |
| Resize | PIL resizes the image to 224 × 224 px |
| Normalise | Pixel values scaled to [−1, 1] for MobileNetV2 |
| Inference | MobileNetV2 forward pass → 1 000-class softmax output |
| Decode | `decode_predictions` maps indices → ImageNet human labels |
| Display | Top-5 predictions with confidence bars shown on result page |

---

## 🌐 Routes

| URL | Method | Description |
|-----|--------|-------------|
| `/` | GET | Home page — upload form |
| `/predict` | POST | Runs classification, renders result |
| `/about` | GET | Explains the AI technique and tools |
| `/api/predict` | POST | JSON API endpoint (for programmatic use) |

### JSON API example

```bash
curl -X POST http://localhost:5000/api/predict \
     -F "file=@/path/to/dog.jpg"
```

Response:
```json
{
  "top_label": "Golden Retriever",
  "top_confidence": 94.7,
  "all_predictions": [
    {"label": "Golden Retriever", "confidence": 94.7},
    {"label": "Labrador Retriever", "confidence": 3.1},
    ...
  ]
}
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3, Flask 3 |
| AI Model | TensorFlow 2 / Keras — MobileNetV2 |
| Dataset | ImageNet (1 000 classes, 1.2 M training images) |
| Image I/O | Pillow (PIL) |
| Frontend | HTML5, CSS3, Bootstrap 5, Bootstrap Icons |
| Fonts | Syne + DM Sans (Google Fonts) |

---

## 🔧 Customisation

### Use a custom / fine-tuned model

Replace the model loading block in `app.py`:

```python
# Instead of:
model = MobileNetV2(weights="imagenet")

# Load your own Keras model:
model = tf.keras.models.load_model("model/my_custom_model.h5")
```

And update `predict_image()` to use your own label map and preprocessing.

### Change upload size limit

```python
app.config["MAX_CONTENT_LENGTH"] = 32 * 1024 * 1024  # 32 MB
```

---

## 📦 Deploying to Production

### Gunicorn (Linux / Mac)

```bash
pip install gunicorn
gunicorn -w 2 -b 0.0.0.0:8000 app:app
```

### Environment variables

```bash
export FLASK_ENV=production
export SECRET_KEY=your-random-secret-here
```

---

## ❓ Troubleshooting

| Problem | Fix |
|---------|-----|
| `ModuleNotFoundError: tensorflow` | Run `pip install tensorflow` inside your venv |
| Port 5000 already in use | Change `port=5000` to `port=5001` in `app.py` |
| Slow first startup | TensorFlow downloads ~14 MB weights — only happens once |
| "Invalid file type" error | Make sure you upload JPG, PNG, GIF, BMP, or WEBP |
| Mac M1/M2 TF issues | Use `pip install tensorflow-macos tensorflow-metal` instead |

---

## 📄 License

MIT — free to use, modify, and distribute.
