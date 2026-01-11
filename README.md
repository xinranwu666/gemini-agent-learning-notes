# Gemini API & Google AI Studio Agent Learning Notes

This repository records my learning notes and hands-on practice while following the **"Build an AI Agent with Gemini 3"** video tutorial.  
The goal is to understand **Gemini API**, **Google AI Studio**, and **ADK (Agent Development Kit)**, as well as how to build and run a simple AI Agent locally.

---

## 📺 Learning Resource

- **Video Tutorial**:  
  [Build an AI Agent with Gemini 3 - YouTube](https://www.youtube.com/watch?v=9EGtawwvlNs&list=PLOU2XLYxmsIJCVXV1bLV7qnT5hilN3YJ7&index=4)

- **ADK Built-in Tools Documentation**:  
  [Built-in tools - Agent Development Kit](https://adk.wang/tools/built-in-tools/#google-search)

---

## 🧠 Learning Goals

- Understand how Gemini API works
- Learn how to use Google AI Studio for prompt and agent testing
- Build a basic AI Agent using **google-adk**
- Learn how tools (e.g. Google Search) are integrated into agents
- Practice environment setup and debugging

---

## 🛠️ Environment Setup

### 1. Create and Activate Conda Environment

> ⚠️ Python version requirement: **Python ≥ 3.11**  
> (Google API Core will stop supporting older versions)

```bash
conda create -n gemini311 python=3.11
conda activate gemini311
```

---

### 2. Install Required Tools

```bash
pip install uv
uv init
uv add google-adk
uv add google-genai
```

> ⚠️ Note:  
> Even after `uv add google-adk`, the package may not be available immediately.  
> If errors occur, manually install:

```bash
pip install google-adk
```

---

### 3. Set API Key (Windows PowerShell)

```powershell
$env:GOOGLE_API_KEY="YOUR_REAL_API_KEY"
echo $env:GOOGLE_API_KEY
```

---

## 🤖 Create an Agent

```bash
adk create my_agent
```

### Generated Project Structure

```text
my_agent/
├── .env
├── __init__.py
└── agent.py
```

---

## 🔧 Modify `agent.py`

### 1. Use Google Search Built-in Tool

Refer to the official documentation:  
https://adk.wang/tools/built-in-tools/#google-search

Replace the relevant code in `agent.py` to enable **Google Search**.

---

### 2. Update Model Instruction

```python
instruction = """You are a helpful assistant with access to Google Search.
If the user asks a question that requires current information or facts, use the 'google_search' tool.
Always cite your sources implicitly by providing the answer clearly based on the search results."""
```

---

### 3. Enable Async Execution

Add the following:

```python
import asyncio
```

At the bottom of `agent.py`, modify to:

```python
if __name__ == "__main__":
    asyncio.run(call_agent("what's the latest ai news?"))
```

---

## 🌐 Run Web UI

```bash
adk web --port 8000
```

Then open your browser and visit:

```
http://localhost:8000
```

---

## ❗ Common Issues & Solutions

### 1. Network / Firewall Error

```text
httpx.ConnectError: [Errno 11001] getaddrinfo failed
```

**Solution**:
- Disable third-party firewalls
- Temporarily close system security software
- Ensure network access is not blocked

---

## 📌 Notes & Takeaways

- **Google AI Studio** is ideal for:
  - Prompt testing
  - Tool behavior verification
  - Observing model responses

- **ADK** focuses on:
  - Agent orchestration
  - Tool calling
  - LLM reasoning flow
  

  
