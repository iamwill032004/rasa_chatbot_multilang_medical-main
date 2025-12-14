# MediBot - Multilingual Medical Chatbot 🏥

A robust, multilingual AI health assistant built with **Rasa** (backend) and **Tkinter** (frontend). MediBot can understand and respond to medical queries in **English**, **Hindi**, and **Telugu**, providing information on common conditions like Diabetes, Hypertension, Asthma, and more.

## 🌟 Features

*   **Multilingual Support**: Automatically detects and communicates in **English**, **Hindi (`hi`)**, and **Telugu (`te`)**.
*   **Medical Knowledge Base**: Provides symptoms and precautions for:
    *   Diabetes
    *   Hypertension
    *   Asthma
    *   Pneumonia
    *   COVID-19
*   **Modern UI**: distinct "MediBot" themed interface with medical teal aesthetic.
*   **Voice Response**: integrated Text-to-Speech (TTS) using `pyttsx3`.
*   **Real-time Translation**: Powered by `deep-translator` and `langdetect` to bridge the language gap dynamically.

## 🛠️ Technology Stack

*   **Backend**: Rasa Open Source (NLU + Core)
*   **Frontend**: Python Tkinter (GUI)
*   **Translation**: `deep-translator` (Google Translate API)
*   **Language Detection**: `langdetect`
*   **TTS**: `pyttsx3`

## 📋 Prerequisites

*   Python 3.8 - 3.10
*   Rasa 3.x

## 🚀 Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd rasa_chatbot_multilang_medical-main
    ```

2.  **Create and activate a virtual environment** (recommended):
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install rasa deep-translator langdetect pyttsx3 requests
    ```

## ▶️ Usage

To run the chatbot, you need to start three separate processes (terminals):

1.  **Start the Rasa Server** (Core):
    ```bash
    rasa run --enable-api --cors "*"
    ```

2.  **Start the Rasa Action Server** (for custom actions):
    ```bash
    rasa run actions
    ```

3.  **Launch the Client UI**:
    ```bash
    python main2.py
    ```

## 💡 How to Use

1.  Once the UI opens, simply type your health-related query in **English**, **Hindi**, or **Telugu**.
2.  Examples:
    *   *"What are the symptoms of diabetes?"*
    *   *"मुझे बुखार है" (I have a fever)*
    *   *"ఆస్తమా అంటే ఏమిటి?" (What is asthma?)*
3.  The bot will detect your language, process the query, and reply in the same language.

## 📁 Project Structure

*   `main2.py`: The main client application (GUI + Translation Logic).
*   `data/`: Rasa training data (`nlu.yml`, `stories.yml`, `rules.yml`).
*   `domain.yml`: Chatbot domain configuration (Intents, Responses).
*   `config.yml`: Rasa pipeline configuration.
*   `actions/`: Custom action code (if any).

---
*Disclaimer: MediBot is an AI assistant for informational purposes only and does not replace professional medical advice.*
