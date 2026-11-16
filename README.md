# AI WhatsApp Website Generator
Demo Video: https://youtu.be/8bWYDzybiyU
## Problem Statement

Creating websites usually requires technical knowledge, coding skills, and deployment setup. This project simplifies the process by allowing users to generate websites directly through WhatsApp messages using AI.

The system receives user prompts through WhatsApp, processes the request using AI, generates a responsive website, and deploys it automatically.

---

# Features

* WhatsApp-based website generation
* AI-powered prompt processing
* Dynamic HTML/CSS website generation
* Multiple website templates
* Automatic deployment support
* Voice message processing using Whisper AI
* Responsive website output

---

# Project Structure

```bash
project/
│
├── README.md
├── .env.example
├── requirements.txt
├── app.py
├── voice.py
│
├── src/
│   ├── whatsapp/
│   ├── ai/
│   ├── generator/
│   ├── deployment/
│   └── utils/
│
├── templates/
├── docs/
├── tests/
└── docker-compose.yml
```

---

# Tech Stack

| Technology          | Purpose              |
| ------------------- | -------------------- |
| Python              | Backend development  |
| Flask               | Web server           |
| Twilio WhatsApp API | WhatsApp integration |
| Ollama / LLM        | AI prompt processing |
| OpenAI Whisper      | Voice transcription  |
| HTML/CSS/JavaScript | Website generation   |
| Vercel              | Deployment           |
| Git & GitHub        | Version control      |

---

# Why These Technologies

* Flask provides lightweight backend support.
* Twilio enables WhatsApp message handling.
* Whisper converts voice messages into text prompts.
* Ollama processes user instructions using AI models.
* Vercel and Netlify simplify website deployment.

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repository-url>
cd whatsapp-ai-website-generator
```

## 2. Create Virtual Environment

```bash
py -3.11 -m venv .venv
```

## 3. Activate Environment

```bash
.venv\Scripts\activate
```

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Install Additional Packages

```bash
pip install openai-whisper
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

## 6. Run Application

```bash
python app.py
```

---

# Environment Variables

Create a `.env` file and add:

```env
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_PHONE_NUMBER=your_twilio_number
OLLAMA_MODEL=your_model
VERCEL_TOKEN=your_token
NETLIFY_TOKEN=your_token
```

---

# How to Test

1. Start the Flask server
2. Connect Twilio WhatsApp webhook
3. Send a text or voice message through WhatsApp
4. AI processes the request
5. Website files are generated automatically
6. Deployment link is returned

---

# Limitations

* Limited template customization
* Basic error handling
* Single-user workflow
* Deployment depends on external APIs
* Voice processing may take additional time

---

# Future Improvements

* Multi-page website support
* Drag-and-drop customization
* Authentication system
* Database integration
* Improved AI-generated UI designs
* Real-time deployment tracking
* User dashboard

---

