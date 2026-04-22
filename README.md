# 🎙️ Whisper Speech-to-Text System

Implemented a speech-to-text pipeline using OpenAI Whisper with Python and FFmpeg, enabling real-time and file-based transcription on Raspberry Pi (VirtualBox) with optional microphone input support.

---

## 🚀 Features

- 🎧 Audio file transcription (.wav support)
- 🎙️ Real-time microphone input transcription
- ⚡ Powered by OpenAI Whisper (state-of-the-art ASR)
- 🔧 FFmpeg-based audio preprocessing
- 🖥️ Lightweight setup (Raspberry Pi OS via VirtualBox)

---

## 🛠️ Tech Stack

- Python 3.x
- OpenAI Whisper
- FFmpeg
- sounddevice, scipy
- Antigravity Agent

---

## 📂 Project Structure

.
├── whisper_transcribe.py # Main transcription script
├── test_audio.wav # Sample input audio
├── README.md

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/aibasit/whisper-speech-to-text.git
cd whisper-speech-to-text

2. Install dependencies
pip install openai-whisper sounddevice scipy
3. Install FFmpeg

Make sure FFmpeg is installed and added to system PATH.

▶️ Usage
🔹 Transcribe audio file
python whisper_transcribe.py
🔹 (Optional) Microphone input

Modify script to enable real-time recording via sounddevice.

📊 Output
Converts speech → text
Outputs transcription directly in terminal or file


🎯 Applications
Voice assistants
Lecture transcription
Accessibility tools
Embedded AI systems

⚠️ Notes
Large audio files may require higher processing time
Ensure FFmpeg is correctly installed
Optimized for CPU-based inference

👨‍💻 Author

Abdul Basit
AI Engineer | Computer Vision | Embedded AI

⭐ If you found this useful, give it a star!

---
```
