# Create an improved project structure and installation flow diagram
diagram_code = """
flowchart TD
    %% Installation Flow
    subgraph Install ["Installation Process"]
        A[📥 Download Project] --> B{💻 Select Platform}
        
        B -->|Windows| B1[🪟 Run install_windows.bat]
        B -->|Linux/Mac| B2[🐧 Run install_linux_mac.sh]
        
        B1 --> C[🔧 Create Virtual Environment]
        B2 --> C
        
        C --> D[📦 Install Dependencies]
        
        D --> E{🎯 Choose Version}
        
        E -->|Basic| E1[▶️ Run main.py]
        E -->|Advanced| E2[⚡ Run advanced_main.py]
        
        E1 --> G[📂 Generate Files]
        E2 --> G
    end
    
    %% Project Structure
    subgraph Structure ["Project Structure"]
        F[📁 speech-caption-platform/]
        F1[🐍 main.py<br/>Basic application]
        F2[⚡ advanced_main.py<br/>Advanced features]
        F3[📄 requirements.txt<br/>Dependencies]
        F4[📝 README.md<br/>Documentation]
        F5[🪟 install_windows.bat<br/>Windows installer]
        F6[🐧 install_linux_mac.sh<br/>Unix installer]
        F7[▶️ run_basic scripts<br/>Platform runners]
        F8[⚡ run_advanced scripts<br/>Platform runners]
        
        F --> F1
        F --> F2
        F --> F3
        F --> F4
        F --> F5
        F --> F6
        F --> F7
        F --> F8
    end
    
    %% Generated Files
    subgraph Generated ["Auto-Generated"]
        F9[📁 venv/<br/>Virtual environment]
        F10[⚙️ caption_settings.json<br/>User preferences]
        F11[📋 speech_history.json<br/>Session history]
    end
    
    %% Connections
    A -.-> Structure
    G --> Generated
    
    %% Styling
    classDef startNode fill:#1FB8CD,stroke:#333,stroke-width:3px,color:#fff,font-weight:bold
    classDef processNode fill:#2E8B57,stroke:#333,stroke-width:2px,color:#fff
    classDef decisionNode fill:#DB4545,stroke:#333,stroke-width:3px,color:#fff,font-weight:bold
    classDef fileNode fill:#D2BA4C,stroke:#333,stroke-width:2px,color:#333
    classDef generatedNode fill:#5D878F,stroke:#333,stroke-width:2px,color:#fff
    classDef folderNode fill:#B4413C,stroke:#333,stroke-width:3px,color:#fff,font-weight:bold
    
    class A startNode
    class C,D,E1,E2,G processNode
    class B,E decisionNode
    class F1,F2,F3,F4,F5,F6,F7,F8 fileNode
    class F9,F10,F11 generatedNode
    class F folderNode
    class B1,B2 processNode
"""

# Create the improved mermaid diagram with larger dimensions
png_path, svg_path = create_mermaid_diagram(
    diagram_code, 
    'speech_platform_improved.png',
    'speech_platform_improved.svg',
    width=1600,
    height=1200
)

print(f"Improved chart saved as PNG: {png_path}")
print(f"Improved chart saved as SVG: {svg_path}")