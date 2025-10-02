# Create requirements.txt file
requirements = """
# Core dependencies for speech-to-text caption platform
speechrecognition==3.10.0
pyaudio==0.2.11
googletrans==4.0.0rc1
tkinter-tooltip==2.0.0

# Alternative real-time libraries (choose one)
# RealtimeSTT==0.3.104  # Uncomment for advanced real-time features
# pyttsx3==2.90  # Uncomment for text-to-speech features

# GUI alternatives (optional)
# PyQt5==5.15.7  # Uncomment for PyQt5 version
# PyQt6==6.4.0   # Uncomment for PyQt6 version

# Additional utilities
pywin32; sys_platform == "win32"
"""

print("Requirements.txt created:")
print(requirements)

# Create an advanced version with more features
advanced_version = '''
import sys
import threading
import time
import json
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import speech_recognition as sr
from googletrans import Translator
import queue
import pyaudio
import os

class AdvancedSpeechCaptionApp:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        self.setup_variables()
        self.setup_ui()
        self.setup_speech_recognition()
        
        # Queue for thread-safe communication
        self.text_queue = queue.Queue()
        self.history = []
        
        # Load settings
        self.load_settings()
        
        # Start processing queue
        self.process_queue()
    
    def setup_window(self):
        """Setup the main window properties"""
        self.root.title("Advanced Speech-to-Text Caption Platform v2.0")
        self.root.geometry("900x150")
        self.root.attributes("-topmost", True)
        
        # Styling with modern look
        self.root.configure(bg='#1a1a2e')
        
        # Make window draggable
        self.root.bind("<Button-1>", self.start_drag)
        self.root.bind("<B1-Motion>", self.drag_window)
        
        # Bind keys for shortcuts
        self.root.bind("<F1>", lambda e: self.toggle_listening())
        self.root.bind("<F2>", lambda e: self.show_history())
        self.root.bind("<Escape>", lambda e: self.close_app())
    
    def setup_variables(self):
        """Initialize variables"""
        self.is_listening = False
        self.current_language = tk.StringVar(value="English")
        self.current_text = tk.StringVar(value="Advanced Speech Caption Platform - Press F1 to start")
        self.confidence_threshold = tk.DoubleVar(value=0.7)
        self.auto_translate = tk.BooleanVar(value=False)
        self.show_timestamp = tk.BooleanVar(value=True)
        
        # Extended language support
        self.languages = {
            "English": {"sr_code": "en-US", "trans_code": "en", "flag": "🇺🇸"},
            "Hindi": {"sr_code": "hi-IN", "trans_code": "hi", "flag": "🇮🇳"}, 
            "Japanese": {"sr_code": "ja-JP", "trans_code": "ja", "flag": "🇯🇵"},
            "Russian": {"sr_code": "ru-RU", "trans_code": "ru", "flag": "🇷🇺"},
            "Spanish": {"sr_code": "es-ES", "trans_code": "es", "flag": "🇪🇸"},
            "French": {"sr_code": "fr-FR", "trans_code": "fr", "flag": "🇫🇷"},
            "German": {"sr_code": "de-DE", "trans_code": "de", "flag": "🇩🇪"},
            "Chinese": {"sr_code": "zh-CN", "trans_code": "zh-cn", "flag": "🇨🇳"},
            "Arabic": {"sr_code": "ar-SA", "trans_code": "ar", "flag": "🇸🇦"},
            "Portuguese": {"sr_code": "pt-BR", "trans_code": "pt", "flag": "🇧🇷"}
        }
        
        self.drag_data = {"x": 0, "y": 0}
        self.settings_file = "caption_settings.json"
    
    def setup_ui(self):
        """Setup the enhanced user interface"""
        # Main frame with gradient-like effect
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=12)
        
        # Control frame
        control_frame = tk.Frame(main_frame, bg='#1a1a2e')
        control_frame.pack(fill=tk.X, pady=(0, 12))
        
        # Left control group
        left_controls = tk.Frame(control_frame, bg='#1a1a2e')
        left_controls.pack(side=tk.LEFT)
        
        # Start/Stop button with status indicator
        self.toggle_button = tk.Button(
            left_controls,
            text="🎤 Start Listening (F1)",
            command=self.toggle_listening,
            bg='#27ae60',
            fg='white',
            font=('Segoe UI', 11, 'bold'),
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor='hand2'
        )
        self.toggle_button.pack(side=tk.LEFT, padx=(0, 15))
        
        # Language selection with flag
        lang_frame = tk.Frame(left_controls, bg='#1a1a2e')
        lang_frame.pack(side=tk.LEFT, padx=(0, 15))
        
        tk.Label(
            lang_frame,
            text="🌐 Language:",
            bg='#1a1a2e',
            fg='#ecf0f1',
            font=('Segoe UI', 10)
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        self.language_combo = ttk.Combobox(
            lang_frame,
            textvariable=self.current_language,
            values=[f"{info['flag']} {lang}" for lang, info in self.languages.items()],
            state="readonly",
            width=15,
            font=('Segoe UI', 9)
        )
        self.language_combo.pack(side=tk.LEFT)
        self.language_combo.bind('<<ComboboxSelected>>', self.on_language_change)
        
        # Right control group
        right_controls = tk.Frame(control_frame, bg='#1a1a2e')
        right_controls.pack(side=tk.RIGHT)
        
        # Control buttons
        button_style = {
            'bg': '#34495e',
            'fg': '#ecf0f1',
            'font': ('Segoe UI', 10),
            'relief': tk.FLAT,
            'padx': 12,
            'pady': 6,
            'cursor': 'hand2'
        }
        
        tk.Button(
            right_controls,
            text="📝 History (F2)",
            command=self.show_history,
            **button_style
        ).pack(side=tk.LEFT, padx=(0, 8))
        
        tk.Button(
            right_controls,
            text="⚙️ Settings",
            command=self.show_advanced_settings,
            **button_style
        ).pack(side=tk.LEFT, padx=(0, 8))
        
        tk.Button(
            right_controls,
            text="❌ Close",
            command=self.close_app,
            bg='#e74c3c',
            fg='white',
            font=('Segoe UI', 10),
            relief=tk.FLAT,
            padx=12,
            pady=6,
            cursor='hand2'
        ).pack(side=tk.RIGHT)
        
        # Status indicator
        self.status_frame = tk.Frame(main_frame, bg='#16213e', relief=tk.RAISED, bd=1)
        self.status_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.status_indicator = tk.Label(
            self.status_frame,
            text="🔴 Offline",
            bg='#16213e',
            fg='#e74c3c',
            font=('Segoe UI', 9),
            padx=10,
            pady=3
        )
        self.status_indicator.pack(side=tk.LEFT)
        
        # Text display frame with improved styling
        text_frame = tk.Frame(main_frame, bg='#0f0f1e', relief=tk.RAISED, bd=2)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        # Caption text display
        self.text_label = tk.Label(
            text_frame,
            textvariable=self.current_text,
            bg='#0f0f1e',
            fg='#ffffff',
            font=('Segoe UI', 18, 'bold'),
            wraplength=850,
            justify=tk.LEFT,
            padx=20,
            pady=20
        )
        self.text_label.pack(fill=tk.BOTH, expand=True)
    
    def setup_speech_recognition(self):
        """Initialize speech recognition with enhanced settings"""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.translator = Translator()
        
        # Enhanced recognition settings
        self.recognizer.energy_threshold = 4000
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8
        self.recognizer.operation_timeout = None
        self.recognizer.phrase_threshold = 0.3
        self.recognizer.non_speaking_duration = 0.8
        
        # Adjust for ambient noise
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=2)
        except Exception as e:
            print(f"Error adjusting for ambient noise: {e}")
    
    def on_language_change(self, event=None):
        """Handle language change"""
        selected = self.language_combo.get()
        # Extract language name from "flag language" format
        lang_name = selected.split(' ', 1)[1] if ' ' in selected else selected
        self.current_language.set(lang_name)
    
    def start_drag(self, event):
        """Start dragging the window"""
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y
    
    def drag_window(self, event):
        """Drag the window"""
        x = self.root.winfo_pointerx() - self.drag_data["x"]
        y = self.root.winfo_pointery() - self.drag_data["y"]
        self.root.geometry(f"+{x}+{y}")
    
    def toggle_listening(self):
        """Toggle speech recognition with enhanced feedback"""
        if self.is_listening:
            self.stop_listening()
        else:
            self.start_listening()
    
    def start_listening(self):
        """Start speech recognition with status updates"""
        self.is_listening = True
        self.toggle_button.config(
            text="🔴 Stop Listening (F1)",
            bg='#e74c3c'
        )
        self.status_indicator.config(
            text="🟢 Listening...",
            fg='#27ae60'
        )
        self.current_text.set("🎤 Ready to capture speech in real-time...")
        
        # Start listening thread
        self.listen_thread = threading.Thread(target=self.listen_continuously)
        self.listen_thread.daemon = True
        self.listen_thread.start()
    
    def stop_listening(self):
        """Stop speech recognition"""
        self.is_listening = False
        self.toggle_button.config(
            text="🎤 Start Listening (F1)",
            bg='#27ae60'
        )
        self.status_indicator.config(
            text="🔴 Offline",
            fg='#e74c3c'
        )
        self.current_text.set("Press F1 to start listening again...")
    
    def listen_continuously(self):
        """Enhanced continuous listening with better error handling"""
        consecutive_errors = 0
        max_errors = 5
        
        while self.is_listening:
            try:
                with self.microphone as source:
                    # Dynamic adjustment
                    if consecutive_errors > 0:
                        self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    
                    # Listen with configurable timeout
                    audio = self.recognizer.listen(
                        source, 
                        timeout=2, 
                        phrase_time_limit=10
                    )
                
                # Reset error counter on successful audio capture
                consecutive_errors = 0
                
                # Recognize speech
                self.recognize_speech(audio)
                
            except sr.WaitTimeoutError:
                # No speech detected, continue
                pass
            except Exception as e:
                consecutive_errors += 1
                if self.is_listening and consecutive_errors <= max_errors:
                    self.text_queue.put(f"⚠️ Audio error: {str(e)}")
                elif consecutive_errors > max_errors:
                    self.text_queue.put("❌ Too many audio errors. Please check your microphone.")
                    break
    
    def recognize_speech(self, audio):
        """Enhanced speech recognition with confidence and translation"""
        try:
            # Get language settings
            lang_name = self.current_language.get()
            lang_info = self.languages.get(lang_name, self.languages["English"])
            
            # Recognize speech with confidence
            recognition_result = self.recognizer.recognize_google(
                audio, 
                language=lang_info["sr_code"],
                show_all=True
            )
            
            if recognition_result:
                # Get best result
                if isinstance(recognition_result, dict) and 'alternative' in recognition_result:
                    alternatives = recognition_result['alternative']
                    best_result = alternatives[0]
                    text = best_result.get('transcript', '')
                    confidence = best_result.get('confidence', 0)
                else:
                    text = str(recognition_result)
                    confidence = 1.0
                
                # Check confidence threshold
                if confidence < self.confidence_threshold.get():
                    self.text_queue.put(f"⚠️ Low confidence: {text} ({confidence:.2f})")
                    return
                
                # Add to history
                timestamp = datetime.now()
                entry = {
                    'text': text,
                    'language': lang_name,
                    'timestamp': timestamp.isoformat(),
                    'confidence': confidence
                }
                self.history.append(entry)
                
                # Format display text
                display_text = text
                if self.show_timestamp.get():
                    time_str = timestamp.strftime("%H:%M:%S")
                    display_text = f"[{time_str}] {text}"
                
                # Auto-translate if enabled
                if self.auto_translate.get() and lang_name != "English":
                    try:
                        translated = self.translator.translate(text, dest='en').text
                        display_text += f"\n🔄 {translated}"
                    except:
                        pass
                
                # Update display
                self.text_queue.put(display_text)
                
                # Save to history file
                self.save_history_entry(entry)
                
            else:
                self.text_queue.put("🔇 No speech detected")
                
        except sr.UnknownValueError:
            self.text_queue.put("🤔 Could not understand the audio")
        except sr.RequestError as e:
            self.text_queue.put(f"🌐 Recognition service error: {e}")
        except Exception as e:
            self.text_queue.put(f"❌ Unexpected error: {e}")
    
    def process_queue(self):
        """Process the text queue and update UI"""
        try:
            while not self.text_queue.empty():
                text = self.text_queue.get_nowait()
                self.current_text.set(text)
        except queue.Empty:
            pass
        
        # Schedule next check
        self.root.after(50, self.process_queue)  # Faster updates
    
    def show_history(self):
        """Show speech recognition history"""
        history_window = tk.Toplevel(self.root)
        history_window.title("Speech Recognition History")
        history_window.geometry("600x400")
        history_window.attributes("-topmost", True)
        history_window.configure(bg='#1a1a2e')
        
        # History text area
        text_area = scrolledtext.ScrolledText(
            history_window,
            bg='#0f0f1e',
            fg='#ffffff',
            font=('Consolas', 10),
            wrap=tk.WORD
        )
        text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Populate history
        for entry in self.history[-50:]:  # Last 50 entries
            timestamp = datetime.fromisoformat(entry['timestamp']).strftime("%Y-%m-%d %H:%M:%S")
            confidence = entry.get('confidence', 'N/A')
            text_area.insert(tk.END, 
                f"[{timestamp}] ({entry['language']}) Conf: {confidence:.2f}\n"
                f"{entry['text']}\n"
                f"{'-'*50}\n"
            )
        
        text_area.config(state=tk.DISABLED)
        
        # Clear history button
        tk.Button(
            history_window,
            text="Clear History",
            command=lambda: self.clear_history(text_area),
            bg='#e74c3c',
            fg='white',
            font=('Segoe UI', 10),
            relief=tk.FLAT,
            padx=15,
            pady=5
        ).pack(pady=5)
    
    def clear_history(self, text_area):
        """Clear the history"""
        if messagebox.askyesno("Confirm", "Clear all history?"):
            self.history.clear()
            text_area.config(state=tk.NORMAL)
            text_area.delete(1.0, tk.END)
            text_area.config(state=tk.DISABLED)
    
    def show_advanced_settings(self):
        """Show advanced settings window"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Advanced Settings")
        settings_window.geometry("400x350")
        settings_window.attributes("-topmost", True)
        settings_window.configure(bg='#1a1a2e')
        
        # Settings frame
        settings_frame = tk.Frame(settings_window, bg='#1a1a2e')
        settings_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Confidence threshold
        tk.Label(
            settings_frame,
            text="Confidence Threshold:",
            bg='#1a1a2e',
            fg='#ecf0f1',
            font=('Segoe UI', 11, 'bold')
        ).pack(anchor=tk.W, pady=(0, 5))
        
        confidence_scale = tk.Scale(
            settings_frame,
            from_=0.0,
            to=1.0,
            resolution=0.1,
            orient=tk.HORIZONTAL,
            variable=self.confidence_threshold,
            bg='#34495e',
            fg='#ecf0f1',
            troughcolor='#2c3e50',
            length=300
        )
        confidence_scale.pack(fill=tk.X, pady=(0, 15))
        
        # Checkboxes for features
        tk.Checkbutton(
            settings_frame,
            text="Show timestamps",
            variable=self.show_timestamp,
            bg='#1a1a2e',
            fg='#ecf0f1',
            selectcolor='#34495e',
            font=('Segoe UI', 10)
        ).pack(anchor=tk.W, pady=5)
        
        tk.Checkbutton(
            settings_frame,
            text="Auto-translate to English",
            variable=self.auto_translate,
            bg='#1a1a2e',
            fg='#ecf0f1',
            selectcolor='#34495e',
            font=('Segoe UI', 10)
        ).pack(anchor=tk.W, pady=5)
        
        # Window positioning
        tk.Label(
            settings_frame,
            text="Window Position:",
            bg='#1a1a2e',
            fg='#ecf0f1',
            font=('Segoe UI', 11, 'bold')
        ).pack(anchor=tk.W, pady=(20, 10))
        
        position_frame = tk.Frame(settings_frame, bg='#1a1a2e')
        position_frame.pack(fill=tk.X)
        
        positions = [
            ("Top Left", lambda: self.root.geometry("+50+50")),
            ("Top Center", self.center_window_top),
            ("Center", self.center_window),
            ("Bottom", self.position_bottom)
        ]
        
        for text, command in positions:
            tk.Button(
                position_frame,
                text=text,
                command=lambda cmd=command: [cmd(), self.save_settings()],
                bg='#34495e',
                fg='#ecf0f1',
                relief=tk.FLAT,
                padx=10,
                pady=5,
                font=('Segoe UI', 9)
            ).pack(side=tk.LEFT, padx=2)
        
        # Save settings button
        tk.Button(
            settings_frame,
            text="Save Settings",
            command=self.save_settings,
            bg='#27ae60',
            fg='white',
            font=('Segoe UI', 11, 'bold'),
            relief=tk.FLAT,
            padx=20,
            pady=8
        ).pack(pady=20)
    
    def center_window_top(self):
        x = (self.root.winfo_screenwidth() // 2) - 450
        self.root.geometry(f"+{x}+50")
    
    def center_window(self):
        x = (self.root.winfo_screenwidth() // 2) - 450
        y = (self.root.winfo_screenheight() // 2) - 75
        self.root.geometry(f"+{x}+{y}")
    
    def position_bottom(self):
        x = (self.root.winfo_screenwidth() // 2) - 450
        y = self.root.winfo_screenheight() - 250
        self.root.geometry(f"+{x}+{y}")
    
    def save_settings(self):
        """Save settings to file"""
        settings = {
            'language': self.current_language.get(),
            'confidence_threshold': self.confidence_threshold.get(),
            'auto_translate': self.auto_translate.get(),
            'show_timestamp': self.show_timestamp.get(),
            'window_geometry': self.root.geometry()
        }
        
        try:
            with open(self.settings_file, 'w') as f:
                json.dump(settings, f, indent=2)
        except Exception as e:
            print(f"Error saving settings: {e}")
    
    def load_settings(self):
        """Load settings from file"""
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    settings = json.load(f)
                
                self.current_language.set(settings.get('language', 'English'))
                self.confidence_threshold.set(settings.get('confidence_threshold', 0.7))
                self.auto_translate.set(settings.get('auto_translate', False))
                self.show_timestamp.set(settings.get('show_timestamp', True))
                
                # Restore window position
                geometry = settings.get('window_geometry')
                if geometry:
                    self.root.geometry(geometry)
        except Exception as e:
            print(f"Error loading settings: {e}")
    
    def save_history_entry(self, entry):
        """Save individual history entry to file"""
        history_file = "speech_history.json"
        try:
            history_data = []
            if os.path.exists(history_file):
                with open(history_file, 'r') as f:
                    history_data = json.load(f)
            
            history_data.append(entry)
            
            # Keep only last 1000 entries
            if len(history_data) > 1000:
                history_data = history_data[-1000:]
            
            with open(history_file, 'w') as f:
                json.dump(history_data, f, indent=2)
        except Exception as e:
            print(f"Error saving history: {e}")
    
    def close_app(self):
        """Close the application with cleanup"""
        self.is_listening = False
        self.save_settings()
        self.root.quit()
        self.root.destroy()
    
    def run(self):
        """Run the application"""
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.close_app()

if __name__ == "__main__":
    try:
        app = AdvancedSpeechCaptionApp()
        app.run()
    except Exception as e:
        print(f"Error starting application: {e}")
        if 'tk' in globals():
            messagebox.showerror("Error", f"Failed to start application: {e}")
'''

print("\nAdvanced version created successfully!")
print("Length of advanced code:", len(advanced_version))