# Let me create a comprehensive speech-to-text caption platform with all the requested features

# Main application file content
main_app_code = '''
import sys
import threading
import time
import json
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import speech_recognition as sr
from googletrans import Translator
import queue
import pyaudio

class SpeechCaptionApp:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        self.setup_variables()
        self.setup_ui()
        self.setup_speech_recognition()
        
        # Queue for thread-safe communication
        self.text_queue = queue.Queue()
        
        # Start processing queue
        self.process_queue()
    
    def setup_window(self):
        """Setup the main window properties"""
        self.root.title("Real-Time Speech-to-Text Caption Platform")
        self.root.geometry("800x120")
        self.root.attributes("-topmost", True)  # Always on top
        
        # Make window draggable
        self.root.bind("<Button-1>", self.start_drag)
        self.root.bind("<B1-Motion>", self.drag_window)
        
        # Styling
        self.root.configure(bg='#2c3e50')
        
        # Optional: Remove title bar for cleaner look (uncomment if desired)
        # self.root.overrideredirect(True)
    
    def setup_variables(self):
        """Initialize variables"""
        self.is_listening = False
        self.current_language = tk.StringVar(value="English")
        self.current_text = tk.StringVar(value="Click 'Start Listening' to begin...")
        
        # Language mappings for speech recognition and translation
        self.languages = {
            "English": {"sr_code": "en-US", "trans_code": "en"},
            "Hindi": {"sr_code": "hi-IN", "trans_code": "hi"}, 
            "Japanese": {"sr_code": "ja-JP", "trans_code": "ja"},
            "Russian": {"sr_code": "ru-RU", "trans_code": "ru"},
            "Spanish": {"sr_code": "es-ES", "trans_code": "es"}
        }
        
        # Drag variables
        self.drag_data = {"x": 0, "y": 0}
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main frame
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Control frame
        control_frame = tk.Frame(main_frame, bg='#2c3e50')
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Start/Stop button
        self.toggle_button = tk.Button(
            control_frame,
            text="🎤 Start Listening",
            command=self.toggle_listening,
            bg='#27ae60',
            fg='white',
            font=('Arial', 12, 'bold'),
            relief=tk.FLAT,
            padx=20,
            pady=5
        )
        self.toggle_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Language selection
        tk.Label(
            control_frame,
            text="Language:",
            bg='#2c3e50',
            fg='white',
            font=('Arial', 10)
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        language_combo = ttk.Combobox(
            control_frame,
            textvariable=self.current_language,
            values=list(self.languages.keys()),
            state="readonly",
            width=10
        )
        language_combo.pack(side=tk.LEFT, padx=(0, 10))
        
        # Settings button
        settings_button = tk.Button(
            control_frame,
            text="⚙️",
            command=self.show_settings,
            bg='#34495e',
            fg='white',
            font=('Arial', 12),
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        settings_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Close button
        close_button = tk.Button(
            control_frame,
            text="❌",
            command=self.close_app,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 12),
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        close_button.pack(side=tk.RIGHT)
        
        # Text display frame
        text_frame = tk.Frame(main_frame, bg='#34495e', relief=tk.RAISED, bd=2)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        # Caption text display
        self.text_label = tk.Label(
            text_frame,
            textvariable=self.current_text,
            bg='#34495e',
            fg='#ecf0f1',
            font=('Arial', 16, 'bold'),
            wraplength=750,
            justify=tk.LEFT,
            padx=15,
            pady=15
        )
        self.text_label.pack(fill=tk.BOTH, expand=True)
    
    def setup_speech_recognition(self):
        """Initialize speech recognition components"""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.translator = Translator()
        
        # Adjust for ambient noise
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
        except Exception as e:
            print(f"Error adjusting for ambient noise: {e}")
    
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
        """Toggle speech recognition on/off"""
        if self.is_listening:
            self.stop_listening()
        else:
            self.start_listening()
    
    def start_listening(self):
        """Start speech recognition"""
        self.is_listening = True
        self.toggle_button.config(
            text="🔴 Stop Listening",
            bg='#e74c3c'
        )
        self.current_text.set("Listening... Speak now!")
        
        # Start listening thread
        self.listen_thread = threading.Thread(target=self.listen_continuously)
        self.listen_thread.daemon = True
        self.listen_thread.start()
    
    def stop_listening(self):
        """Stop speech recognition"""
        self.is_listening = False
        self.toggle_button.config(
            text="🎤 Start Listening",
            bg='#27ae60'
        )
        self.current_text.set("Stopped listening. Click to start again.")
    
    def listen_continuously(self):
        """Continuously listen for speech"""
        while self.is_listening:
            try:
                with self.microphone as source:
                    # Listen for audio with timeout
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=5)
                
                # Recognize speech
                self.recognize_speech(audio)
                
            except sr.WaitTimeoutError:
                # No speech detected, continue listening
                pass
            except Exception as e:
                if self.is_listening:  # Only show error if still listening
                    self.text_queue.put(f"Error: {str(e)}")
    
    def recognize_speech(self, audio):
        """Recognize and translate speech"""
        try:
            # Get language settings
            lang_name = self.current_language.get()
            lang_info = self.languages[lang_name]
            
            # Recognize speech
            text = self.recognizer.recognize_google(
                audio, 
                language=lang_info["sr_code"]
            )
            
            # Add timestamp
            timestamp = datetime.now().strftime("%H:%M:%S")
            formatted_text = f"[{timestamp}] {text}"
            
            # Put in queue for UI update
            self.text_queue.put(formatted_text)
            
        except sr.UnknownValueError:
            self.text_queue.put("Could not understand audio")
        except sr.RequestError as e:
            self.text_queue.put(f"Recognition error: {e}")
    
    def process_queue(self):
        """Process the text queue and update UI"""
        try:
            while not self.text_queue.empty():
                text = self.text_queue.get_nowait()
                self.current_text.set(text)
        except queue.Empty:
            pass
        
        # Schedule next check
        self.root.after(100, self.process_queue)
    
    def show_settings(self):
        """Show settings window"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Settings")
        settings_window.geometry("300x200")
        settings_window.attributes("-topmost", True)
        settings_window.configure(bg='#2c3e50')
        
        # Window position options
        tk.Label(
            settings_window,
            text="Window Position:",
            bg='#2c3e50',
            fg='white',
            font=('Arial', 12, 'bold')
        ).pack(pady=10)
        
        position_frame = tk.Frame(settings_window, bg='#2c3e50')
        position_frame.pack(pady=10)
        
        positions = [
            ("Top Left", lambda: self.root.geometry("+50+50")),
            ("Top Center", lambda: self.center_window_top()),
            ("Top Right", lambda: self.root.geometry(f"+{self.root.winfo_screenwidth()-850}+50")),
            ("Center", lambda: self.center_window()),
        ]
        
        for text, command in positions:
            tk.Button(
                position_frame,
                text=text,
                command=command,
                bg='#34495e',
                fg='white',
                relief=tk.FLAT,
                padx=10,
                pady=5
            ).pack(side=tk.LEFT, padx=5)
    
    def center_window_top(self):
        """Center window at top of screen"""
        x = (self.root.winfo_screenwidth() // 2) - 400
        self.root.geometry(f"+{x}+50")
    
    def center_window(self):
        """Center window on screen"""
        x = (self.root.winfo_screenwidth() // 2) - 400
        y = (self.root.winfo_screenheight() // 2) - 60
        self.root.geometry(f"+{x}+{y}")
    
    def close_app(self):
        """Close the application"""
        self.is_listening = False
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
        app = SpeechCaptionApp()
        app.run()
    except Exception as e:
        print(f"Error starting application: {e}")
        messagebox.showerror("Error", f"Failed to start application: {e}")
'''

print("Main application code created successfully!")
print("Length of main code:", len(main_app_code))