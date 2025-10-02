# Create a comprehensive system architecture diagram for Speech-to-Text Caption Platform
diagram_code = """
flowchart TB
    %% User Input Section
    User[👤 User] --> Start[▶️ Start/Stop]
    User --> LangSelect[🌐 Lang Selection]
    User --> WindowPos[🖱️ Window Position]
    
    %% Audio Input Section
    Start --> Mic[🎤 Microphone<br/>PyAudio Capture]
    Mic --> AudioBuffer[📊 Audio Buffer<br/>Real-time Stream]
    
    %% Speech Recognition Core
    AudioBuffer --> SpeechAPI[🗣️ Speech Recognition<br/>Google Speech API]
    LangSelect --> SpeechAPI
    
    %% Language Processing
    SpeechAPI --> LangProc[🔄 Language Processing<br/>Google Translate API]
    
    %% GUI System
    LangProc --> GUI[🖥️ GUI Interface<br/>Tkinter Window]
    WindowPos --> GUI
    GUI --> Display[📺 Caption Display<br/>Always-on-Top]
    
    %% Storage & Management
    SpeechAPI --> History[📚 History Manager<br/>Speech Records]
    LangSelect --> Settings[⚙️ Settings Manager<br/>JSON Config]
    WindowPos --> Settings
    
    %% Supported Languages
    subgraph Languages[🌍 Supported Languages]
        EN[🇺🇸 English<br/>en-US]
        HI[🇮🇳 Hindi<br/>hi-IN]
        JP[🇯🇵 Japanese<br/>ja-JP]
        RU[🇷🇺 Russian<br/>ru-RU]
        ES[🇪🇸 Spanish<br/>es-ES]
    end
    
    %% Technical Stack
    subgraph TechStack[🛠️ Technical Stack]
        Python[🐍 Python 3.7+]
        Tkinter[🖼️ Tkinter GUI]
        GSpeech[🗨️ Google Speech API]
        GTranslate[🔄 Google Translate]
        PyAudio[🎵 PyAudio & PortAudio]
        Threading[⚡ Threading & Queue]
    end
    
    %% Key Features
    subgraph Features[✨ Key Features]
        RealTime[⚡ Real-time Processing]
        MultiLang[🌐 Multi-language Support]
        Draggable[🖱️ Draggable Window]
        AlwaysTop[📌 Always-on-top]
        AutoTrans[🔄 Auto-translation]
        Confidence[📊 Confidence Scoring]
    end
    
    %% Connect language support
    Languages --> SpeechAPI
    
    %% Connect technical components
    Python --> SpeechAPI
    Tkinter --> GUI
    GSpeech --> SpeechAPI
    GTranslate --> LangProc
    PyAudio --> Mic
    Threading --> AudioBuffer
    
    %% Connect features
    RealTime --> AudioBuffer
    MultiLang --> Languages
    Draggable --> GUI
    AlwaysTop --> Display
    AutoTrans --> LangProc
    Confidence --> SpeechAPI
    
    %% Styling
    classDef inputClass fill:#B3E5EC,stroke:#1FB8CD,stroke-width:2px
    classDef processClass fill:#A5D6A7,stroke:#2E8B57,stroke-width:2px
    classDef interfaceClass fill:#FFEB8A,stroke:#D2BA4C,stroke-width:2px
    classDef storageClass fill:#FFCDD2,stroke:#DB4545,stroke-width:2px
    classDef userClass fill:#9FA8B0,stroke:#5D878F,stroke-width:2px
    
    class User,Start,LangSelect,WindowPos userClass
    class Mic,AudioBuffer inputClass
    class SpeechAPI,LangProc processClass
    class GUI,Display interfaceClass
    class History,Settings storageClass
"""

# Create the mermaid diagram
png_path, svg_path = create_mermaid_diagram(diagram_code, 'speech_platform_architecture.png', 'speech_platform_architecture.svg', width=1400, height=1000)

print(f"System architecture diagram saved as: {png_path} and {svg_path}")