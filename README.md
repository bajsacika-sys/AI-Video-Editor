# 🎬 AI Auto Video Editor — MVP

Minimal working prototype for a hackathon project.  
The app analyses face emotions in a video and applies an emotional visual style (joy / sad / angry / surprise).

## ✨ Features

- Upload short video with a face (up to 20–30 seconds)
- Simple emotion analysis with `fer`
- Visual emotional filters (warm / cold / red / contrast)
- Web UI based on Gradio
- Optional audio kept from the original clip

## 🗂 Project structure

```text
AI Auto video editor/
├── app.py            # main application (backend + UI)
├── requirements.txt  # dependencies
└── README.md
```

## 🚀 Local run

```bash
pip install -r requirements.txt
python app.py
```

Gradio will print a local URL and a public `gradio.live` URL.  
Use the public URL as a **demo link** for the hackathon form.

## 💡 Tech stack

- Python 3.10+
- Gradio
- OpenCV
- NumPy
- MoviePy
- FER (face emotion recognition)

## 🇷🇺 Кратко по‑русски

Это MVP проекта **AI Auto Video Editor** для хакатона.  
Пользователь загружает короткое видео с лицом, выбирает эмоциональный стиль, сервис возвращает переработанный ролик с применённым визуальным эффектом под выбранную эмоцию.
