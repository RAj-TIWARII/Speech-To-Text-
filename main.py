import sys
import threading
import time
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox
import speech_recognition as sr
import queue

class SpeechCaptionApp:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        self.setup_variables()
        self.setup_ui()
        
        # Queue for thread-safe communication
        self.text_queue = queue.Queue()
        
        # Delay speech recognition setup to after UI is visible
        self.root.after(500, self.setup_speech_recognition)
        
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

        # Protocol for window close
        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    def setup_variables(self):
        """Initialize variables"""
        self.is_listening = False
        self.microphone = None
        self.recognizer = None
        self.current_language = tk.StringVar(value="English")
        self.current_text = tk.StringVar(value="Initializing... Please wait.")

        # Language mappings for speech recognition
        self.languages = {
            "English": {"sr_code": "en-US"},
            "Hindi": {"sr_code": "hi-IN"}, 
            "Japanese": {"sr_code": "ja-JP"},
            "Russian": {"sr_code": "ru-RU"},
            "Spanish": {"sr_code": "es-ES"},
            "French": {"sr_code": "fr-FR"},
            "German": {"sr_code": "de-DE"},
            "Chinese": {"sr_code": "zh-CN"},
            "Arabic": {"sr_code": "ar-SA"},
            "Portuguese": {"sr_code": "pt-BR"},
            "Italian": {"sr_code": "it-IT"},
            "Korean": {"sr_code": "ko-KR"}
        }

        # Drag variables
        self.drag_data = {"x": 0, "y": 0}

        # Thread control
        self.listen_thread = None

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
            pady=5,
            cursor='hand2',
            state=tk.DISABLED  # Disabled until mic is ready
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
            width=12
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
            pady=5,
            cursor='hand2'
        )
        settings_button.pack(side=tk.LEFT, padx=(0, 10))

        # Clear button
        clear_button = tk.Button(
            control_frame,
            text="🗑️",
            command=self.clear_text,
            bg='#95a5a6',
            fg='white',
            font=('Arial', 12),
            relief=tk.FLAT,
            padx=10,
            pady=5,
            cursor='hand2'
        )
        clear_button.pack(side=tk.LEFT, padx=(0, 10))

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
            pady=5,
            cursor='hand2'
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
        """Initialize speech recognition components in a separate thread"""
        def init_in_thread():
            try:
                print("\n[1/3] Initializing speech recognizer...")
                self.recognizer = sr.Recognizer()
                
                # Configure recognizer for better performance
                self.recognizer.energy_threshold = 4000
                self.recognizer.dynamic_energy_threshold = True
                self.recognizer.pause_threshold = 0.8
                print("✓ Recognizer configured")
                
                # Initialize microphone
                print("\n[2/3] Initializing microphone...")
                try:
                    # List available microphones first
                    mics = sr.Microphone.list_microphone_names()
                    print(f"Found {len(mics)} microphone(s):")
                    for i, mic in enumerate(mics):
                        print(f"  {i}: {mic}")
                    
                    # Initialize default microphone
                    self.microphone = sr.Microphone()
                    print("✓ Microphone initialized successfully")
                    
                    # Test microphone access
                    print("\n[3/3] Testing microphone access...")
                    with self.microphone as source:
                        print("Adjusting for ambient noise (this may take 1-2 seconds)...")
                        self.recognizer.adjust_for_ambient_noise(source, duration=1)
                        print("✓ Microphone test complete")
                    
                    # Update UI on success
                    self.root.after(0, self.on_mic_ready)
                    
                except (OSError, IOError) as e:
                    print(f"\n❌ Microphone Error: {e}")
                    self.root.after(0, lambda: self.on_mic_error(str(e)))
                except Exception as e:
                    print(f"\n❌ Unexpected Error: {e}")
                    self.root.after(0, lambda: self.on_mic_error(str(e)))
                    
            except Exception as e:
                print(f"\n❌ Initialization Error: {e}")
                self.root.after(0, lambda: self.on_mic_error(str(e)))
        
        # Run initialization in background thread
        init_thread = threading.Thread(target=init_in_thread, daemon=True)
        init_thread.start()

    def on_mic_ready(self):
        """Called when microphone is ready"""
        print("\n✓ System ready!")
        print("=" * 60)
        self.current_text.set("Ready! Click 'Start Listening' to begin...")
        self.toggle_button.config(state=tk.NORMAL)

    def on_mic_error(self, error_msg):
        """Called when microphone initialization fails"""
        self.current_text.set("⚠️ Microphone not available - Check console for details")
        self.toggle_button.config(state=tk.DISABLED)
        
        # Show detailed error in dialog
        messagebox.showerror(
            "Microphone Error",
            f"Failed to initialize microphone:\n\n{error_msg}\n\n"
            "Troubleshooting:\n"
            "1. Check if microphone is connected\n"
            "2. Grant microphone permissions to Python\n"
            "3. Close other apps using the microphone\n"
            "4. Reinstall PyAudio:\n"
            "   pip install pipwin\n"
            "   pipwin install pyaudio"
        )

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
        if self.microphone is None or self.recognizer is None:
            messagebox.showerror(
                "Error",
                "Microphone not initialized. Please restart the application."
            )
            return
            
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
        self.current_text.set("🎤 Listening... Speak now!")

        # Start listening thread
        self.listen_thread = threading.Thread(target=self.listen_continuously, daemon=True)
        self.listen_thread.start()
        print("\n🎤 Started listening...")

    def stop_listening(self):
        """Stop speech recognition"""
        self.is_listening = False
        self.toggle_button.config(
            text="🎤 Start Listening",
            bg='#27ae60'
        )
        self.current_text.set("Stopped. Click 'Start Listening' to resume.")
        print("🛑 Stopped listening")

    def listen_continuously(self):
        """Continuously listen for speech"""
        while self.is_listening:
            try:
                with self.microphone as source:
                    # Brief ambient noise adjustment
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.2)
                    
                    # Listen for audio with timeout
                    print("👂 Listening for speech...")
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=15)
                    print("🎵 Audio captured, recognizing...")

                # Recognize speech in separate try block
                self.recognize_speech(audio)

            except sr.WaitTimeoutError:
                # No speech detected within timeout, continue listening
                if self.is_listening:
                    print("⏱️ Timeout - no speech detected")
                pass
            except OSError as e:
                # Handle microphone access errors
                if self.is_listening:
                    error_msg = "❌ Microphone access error. Please check your microphone."
                    print(error_msg)
                    self.text_queue.put(error_msg)
                    self.is_listening = False
                    self.root.after(0, self.stop_listening)
                break
            except Exception as e:
                if self.is_listening:
                    error_msg = f"❌ Error: {str(e)}"
                    print(error_msg)
                    self.text_queue.put(error_msg)
                time.sleep(0.5)  # Brief pause before retrying

    def recognize_speech(self, audio):
        """Recognize speech"""
        try:
            # Get language settings
            lang_name = self.current_language.get()
            lang_info = self.languages.get(lang_name, self.languages["English"])

            # Recognize speech
            print(f"🔍 Recognizing in {lang_name}...")
            text = self.recognizer.recognize_google(
                audio, 
                language=lang_info["sr_code"]
            )

            print(f"✓ Recognized: {text}")

            # Add timestamp
            timestamp = datetime.now().strftime("%H:%M:%S")
            formatted_text = f"[{timestamp}] {text}"

            # Put in queue for UI update
            self.text_queue.put(formatted_text)

        except sr.UnknownValueError:
            error_msg = "🤷 Could not understand - please speak clearly"
            print(error_msg)
            self.text_queue.put(error_msg)
        except sr.RequestError as e:
            error_msg = f"🌐 Service error: {e}"
            print(error_msg)
            self.text_queue.put(error_msg)
        except Exception as e:
            error_msg = f"❌ Recognition error: {e}"
            print(error_msg)
            self.text_queue.put(error_msg)

    def process_queue(self):
        """Process the text queue and update UI"""
        try:
            while not self.text_queue.empty():
                text = self.text_queue.get_nowait()
                self.current_text.set(text)
        except queue.Empty:
            pass
        except Exception as e:
            print(f"Queue processing error: {e}")

        # Schedule next check
        if self.root.winfo_exists():
            self.root.after(100, self.process_queue)

    def clear_text(self):
        """Clear the text display"""
        self.current_text.set("🗑️ Text cleared. Ready for new input.")

    def show_settings(self):
        """Show settings window"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Settings")
        settings_window.geometry("400x250")
        settings_window.attributes("-topmost", True)
        settings_window.configure(bg='#2c3e50')
        settings_window.resizable(False, False)

        # Center the settings window
        settings_window.update_idletasks()
        x = (settings_window.winfo_screenwidth() // 2) - (400 // 2)
        y = (settings_window.winfo_screenheight() // 2) - (250 // 2)
        settings_window.geometry(f"+{x}+{y}")

        # Window position options
        tk.Label(
            settings_window,
            text="Window Position:",
            bg='#2c3e50',
            fg='white',
            font=('Arial', 12, 'bold')
        ).pack(pady=15)

        position_frame = tk.Frame(settings_window, bg='#2c3e50')
        position_frame.pack(pady=10)

        positions = [
            ("Top Left", lambda: self.set_position(50, 50)),
            ("Top Center", lambda: self.center_window_top()),
            ("Top Right", lambda: self.set_position(self.root.winfo_screenwidth()-850, 50)),
            ("Center", lambda: self.center_window()),
            ("Bottom Center", lambda: self.center_window_bottom())
        ]

        row = 0
        col = 0
        for text, command in positions:
            btn = tk.Button(
                position_frame,
                text=text,
                command=lambda cmd=command, win=settings_window: [cmd(), win.destroy()],
                bg='#34495e',
                fg='white',
                relief=tk.FLAT,
                padx=15,
                pady=8,
                font=('Arial', 9),
                cursor='hand2'
            )
            btn.grid(row=row, column=col, padx=5, pady=5, sticky='ew')
            col += 1
            if col > 1:
                col = 0
                row += 1

        # Transparency slider (if supported)
        tk.Label(
            settings_window,
            text="Window Transparency:",
            bg='#2c3e50',
            fg='white',
            font=('Arial', 10)
        ).pack(pady=(20, 5))

        transparency_slider = tk.Scale(
            settings_window,
            from_=50,
            to=100,
            orient=tk.HORIZONTAL,
            bg='#34495e',
            fg='white',
            highlightthickness=0,
            troughcolor='#2c3e50',
            command=self.set_transparency
        )
        transparency_slider.set(100)
        transparency_slider.pack(pady=5)

    def set_position(self, x, y):
        """Set window position"""
        self.root.geometry(f"+{x}+{y}")

    def center_window_top(self):
        """Center window at top of screen"""
        x = (self.root.winfo_screenwidth() // 2) - 400
        self.root.geometry(f"+{x}+50")

    def center_window(self):
        """Center window on screen"""
        x = (self.root.winfo_screenwidth() // 2) - 400
        y = (self.root.winfo_screenheight() // 2) - 60
        self.root.geometry(f"+{x}+{y}")

    def center_window_bottom(self):
        """Center window at bottom of screen"""
        x = (self.root.winfo_screenwidth() // 2) - 400
        y = self.root.winfo_screenheight() - 200
        self.root.geometry(f"+{x}+{y}")

    def set_transparency(self, value):
        """Set window transparency"""
        try:
            alpha = float(value) / 100
            self.root.attributes("-alpha", alpha)
        except:
            pass  # Transparency not supported on this platform

    def close_app(self):
        """Close the application"""
        print("\n🛑 Closing application...")
        self.is_listening = False
        time.sleep(0.2)  # Give threads time to stop
        try:
            self.root.quit()
            self.root.destroy()
        except:
            pass
        sys.exit(0)

    def run(self):
        """Run the application"""
        try:
            print("✓ UI loaded successfully!")
            print("⏳ Initializing microphone in background...")
            self.root.mainloop()
        except KeyboardInterrupt:
            self.close_app()
        except Exception as e:
            print(f"\n❌ Runtime error: {e}")
            import traceback
            traceback.print_exc()
            self.close_app()


if __name__ == "__main__":
    try:
        print("=" * 60)
        print("    Real-Time Speech-to-Text Caption Platform")
        print("=" * 60)
        print("\n📦 Required packages:")
        print("  ✓ SpeechRecognition")
        print("  ✓ pyaudio")
        print("\n💡 If microphone fails, install PyAudio with:")
        print("  pip install pipwin")
        print("  pipwin install pyaudio")
        print("=" * 60)
        print()
        
        app = SpeechCaptionApp()
        app.run()
        
    except KeyboardInterrupt:
        print("\n\n👋 Application closed by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ FATAL ERROR: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Install packages: pip install SpeechRecognition pyaudio")
        print("2. For Windows: pip install pipwin && pipwin install pyaudio")
        print("3. Check microphone permissions in Windows Settings")
        print("4. Restart your computer if microphone issues persist")
        print()
        import traceback
        traceback.print_exc()
        
        try:
            messagebox.showerror(
                "Application Error", 
                f"Failed to start:\n\n{e}\n\n"
                "Check console for details."
            )
        except:
            pass
        
        sys.exit(2)