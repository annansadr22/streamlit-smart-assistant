# Streamlit Gemini Smart Assistant

A clean, fast, and interactive smart assistant web application built with Python, Streamlit, and the Google GenAI SDK. 

This application uses the `gemini-2.5-flash` model to provide quick answers to user prompts through a responsive chat-like web interface.

## Prerequisites

- Python 3.x
- A Google Gemini API Key

## Setup & Installation

1. **Navigate to the project directory:**
   ```bash
   cd streamlit-gemini
   ```

2. **Set up a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API Key:**
   Make sure you have a `.env` file in the root directory and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

## Running the Application

Execute the following command to start the Streamlit server:

```bash
streamlit run app.py
```

The app will automatically launch in your default web browser (typically accessible at `http://localhost:8501`).

---

## Interface Screenshot

![Smart Assistant Interface](screenshot.png)
