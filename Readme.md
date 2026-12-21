# Project Setup Guide: Local Ollama Integration with Gemma 4

Welcome to this guide! This walkthrough will take you from zero to a running application that connects to a local Large Language Model (LLM) running via Ollama using Python. We will use VSCode and leverage AI assistance (like Gemma) to guide us through every step.

This guide is structured to ensure you understand *why* you are doing each step, not just *what* to type.

## 🚀 Phase 1: Project Initialization & Environment Setup

Before writing any code, we must establish a clean, isolated, and organized workspace.

### 1. Create Project Directory
First, create a dedicated folder for this entire project. This keeps your dependencies separate from other Python work.

*   **Action:** Open your terminal/command prompt.
*   **Command Example:**
    ```bash
    mkdir ollama-gemma-app
    cd ollama-gemma-app
    ```

### 2. Create and Activate Virtual Environment
Virtual environments are crucial. They ensure that the libraries we install for this project do not interfere with other Python projects on your computer.

*   **Action (Creation):** Create the environment inside your new folder.
    ```bash
    python3 -m venv venv
    ```
*   **Action (Activation):** You must activate it every time you start working on the project.
    *   **On macOS/Linux:**
        ```bash
        source venv/bin/activate
        ```
    *   **On Windows (Command Prompt):**
        ```bash
        venv\Scripts\activate.bat
        ```
    *   *(Your terminal prompt should now start with `(venv)`)*

## 🛠️ Phase 2: Development Environment Configuration (VSCode)

We will use Visual Studio Code (VSCode) because of its excellent integration for AI coding assistance.

### 1. Install Essential Extensions
Open VSCode and install the following extensions:
*   **Continue:** This plugin allows you to chat with and generate code using various LLMs directly within your editor.

### 2. Configure Ollama and Model Selection
This step links the code generation capability (Continue) to your local LLM service (Ollama).

1.  **Verify Ollama:** Ensure the Ollama service is actively running in the background.
2.  **Model Check:** Ensure you have pulled the required model:
    ```bash
    ollama pull gemma4:latest
    ```
3.  **Continue Plugin Setup:** Navigate to the Continue plugin settings. You must configure it to use **Local Ollama** as the provider, pointing it to the standard local address (`http://localhost:11434`). Confirm that `gemma4:latest` is selected as the active model within the plugin settings.

## ⚙️ Phase 3: Implementation Steps (Using AI Assistance)

Now we generate the necessary structure. Remember: **Do not copy the final code yet; follow these steps to *ask* the AI to generate it.**

### 1. Dependency Management (`requirements.txt`)
We need to list the external Python libraries required.

*   **AI Prompting Strategy:** Open a dedicated file named `requirements.txt` in the project folder. Select Agent mode in Continue plug-ib. Use the Continue prompt it with something like: For a simple Python script that interacts with the Ollama API to generate text, what is the minimal set of Python libraries I need? Please format the output only as text suitable for a requirements.txt file. Click Apply and save the file.

### 2. Core Application Code Generation (`app.py`)
This is the main script that houses the logic.

*   **AI Prompting Strategy:** Create an empty file named `app.py`. Use the Continue chat feature and provide a very detailed prompt (like the one summarizing this guide, but asking the AI to generate the *code*). **Example prompt:** *"Generate a complete, runnable Python script named 'app.py' using the `ollama` client. The script must define a function that takes a model name, a prompt string, and an optional host. It should connect to Ollama at `http://localhost:11434`, call `client.generate()`, and print the resulting response clearly. Include a main block that demonstrates calling this function with hardcoded values for `gemma4:latest` and a sample prompt."*
pwd


## ▶️ Phase 4: Execution and Testing

Once you are confident in the code generated in `app.py` and the dependencies listed in `requirements.txt`, it's time to run it.

### 1. Install Dependencies
Ensure your virtual environment (`(venv)`) is still active. Install the required libraries using the file you just created.

*   **Terminal Command:**
    ```bash
    pip install -r requirements.txt
    ```

### 2. Run the Application
Execute the main Python file.

*   **Terminal Command:**
    ```bash
    python app.py
    ```

### 3. Reviewing the Results
*   **Successful Output:** If everything worked, the terminal output should show the prompt being sent, followed by the model's response clearly demarcated.
*   **Troubleshooting:**
    *   If you see connection errors, check if Ollama is running and if the host/port in `app.py` is correct.
    *   If the model name is wrong, check if you ran `ollama pull gemma4:latest`.