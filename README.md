# 🎤 Real-Time Speech-to-Text Caption Platform

![Platform Architecture](speech_platform_architecture.png)

A lightweight, cross-platform desktop application for real-time speech recognition and live captioning with multi-language support.

## ✨ Features

- **Real-time Speech Recognition** - Instant voice-to-text transcription
- **12 Languages Supported** - English, Hindi, Japanese, Spanish, French, German, Chinese, Arabic, Portuguese, Italian, Korean, Russian
- **Always-on-Top Window** - Stay visible over other applications
- **Draggable Interface** - Position anywhere on screen
- **Timestamp Display** - Track when each caption was spoken
- **Customizable Transparency** - Adjust window opacity
- **Quick Position Presets** - Top, Center, Bottom placement

## 📸 Screenshots

![Improved Interface](speech_platform_improved.png)

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Microphone
- Internet connection (for Google Speech Recognition)

### Installation

**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
pip install SpeechRecognition
python main.py
```

**Linux/macOS:**
```bash
pip install pyaudio SpeechRecognition
python main.py
```

Or use the provided scripts:
- `install_windows.bat` / `run_basic.bat` (Windows)
- `install_linux_macos.sh` / `run_basic.sh` (Linux/macOS)

## 📁 Project Structure

```
STT/
├── main.py                          # Core application
├── advanced_main.py                 # Enhanced version
├── script_1.py - script_6.py        # Utility scripts
├── chart_script_1.py                # Analytics
├── install_windows.bat              # Windows installer
├── install_linux_macos.sh           # Unix installer
├── run_basic.bat / run_basic.sh     # Launch scripts
├── run_advanced.bat / run_advanced.sh
└── requirements.txt
```

## 🎮 Usage

1. **Launch** - Run `main.py` or use batch/shell scripts
2. **Select Language** - Choose from dropdown menu
3. **Start Listening** - Click the microphone button
4. **Speak** - Your speech appears as text with timestamps
5. **Configure** - Use settings ⚙️ for positioning and transparency

### Keyboard Shortcuts
- Click window to drag and reposition
- Settings button for quick positioning
- Clear button to reset captions
- Close button or window X to exit

## 🛠️ Configuration

### Adjust Recognition Settings
Edit `main.py` to customize:
```python
self.recognizer.energy_threshold = 4000      # Microphone sensitivity
self.recognizer.pause_threshold = 0.8        # Pause detection
self.recognizer.dynamic_energy_threshold = True
```

### Supported Languages
```python
languages = {
    "English": "en-US",
    "Hindi": "hi-IN",
    "Japanese": "ja-JP",
    "Spanish": "es-ES",
    "French": "fr-FR",
    "German": "de-DE",
    "Chinese": "zh-CN",
    "Arabic": "ar-SA",
    "Portuguese": "pt-BR",
    "Italian": "it-IT",
    "Korean": "ko-KR",
    "Russian": "ru-RU"
}
```

## 🔧 Troubleshooting

### Microphone Not Working
1. Check microphone permissions in system settings
2. Verify microphone is default input device
3. Close other apps using the microphone
4. Reinstall PyAudio: `pipwin install pyaudio`

### Recognition Errors
- Ensure stable internet connection
- Speak clearly and at moderate pace
- Adjust microphone sensitivity
- Check ambient noise levels

### Installation Issues
**Windows PyAudio Error:**
```bash
pip install pipwin
pipwin install pyaudio
```

**Linux Missing Dependencies:**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
```

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

## 🚧 Roadmap (v2.0)

- [ ] **Real-time Translation** - Translate captions to 30+ languages
- [ ] **Video Captioning** - Live captions for video playback
- [ ] **Performance Optimization** - Reduced latency and CPU usage
- [ ] **Offline Mode** - Local speech recognition models
- [ ] **Export Options** - Save transcripts as TXT, SRT, VTT
- [ ] **Custom Hotkeys** - Configurable keyboard shortcuts
- [ ] **Theme Customization** - Multiple color schemes
- [ ] **Audio Recording** - Save audio with transcripts
- [ ] **Multi-speaker Detection** - Identify different voices
- [ ] **Profanity Filter** - Optional content filtering

## 📦 Dependencies

```
SpeechRecognition==3.10.0
PyAudio==0.2.13
```

## 🤝 Contributing

This is v1.0 - contributions welcome for upcoming features!

1. Fork the repository
2. Create feature branch (`git checkout -b feature/enhancement`)
3. Commit changes (`git commit -m 'Add feature'`)
4. Push to branch (`git push origin feature/enhancement`)
5. Open Pull Request

## 📄 License

MIT License - Feel free to use and modify

## 🙏 Acknowledgments

- Google Speech Recognition API
- Python SpeechRecognition library
- Tkinter GUI framework

---

**Version:** 1.0.0  
**Status:** Active Development  
**Platform:** Windows, Linux, macOS

For issues or feature requests, please open an issue on GitHub.