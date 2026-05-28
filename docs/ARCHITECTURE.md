# System Architecture

## Overview

The AI WhatsApp Website Generator is an AI-powered automation system that allows users to generate responsive websites directly through WhatsApp messages.

Users can send either text prompts or voice messages through WhatsApp. The system processes the request using AI, generates website files dynamically, deploys the generated website, and returns a live URL to the user.

---

# High-Level Architecture

```text
┌─────────────────┐
│  WhatsApp User  │
└────────┬────────┘
         │
         ▼
┌──────────────────────────────┐
│   Twilio WhatsApp Webhook    │
└────────┬─────────────────────┘
         │
         ▼
┌──────────────────────────────┐
│        Flask Server          │
│          (app.py)            │
└────────┬─────────────────────┘
         │
         ├──────────────┐
         │              │
         ▼              ▼
┌────────────────┐  ┌────────────────┐
│ Voice Handler  │  │ AI Processor   │
│  (Whisper AI)  │  │   (Ollama)     │
└────────┬───────┘  └────────┬───────┘
         │                   │
         └─────────┬─────────┘
                   ▼
        ┌────────────────────┐
        │ Website Generator  │
        │   HTML/CSS/JS      │
        └─────────┬──────────┘
                  │
                  ▼
        ┌────────────────────┐
        │ Deployment Engine  │
        │ Netlify / Vercel   │
        └─────────┬──────────┘
                  │
                  ▼
        ┌────────────────────┐
        │  Live Website URL  │
        └────────────────────┘
```

---

# System Workflow

## Step 1 — User Sends Message

The user sends a text prompt or voice message through WhatsApp.

Example:

* “Create a portfolio website”
* “Build a restaurant website”

---

## Step 2 — WhatsApp Webhook

Twilio forwards the incoming message to the Flask webhook endpoint.

File:

* `app.py`

Responsibilities:

* Receive incoming requests
* Process media files
* Route messages to AI modules

---

## Step 3 — Voice Processing

If the user sends a voice message:

* Whisper AI transcribes audio into text.

File:

* `voice.py`

Technology:

* OpenAI Whisper
* PyTorch

---

## Step 4 — AI Prompt Processing

The AI module analyzes user intent and extracts website requirements.

Files:

* `src/ai/processor.py`
* `src/ai/prompts.py`

Responsibilities:

* Website type detection
* Content planning
* Style extraction
* AI prompt handling

Technology:

* Ollama LLM

---

## Step 5 — Website Generation

The generator module creates responsive HTML, CSS, and JavaScript files dynamically.

File:

* `src/generator/builder.py`

Responsibilities:

* Template selection
* Dynamic content generation
* Website file creation

Template Types:

* Portfolio
* Restaurant
* Store
* Default websites

---

# Templates System

Reusable templates are stored separately for scalability and maintainability.

Folder:

* `templates/`

Each template contains:

* `index.html`
* `styles.css`
* `script.js`

---

# Deployment Architecture

The deployment module automatically deploys generated websites.

Files:

* `src/deployment/vercel.py`
* `src/deployment/netlify.py`

Responsibilities:

* Create deployment package
* Upload generated files
* Return live deployment URL

Deployment Platforms:

* Vercel
* Netlify

---

# Project Structure

```text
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

# Technologies Used

| Technology       | Purpose              |
| ---------------- | -------------------- |
| Python           | Backend development  |
| Flask            | Web server           |
| Twilio API       | WhatsApp integration |
| Ollama           | AI processing        |
| Whisper AI       | Voice transcription  |
| PyTorch          | Whisper backend      |
| HTML/CSS/JS      | Website generation   |
| Vercel / Netlify | Deployment           |
| GitHub           | Version control      |

---

# Key Design Decisions

## Flask Backend

Flask was chosen because it is lightweight and simple for webhook-based applications.

## Twilio Integration

Twilio provides reliable WhatsApp Business API integration.

## Ollama AI

Ollama enables local AI model processing without depending entirely on cloud APIs.

## Template-Based Generation

Templates improve generation speed and maintain consistent website layouts.

## Automated Deployment

Netlify and Vercel APIs simplify instant website hosting.

---

# Error Handling

The system handles:

* Invalid prompts
* Deployment failures
* AI processing failures
* Voice transcription errors

Fallback responses are returned to users through WhatsApp.

---

# Limitations

* Limited template customization
* Single-page website focus
* No authentication system
* Basic deployment handling
* No database integration

---

# Future Improvements

* Multi-page website support
* Advanced AI UI generation
* User authentication
* Database integration
* Dashboard for managing generated websites
* Real-time deployment tracking
* More template categories

---

# Conclusion

This architecture enables a complete AI-driven workflow for website generation through WhatsApp while maintaining modularity, scalability, and deployment automation.
