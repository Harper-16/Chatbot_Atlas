# Atlas — Offline AI Chatbot

```
      ___  _______ _            _
     / _ \|__   __| |          | |
    / /_\ \  | |  | | ___   ___| | __
    |  _  |  | |  | |/ _ \ / __| |/ /
    | | | |  | |  | | (_) | (__|   <
    \_| |_/  |_|  |_|\___/ \___|_|\_\

        Atlas — Local Offline AI Assistant
```

Atlas is a lightweight **offline AI chatbot** built using **Python** and **GPT4All**.

This project demonstrates how conversational AI similar to ChatGPT can run locally on a computer without requiring internet access. Atlas processes user input and generates responses using a local AI language model.

---

## Badges

![Python](https://img.shields.io/badge/Python-3.x-blue)
![AI](https://img.shields.io/badge/AI-Local%20LLM-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Project Overview

Most modern AI chatbots rely on powerful cloud servers. Atlas explores how a chatbot can operate fully offline by running a language model locally on a computer.

The chatbot works through a simple terminal interface where users type messages and receive AI-generated responses.

Key characteristics of Atlas include:

- Offline AI processing  
- Local language model inference  
- Real-time conversational responses  
- Lightweight design  

This project demonstrates the fundamentals of **local conversational AI systems**.

---

## Features

- Fully offline AI chatbot  
- Local language model execution  
- Simple terminal-based interface  
- Fast response generation  
- Easy setup  

---

## Technologies Used

- Python  
- GPT4All  
- Orca Mini Language Model  

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/atlas-ai-chatbot.git
cd atlas-ai-chatbot
```

### 2. Install Dependencies

```bash
pip install gpt4all
```

---

## Demonstration

Example interaction with Atlas:

```
You: What is artificial intelligence?
```

```
Atlas: Artificial intelligence is a branch of computer science focused on creating systems capable of performing tasks that normally require human intelligence.
```

Another example:

```
You: Explain gravity in simple terms.
```

```
Atlas: Gravity is the force that pulls objects toward each other. It keeps planets in orbit and causes objects to fall toward the Earth.
```

Atlas continues responding until the user exits the program.

---

## How Atlas Works

Atlas operates through the following process:

1. The program loads a local AI language model.
2. A chat session is created.
3. The user enters a message through the terminal.
4. The message is processed by the AI model.
5. The model generates a response.
6. The response is displayed to the user.

This process repeats until the user exits the chatbot.

---

## Project Structure

```
atlas-ai-chatbot
│
├── chatbot.py
├── README.md
└── requirements.txt
```

---

## Future Improvements

Possible improvements for Atlas include:

- Voice input using speech recognition  
- Text-to-speech responses  
- Conversation memory system  
- Running on devices such as Raspberry Pi  

---

## License

This project is released under the MIT License.
