# 📖 AI Visual Novel Engine

An interactive **Choose Your Own Adventure** application built with **Streamlit**, powered by **Groq AI** for story generation, **Pollinations AI** for AI illustrations, and **gTTS** for text-to-speech narration.

---

## ✨ Features

- 📖 AI-generated interactive stories
- 🎨 AI-generated scene illustrations
- 🔊 Text-to-Speech narration
- 🎯 Dynamic branching story choices
- 🎭 Multiple story genres
- 🖌️ Multiple art styles
- 💾 Session state management
- ⚡ Fast AI inference with Groq
- 🛡️ Error handling with fallback mechanisms

---

# 📸 Screenshots

Create a folder named **`screenshots`** and add your project screenshots.

```
screenshots/
├── home.png
└── home2.png
```

| Home | Story Screen |
|------|--------------|
| ![Home](screenshots/home.png) | ![Story](screenshots/home2.png) |

---

# 🎥 Demo Video

▶️ **Watch Demo**

https://drive.google.com/file/d/1XrrBcnch-uGxSwT-EBfrZBgFrmLCQGdz/view?usp=sharing

---

# 📂 Project Structure

```text
visual_novel_engine/
│
├── app.py
├── config.py
├── groq_client.py
├── image_generator.py
├── json_parser.py
├── story_manager.py
├── tts_generator.py
├── ui_components.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── .env
│
└── screenshots/
    ├── home.png
    └── home2.png
```

---

# 🚀 Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/Ra-32/Ai-novel-Engine.git

cd Ai-novel-Engine
```

---

## 2️⃣ Create a Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Configure Environment Variables

Create a **`.env`** file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Get your Groq API Key here:

https://console.groq.com/keys

---

## 5️⃣ Run the Application

```bash
streamlit run app.py
```

Open your browser:

```
http://localhost:8501
```

---

# 🎮 How to Use

1. Select your preferred **Genre**
2. Choose an **Art Style**
3. Click **Start Story**
4. Read the generated story
5. View the AI-generated illustration
6. Listen to the narration
7. Choose one of the available actions
8. Continue your adventure

---

# 🧠 Technologies Used

### Frontend

- Streamlit

### AI

- Groq API
- Pollinations AI

### Audio

- gTTS

### Python Libraries

- requests
- Pillow
- python-dotenv

---

# ⚙️ Application Workflow

```text
User Input
     │
     ▼
Streamlit UI
     │
     ▼
Story Manager
     │
     ▼
Groq AI
     │
     ▼
Structured JSON
     │
     ├──────────────┐
     ▼              ▼
Image Generator   Text-to-Speech
     │              │
     └──────┬───────┘
            ▼
      Display Story
            │
            ▼
       User Choice
            │
            ▼
    Next Story Chapter
```

---

# 📚 Supported Genres

- Fantasy
- Science Fiction
- Mystery
- Horror
- Romance
- Cyberpunk
- Adventure

---

# 🎨 Supported Art Styles

- Cinematic
- Anime
- Watercolor
- Oil Painting
- Sketch
- Pixel Art

---

# 🐞 Troubleshooting

## API Key Not Found

Ensure your `.env` file exists and contains:

```env
GROQ_API_KEY=your_api_key
```

---

## Images Not Loading

Pollinations AI occasionally rate-limits requests.

The application automatically retries image generation.

---

## Audio Not Playing

- Enable browser audio.
- Check your speaker/headphone settings.
- Refresh the page.

---

## Module Not Found

Reinstall the dependencies:

```bash
pip install -r requirements.txt
```

---

# 📦 Requirements

- Python 3.9+
- Streamlit
- Groq API Key
- Internet Connection

---

# 🔧 Main Components

| File | Description |
|------|-------------|
| `app.py` | Main Streamlit application |
| `config.py` | Configuration settings |
| `groq_client.py` | Groq API integration |
| `story_manager.py` | Story generation logic |
| `image_generator.py` | Pollinations AI image generation |
| `tts_generator.py` | Text-to-Speech generation |
| `json_parser.py` | JSON response parsing |
| `ui_components.py` | Streamlit UI components |

---

# 🌟 Future Improvements

- 💾 Save & Load Stories
- 👤 User Authentication
- 🎭 Character Customization
- 🎵 Background Music
- 🌍 Multiplayer Story Mode
- 📱 Mobile Optimization
- 📄 Export Story to PDF
- 🎙️ Multiple Voice Options

---

# 🤝 Contributing

Contributions are always welcome!

### 1. Fork the repository

### 2. Create a feature branch

```bash
git checkout -b feature-name
```

### 3. Commit your changes

```bash
git commit -m "Add new feature"
```

### 4. Push your branch

```bash
git push origin feature-name
```

### 5. Open a Pull Request

---

# 📜 License

This project was developed for educational purposes as part of the **MirAI School of Technology Virtual Summer Internship**.

---

# 🙏 Acknowledgements

- Groq
- Pollinations AI
- Streamlit
- Pillow
- gTTS
- MirAI School of Technology

---

# 👨‍💻 Developer

**Rahul Kapade**

### GitHub

https://github.com/Ra-32

### LinkedIn

https://www.linkedin.com/in/rahul-kapade-1b5429385

---

# ⭐ Support

If you found this project helpful, please consider giving it a **⭐ Star** on GitHub.

It helps others discover the project and motivates further development.

---

<div align="center">

### ❤️ Built with Python, Streamlit, Groq AI, Pollinations AI & gTTS

**Happy Storytelling! 📖✨**

</div>
