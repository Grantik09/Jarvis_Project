# 🤖 JARVIS AI Assistant

A local-first AI assistant inspired by Iron Man's Jarvis.

JARVIS combines voice interaction, memory, vision, automation, desktop control, and knowledge retrieval into a modular multi-agent architecture designed to run primarily on local hardware.

---

## ✨ Features

### 🎙️ Voice Interface

* Offline Speech-to-Text
* Offline Text-to-Speech
* Wake Word Detection
* Natural Voice Conversations

### 🤖 Multi-Agent System

* Planner Agent
* Research Agent
* Coding Agent
* Vision Agent
* Security Agent
* Agent Manager & Routing

### 🧠 Memory System

* Semantic Memory
* Conversation Memory
* Memory Scoring
* Long-Term Knowledge Retention
* ChromaDB Vector Storage

### 👁️ Vision & OCR

* Screenshot Capture
* OCR Processing
* Screen Understanding
* Vision Management

### 🌐 Automation

* Browser Automation
* Desktop Automation
* Workflow Execution
* Autonomous Task Planning

### 📚 Knowledge Base (RAG)

* Document Loading
* Document Chunking
* Document Indexing
* Semantic Retrieval
* Retrieval-Augmented Generation

### 🖥️ Desktop Control

* Mouse Control
* Keyboard Control
* Window Management
* Desktop Operations

### 📊 Monitoring & Reporting

* System Monitoring
* Usage Tracking
* Report Generation
* Learning & Recommendations

---

# 🏗️ Architecture

```text
Jarvis_Project/
│
├── jarvis/
│   ├── agents/
│   ├── agent_tools/
│   ├── automation/
│   ├── commander/
│   ├── core/
│   ├── desktop/
│   ├── knowledge/
│   ├── learning/
│   ├── memory/
│   ├── operator/
│   ├── realtime/
│   ├── reports/
│   ├── tools/
│   ├── vision/
│   ├── voice/
│   └── main.py
│
├── whisper.cpp/
├── piper/
└── jarvis_ui/
```

---

# 🧩 Core Components

| Module     | Purpose                                 |
| ---------- | --------------------------------------- |
| Core       | Brain, routing, tool registration       |
| Voice      | Speech recognition and speech synthesis |
| Memory     | Long-term memory and retrieval          |
| Agents     | Specialized AI reasoning agents         |
| Vision     | OCR and screen understanding            |
| Tools      | External tool integrations              |
| Automation | Workflow planning and execution         |
| Desktop    | Computer control and interaction        |
| Knowledge  | RAG and document processing             |
| Learning   | Usage analysis and recommendations      |
| Commander  | Planning, verification, and reporting   |
| Realtime   | Event-driven processing                 |
| Reports    | Report generation and summaries         |

---

# 🛠 Technology Stack

### AI & LLM

* Ollama
* Local LLMs
* SentenceTransformers

### Voice

* Whisper.cpp
* Piper

### Memory & Retrieval

* ChromaDB
* SQLite

### Vision

* OpenCV
* OCR

### Automation

* Playwright
* PyAutoGUI

### UI

* CustomTkinter

### Backend

* Python

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/Jarvis_Project.git
cd Jarvis_Project
```

## Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Install Ollama

Download and install Ollama, then pull your preferred model:

```bash
ollama pull llama3
```

## Setup Whisper.cpp

Place Whisper.cpp inside:

```text
whisper.cpp/
```

Download the desired Whisper model.

## Setup Piper

Place Piper inside:

```text
piper/
```

Download the desired voice model.

---

# ▶️ Running JARVIS

```bash
python jarvis/main.py
```

---

# 📌 Current Status

### Implemented

* Multi-Agent Architecture
* Semantic Memory
* OCR & Vision Processing
* Browser Automation
* Desktop Control
* Knowledge Base (RAG)
* Workflow Execution

### In Progress

* Wake Word Improvements
* Dashboard UI
* Autonomous Decision Making
* Advanced Operator Agent

---

# ⚠️ Known Issues

1. Wake word detection accuracy
2. Speech recognition edge cases
3. Audio pipeline latency
4. Memory consistency improvements
5. UI synchronization

---

# 🗺️ Roadmap

## Phase 1

* Improve wake word system
* Improve memory scoring
* Improve OCR reliability

## Phase 2

* OpenWakeWord integration
* Better RAG retrieval
* Advanced workflow automation

## Phase 3

* Dashboard enhancements
* Plugin system
* REST API

## Phase 4

* Docker deployment
* Installer package
* Cross-platform distribution

---

# 🧪 Testing

```bash
python test_browser.py
python test_memory.py
python test_ocr.py
python test_planner.py
python test_screen.py
```

---

# 🎯 Project Philosophy

**Stability First**

Before adding new features:

* Fix bugs
* Improve reliability
* Improve performance
* Expand documentation
* Increase test coverage
* Focus on user experience

The goal is not to build the largest assistant, but to build a dependable one.

---

# 📜 License

This project is currently under development.

Choose an open-source license before public release.
