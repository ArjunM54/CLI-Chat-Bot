# CLI-Chat-Bot
# 🤖 CLI AI Chatbot

A simple command-line AI chatbot built using **Python, Ollama, and Gemma 3**. It generates streaming responses and maintains conversation history, allowing users to have continuous conversations with a locally running AI model.

## 🚀 Features

- 💬 **AI Conversation:** Interact with Gemma 3 using Ollama.
- ⚡ **Streaming Responses:** Receive responses in real time as they are generated.
- 🧠 **Conversation Memory:** Maintains previous messages during the conversation.
- 💾 **Save History:** Save conversations into a JSON file.
- 🔄 **Reset History:** Clear the current conversation.
- 🖥️ **CLI Interface:** Simple and interactive command-line experience.

## 🛠️ Technologies Used

- Python
- Ollama
- Gemma 3
- JSON

## 📂 Project Structure

```text
CLI-Chatbot/
│
├── main.py
├── Response.py
├── chat_history.json
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/ArjunM54/CLI-Chat-Bot.git
```

### 2. Navigate to the project directory

```bash
cd CLI-Chat-Bot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Ollama

Download and install Ollama from:

https://ollama.com/

### 6. Download the Gemma 3 model

```bash
ollama pull gemma3:latest
```

### 7. Install Python dependency

```bash
pip install ollama
```

## ▶️ Run the Chatbot

```bash
python main.py
```

## ⌨️ Available Commands

| Command | Description |
|---|---|
| `/save` | Save conversation history to JSON |
| `/reset` | Clear conversation history |
| `/exit` | Exit the chatbot |
| `bye` | Exit the chatbot |

## 🧠 How It Works

1. The user enters a message through the CLI.
2. Python sends the conversation history to Ollama.
3. Gemma 3 processes the conversation.
4. The chatbot receives the response as streaming chunks.
5. The complete response is added to conversation history.
6. Users can save their conversation as a JSON file.

## 🎯 Learning Objectives

This project helped me understand:

- Integrating local LLMs using Ollama.
- Working with chat messages and system prompts.
- Implementing streaming AI responses.
- Managing conversation history using Python lists and dictionaries.
- Saving data using JSON serialization.
- Building modular Python applications.

## 🔮 Future Improvements

- Load previously saved conversations.
- Add conversation export options.
- Implement multiple AI model support.
- Add a graphical user interface.
- Improve error handling.

## 👨‍💻 Author

**Arjun M**

Aspiring AI Engineer | Building with AI, ML & Code

GitHub: https://github.com/ArjunM54

---

⭐ If you find this project interesting, feel free to star the repository!
## 📸 Project Demo

Here is a preview of my CLI AI Chatbot running locally:

![CLI Chatbot Demo](images/chatbot-demo.png)
