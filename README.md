
````markdown
# 🤖 Chatbot using LangChain and Streamlit

This is a simple chatbot application built with **Streamlit** and **LangChain**.  
It allows users to interact with an AI assistant powered by OpenAI's models (`gpt-3.5-turbo`, `gpt-4`).  
The chatbot provides clear, detailed, and well-structured answers while maintaining a conversation history.

---

## 🚀 Features
- Streamlit-based interactive UI with **chat interface**
- Sidebar for **API key** input and **model selection**
- Persistent **conversation memory** using LangChain
- **Clear Chat** option to reset the conversation
- Modular and extendable for future enhancements

---

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/taahashahzad/chatbot-using-streamlit.git
   cd chatbot-using-streamlit
````

2. **Create and activate a virtual environment**:

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # On Linux/Mac
   .venv\Scripts\activate      # On Windows
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Usage

1. Run the Streamlit app:

   ```bash
   streamlit run main.py
   ```

2. Open the app in your browser (usually at `http://localhost:8501`).

3. Enter your **OpenAI API Key** in the sidebar.

4. Choose a model (`gpt-3.5-turbo` or `gpt-4`) and start chatting!

---

## 📂 Project Structure

```
.
├── main.py              # Main Streamlit application
├── requirements.txt     # Project dependencies
├── README.md            # Documentation
├── pyproject.toml       # Optional project metadata
├── uv.lock              # Dependency lock file
└── .venv/               # Virtual environment (ignored by Git)
```

---

## 📦 Dependencies

The following libraries are used in this project:

* `streamlit`
* `langchain`
* `langchain-openai`
* `langchain-community`
* `python-dotenv`

All dependencies are listed in **requirements.txt**.

---

## 🧑‍💻 Example Prompt

Type a message in the chat input:

```
Explain recursion with a simple Python example.
```

The assistant will respond with a step-by-step explanation.

---

## 🧹 Resetting the Chat

Click on **"Clear Chat"** in the sidebar to reset the chat history.

---

## 📜 License

This project is licensed under the **MIT License**. Feel free to use and modify it.

---

## 🙌 Acknowledgements

* [LangChain](https://www.langchain.com/) for building conversational AI pipelines
* [Streamlit](https://streamlit.io/) for the interactive UI
* [OpenAI](https://platform.openai.com/) for the GPT models

```

---



