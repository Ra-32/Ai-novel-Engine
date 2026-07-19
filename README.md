# 📖 AI Visual Novel Engine

An interactive **Choose Your Own Adventure** application built with **Streamlit**, powered by **Groq AI** for story generation, **Pollinations AI** for image generation, and **gTTS** for text-to-speech narration.

---

## ✨ Features

- 📖 AI-generated interactive stories
- 🎨 AI-generated scene illustrations
- 🔊 Text-to-Speech narration
- 🎯 Dynamic branching choices
- 🎭 Multiple story genres
- 🖌️ Multiple art styles
- 💾 Session state management
- ⚡ Fast inference using Groq
- 🛡️ Error handling and fallback mechanisms

---

# 📸 Screenshots

Create a folder named **screenshots** and place your screenshots there.
```
screenshots/home.png
screenshots/home2.png


---

# 🎥 Demo Video



**Demo:**
https://drive.google.com/file/d/1XrrBcnch-uGxSwT-EBfrZBgFrmLCQGdz/view?usp=sharing

---

# 📂 Project Structure

```
visual_novel_engine/
│
├── app.py
├── config.py
├── groq_client.py
├── json_parser.py
├── image_generator.py
├── story_manager.py
├── tts_generator.py
├── ui_components.py
│
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
└── screenshots/
    ├── home.png
        home2.png
```

---

# 🚀 Installation

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/visual_novel_engine.git

cd visual_novel_engine
```

---

## 2. Create Virtual Environment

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

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create `.env`

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Get your API key from:

https://console.groq.com/keys

---

## 5. Run the Application

```bash
streamlit run app.py
```

Open:

```
http://localhost:8501
```

---

# 🎮 How to Use

1. Select your preferred **Genre**
2. Select an **Art Style**
3. Click **Start Story**
4. Read the generated story
5. View the AI-generated illustration
6. Listen to narration
7. Choose one of the available actions
8. Continue your adventure

---

# 🧠 Technologies Used

## Frontend

- Streamlit

## AI

- Groq API
- Pollinations AI

## Audio

- gTTS

## Python Libraries

- requests
- Pillow
- python-dotenv

---

# ⚙️ Application Workflow

```
User Input
      │
      ▼
 Streamlit Interface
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
      ├───────────────┐
      ▼               ▼
Image Generator    Text-to-Speech
      │               │
      └───────┬───────┘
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

# 📋 Supported Genres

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

# 🐛 Troubleshooting

## API Key Not Found

Ensure your `.env` file exists and contains:

```env
GROQ_API_KEY=your_api_key
```

---

## Images Not Loading

Pollinations AI may occasionally rate-limit requests.

The application automatically retries image generation.

---

## Audio Not Playing

- Enable browser audio.
- Check your speakers/headphones.
- Refresh the page.

---

## Module Not Found

Install dependencies again.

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

| File | Purpose |
|------|---------|
| app.py | Main application |
| config.py | Configuration |
| groq_client.py | Groq API communication |
| story_manager.py | Story logic |
| image_generator.py | Pollinations image generation |
| tts_generator.py | Text-to-Speech |
| json_parser.py | Response parsing |
| ui_components.py | Streamlit UI |

---

# 🌟 Future Improvements

- Save and load stories
- User authentication
- Character customization
- Background music
- Multiplayer stories
- Mobile optimization
- Story export to PDF
- Voice selection

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository

2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# 📜 License

This project is intended for educational purposes and was developed as part of the **MirAI School of Technology Virtual Summer Internship**.

---

# 🙏 Acknowledgements

- Groq
- Pollinations AI
- Streamlit
- Pillow
- gTTS
- MirAI School of Technology

---

# 📬 Contact

**Developer:** Rahul kapade

GitHub:

https://github.com/Ra-32

linkedin:

https://www.linkedin.com/in/rahul-kapade-1b5429385

---

# ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.

---

**Built with ❤️ using Python, Streamlit, Groq AI, Pollinations AI, and gTTS.**
