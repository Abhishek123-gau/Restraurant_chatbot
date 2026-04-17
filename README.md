# Restaurant Chatbot

<img width="804" height="128" alt="image" src="https://github.com/user-attachments/assets/e13bc0b7-b1eb-4c59-bbd9-ab624405deef" />


A simple AI-powered restaurant chatbot designed to extract order IDs and email addresses from user queries and perform backend actions like order cancellation and sending email notifications.

Leveraging a local Language Model (LLM) through Ollama for natural language understanding, it interacts with users conversationally or can be triggered via a FastAPI backend.

## Architecture & Features
- **Local LLM Integration:** Uses `ollama` with the `qwen2.5:7b` model to parse structured JSON data (`order_id` and `email_id`) out of plain text queries.
- **FastAPI Server:** Provides an endpoint to trigger the orchestration flow.
- **Async Execution:** Utilizes Python's `asyncio` for simulating real-world asynchronous operations like network communication and SMTP servers.
- **Interactive Console:** CLI-based chat loop for terminal usage.

## Folder Structure
- `llm.py`: Configures the prompt and calls the Ollama model to extract information and parse it into a structured Pydantic model.
- `orchestrator.py`: The core logic that manages the user conversation loop, manages history, calls the LLM, and triggers tools.
- `server.py`: A FastAPI server application with CORS enabled containing an endpoint (`/chat`) to process requests.
- `tools.py`: Contains asynchronous dummy/simulated tools `cancel_order` and `send_mail` with built-in random failure simulation.
- `app.py`: Streamlit-based web frontend.
- `Chat.html` / `script.js` / `style.css`: A custom vanilla web UI (HTML/JS/CSS) that communicates with the local FastAPI server.

## Prerequisites

1. **Python 3.8+**
2. **Ollama**: You must have [Ollama](https://ollama.com/) installed and running locally on your machine.
3. Download the specific model used in this application by running:
   ```bash
   ollama pull qwen2.5:7b
   ```

## Installation

1. Clone or navigate to the project repository:
   ```bash
   cd d:\learning\Restaurant_chatbot
   ```

2. Install the required Python packages. You can use standard `pip`:
   ```bash
   pip install fastapi uvicorn pydantic ollama
   ```

## How to Run

There are two primary ways to run and interact with the chatbot:

### 1. Interactive CLI Mode

Run the orchestration file directly to interact with the bot in your terminal. This is the recommended way to test the logic directly:

```bash
python orchestrator.py
```

- You will be prompted with `Homoshapian:`.
- Type your request (e.g., "Cancel my order 12345 and send a confirmation to test@example.com").
- The bot will extract the details, attempt to cancel the order, and send an email.
- Type `exit` or `quit` to end the session.

### 2. FastAPI Server Mode

You can run the web server using `uvicorn`. Note that Cross-Origin Resource Sharing (CORS) is enabled to allow communication from custom local frontends:

```bash
uvicorn server:app --reload
```

Once running, you can access the server at `http://127.0.0.1:8000/`.
- `GET /` : Returns a health check message `{"message": "FastAPI is running"}`
- `POST /chat` : The primary endpoint to interact with the LLM via HTTP. You can send JSON bodies to this endpoint to test the full orchestration loop.
  
  **Test using cURL (Command Prompt):**
  ```cmd
  curl -X POST -H "Content-Type: application/json" -d "{\\"query\\":\\"Cancel my order 12345\\"}" http://127.0.0.1:8000/chat
  ```

  **Test using cURL (PowerShell):**
  ```powershell
  curl.exe -X POST -H "Content-Type: application/json" -d '{"query":"Cancel my order 12345"}' http://127.0.0.1:8000/chat
  ```

- `GET /run-orchestration` : Triggers the traditional orchestrator function. *(Note: Since the orchestrator currently relies on `input()`, triggering this API endpoint from a browser/HTTP client might hang the server as it waits for terminal STDIN. This is intended primarily for backend testing/integration.)*

### 3. Streamlit UI Mode (Frontend)

To run the interactive web-based frontend created using Streamlit:

1. Ensure the `streamlit` package is installed:
   ```bash
   pip install streamlit
   ```

2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

This will start a local server and automatically open a tab in your default web browser where you can interact with the chatbot interface.

### 4. Custom Web UI (HTML/JS Frontend)

Alongside Streamlit, this project provides a vanilla web UI. Since the FastAPI server has CORS enabled, you can run the backend and then simply open the HTML file:

1. Start the FastAPI server (see step 2 above).
2. Open the `Chat.html` file in any modern web browser.
3. The frontend (`script.js` and `style.css`) will automatically communicate with the backend via `http://127.0.0.1:8000/chat`.
