# 🎮 AI-Powered Web App and Game Generator

An intelligent application that generates and runs fully functional Python games such as Snake, Pong, and Tic-Tac-Toe from a simple text description.

## 🚀 Overview

This project allows users to generate small applications or games by providing a text prompt. The system sends the prompt to an n8n workflow, processes it through an LLM, and returns Python code that is executed automatically inside a Streamlit interface.

## ✨ Features

- **Text to App**: Convert natural language prompts into runnable Python code.  
- **Instant Execution**: Generated games launch immediately.  
- **Error Handling**: Automatically captures and displays crash logs.  
- **No Coding Required**: Works even if you have no programming experience.  

## 🏗️ System Architecture

1. **User Input**: Enter any prompt in Streamlit (example: “Create a Snake game”).  
2. **Webhook Trigger**: Streamlit forwards the prompt to an n8n Webhook.  
3. **AI Processing**: n8n sends it to an AI Agent (GPT-4, Gemini, etc.) to generate Python code using `pygame` or `tkinter`.  
4. **Response**: n8n returns the raw Python code.  
5. **Execution**: Streamlit writes the code to `Generated_app.py` and runs it with `subprocess`.

## 🛠️ Installation and Setup

### Prerequisites
- Python 3.8 or higher  
- An active n8n Cloud or Self-hosted account  

### 1. Clone the Repository

```bash

 2. Install Dependencies

```bash
pip install -r requirements.txt

Note: This project uses pygame for games and streamlit for the UI.

3. Set Up n8n Workflow

You need a simple workflow to generate Python code. Follow these steps:

Create a Webhook node (POST method).

Connect it to an AI Agent node.

Use the following System Prompt:

You are a Python expert. Generate runnable code using pygame or tkinter based on the user request. Output ONLY the raw code. Do not use markdown blocks.


Connect the AI Agent node to a Respond to Webhook node.

Map the AI output to the JSON response body.

Copy the Production URL of the Webhook.

4. Configure the App

Open app.py and update your webhook URL:

N8N_WEBHOOK_URL = "https://your-n8n-instance.com/webhook/..."

🎮 Usage

Run the Streamlit app:

streamlit run app.py


Enter any prompt, for example:

Create a Tic-Tac-Toe game for two players.


Click Run Game App and start playing.

📂 Project Structure
├── app.py                # Main Streamlit application
├── requirements.txt      # Dependencies
├── Generated_app.py      # Auto-generated game code
└── README.md             # Documentation

🤝 Contributing

If you have ideas for better prompts, more templates, or UI improvements, feel free to open an issue or submit a pull request.




git clone https://github.com/YOUR_USERNAME/AI-Game-Generator.git
cd AI-Game-Generator
