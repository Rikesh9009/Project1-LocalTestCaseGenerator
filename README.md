# 🚀 Test Case Generator using Ollama (Llama 3.2)

A privacy-first, high-performance Test Case Generator that runs **100% locally** on your hardware. Transform user stories and requirements into professional, Excel-style test case tables instantly without ever sending data to the cloud.

---

## ✨ Features

- 🛡️ **100% Privacy:** Powered by local LLMs (Ollama + Llama 3.2). No data leaves your system.
- 📊 **Excel-Style Output:** Generates structured, industry-standard test case tables with ID, Scenario, Description, and Expected Output.
- ✨ **Premium UI:** Modern "Glassmorphism" interface with dark mode support.
- ⚡ **Real-time Streaming:** Watch the AI "think" and generate results in real-time.
- 🎯 **Deterministic Results:** Optimized prompt engineering for consistent, high-quality QA scenarios.

---

## 🛠️ Tech Stack

- **AI Brain:** [Ollama](https://ollama.com/) & Llama 3.2
- **Backend:** Python 3 (Proxy Server)
- **Frontend:** HTML5, Vanilla CSS (Glassmorphism), JavaScript (ES6+)
- **Markdown Processing:** Marked.js & Highlight.js for professional rendering.

---

## 🏗️ System Workflow (A.N.T. Architecture)

The project follows a modular **3-Layer A.N.T. Architecture**:

1.  **Architecture (The Structure):** A clean separation between the user interface and the local AI processing logic.
2.  **Navigation (The Link):** A Python-based proxy server that safely bridges browser requests to the local Ollama API, bypassing CORS and handling data streams.
3.  **Tools (The Logic):** Strict System Prompts and low-temperature settings in the LLM configuration to ensure standardized table outputs.

---

## 🚀 Getting Started

### Prerequisites
- [Ollama](https://ollama.com/) installed.
- Pull the model: `ollama pull llama3.2`
- Python 3.x installed.

### Installation & Run
1. **Clone the Repo:**
   ```bash
   git clone https://github.com/Rikesh9009/Project1-LocalTestCaseGenerator.git
   cd Project1-LocalTestCaseGenerator
   ```

2. **Start the Server:**
   ```bash
   python backend/server.py
   ```

3. **Open the App:**
   Navigate to `http://localhost:8002` in your browser.

---

## 🛡️ Privacy & Security
This application is designed specifically for teams with strict data security requirements. By using **Llama 3.2** via **Ollama**, all inference happens in your local RAM/GPU. It is equivalent to working with a private, offline consultant.

---

### 🤝 Contributing
Feel free to fork this project and submit pull requests for any features or UI improvements!

#AI #TestCaseGenerator #Privacy #SoftwareTesting #Ollama #Llama3 #Python
