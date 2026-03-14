# DocHomie 🩺

DocHomie is a CLI-based AI health triage agent that analyzes user symptoms and provides possible conditions, medication suggestions, dietary advice, and general health recommendations.

This project was built during **Vibe-A-Thon**.

## Features

- Symptom-based AI analysis
- Possible condition prediction
- Medication suggestions (OTC)
- Dietary recommendations
- Risk level assessment
- CLI-based AI agent
- x402 micropayment integration for premium diagnosis

## Tech Stack

- Python
- Groq API (Llama models)
- CLI interface
- x402 payment protocol
- GitHub

## Project Structure
DocHomie
│
├── agent
│ ├── triage_agent.py
│ ├── symptom_parser.py
│ └── risk_assessor.py
│
├── medical
│
├── payment
│
├── utils
│
├── data
│
├── main.py
├── config.py
└── requirements.txt


## How It Works

1. User enters symptoms via CLI
2. DocHomie processes the symptoms
3. AI model analyzes possible conditions
4. Basic preview is shown
5. x402 payment unlocks full diagnosis

## Example
Enter symptoms:
fever, headache, body pain


Output:
Possible Causes
Viral infection
Flu
Medication
Paracetamol
Dietary Advice
Warm fluids