# Pinaka-GPT: Offline AI Utility

Pinaka-GPT is a production-ready, offline-first AI utility designed for Windows, leveraging the power of local AI models through the Microsoft AI Foundry. Built with a clean architecture and a modern user interface, it provides a suite of AI-powered tools for everyday tasks.

## 🚀 Features

Pinaka-GPT offers 7 distinct features, each in its own tab:

1.  **Small LLM Chat**: A simple chat interface to interact with a local language model like Phi-4 Mini.
2.  **Text Summarization**: Summarize long pieces of text quickly and efficiently.
3.  **File Summarization**: Upload a text file and get a concise summary of its content.
4.  **Translation**: Translate text between different languages.
5.  **Image-to-Text Summary**: Upload an image, and Pinaka-GPT will use OCR to extract the text and then summarize it.
6.  **Code Explainer**: Paste a code snippet and get a detailed explanation of what it does.
7.  **RAG with External Files**: Upload your own documents and ask questions about their content using a local Retrieval-Augmented Generation (RAG) pipeline.

## 🏗️ Architecture

Pinaka-GPT is built using a **Clean Architecture** with **CQRS (Command Query Responsibility Segregation)**. This ensures a strong separation of concerns, making the application easy to maintain, test, and extend.

### Folder Structure

```
pinaka-gpt/
├── app.py                  # Main Flask application
├── config.py               # Centralized configuration for models and features
├── application/            # Core business logic (CQRS handlers)
│   ├── features/
│   │   ├── small_llm_chat/
│   │   ├── ... (other features)
│   └── __init__.py
├── domain/                 # Domain models and entities
│   ├── models/
│   │   ├── entities.py
│   └── __init__.py
├── infrastructure/         # External services (AI, OCR, Embeddings)
│   ├── ai/
│   ├── embeddings/
│   └── ocr/
├── interfaces/             # API controllers (Flask routes)
│   └── controllers/
└── ui/                     # Frontend (HTML, CSS, JS)
    ├── static/
    └── templates/
```

### CQRS Implementation

-   **Commands**: Used for actions that change the state of the system (e.g., creating data). In this application, command handlers are placeholders for future database integration.
-   **Queries**: Used for actions that read data from the system (e.g., getting a summary, performing inference). Query handlers contain the logic to interact with AI models and other services.

Each feature in the `application/features` directory has its own `commands.py` and `queries.py` file, isolating the logic for that specific use case.

## 🧩 Model Management

All AI models are configured in the `config.py` file. This allows you to easily swap models without changing any application code.

### How to Swap Models

1.  Open `pinaka-gpt/config.py`.
2.  In the `MODELS` dictionary, add or modify a model's configuration (e.g., `model_path`, `api_base`).
3.  In the `FEATURE_CONFIG` dictionary, update the `default_model` for any feature to the key of the model you want to use.

## ⚙️ AI Integration

### OCR with Windows OCR

The "Image-to-Text Summary" feature uses the built-in **Windows OCR API**. The `WindowsOcrService` in the `infrastructure/ocr` directory contains the logic to interact with this API. 

**Note:** To use this feature, you will need to install the `winsdk` package (`pip install winsdk`). This package requires **Microsoft Visual Studio** with the "C++ desktop development" workload and **CMake** to be installed on your system.


### Phi-4 Mini and Local Models

The application is designed to work with local models like **Phi-4 Mini** through the **Microsoft AI Foundry Local API**. The `LLMService` expects a local server compatible with the OpenAI API format (which the AI Foundry provides) running at the `api_base` URL specified in `config.py`.

## ධ How to Run Locally

1.  **Prerequisites**:
    *   Python 3.8+
    *   Flask (`pip install Flask`)
    *   A local AI model server (like Microsoft AI Foundry) running and configured in `config.py`.
    *   For OCR, Windows 10/11 and the `winsdk` package (`pip install winsdk`).
    *   For RAG, `sentence-transformers` (`pip install -U sentence-transformers`) and `scikit-learn` (`pip install scikit-learn`).

2.  **Installation**:
    ```bash
    git clone https://github.com/your-username/pinaka-gpt.git
    cd pinaka-gpt
    pip install -r requirements.txt 
    ```
    *(Note: A `requirements.txt` file would need to be created for a real project)*

3.  **Run the Application**:
    ```bash
    python run.py
    ```

4.  Open your browser and go to `http://localhost:5000`.
