# Local AI-Powered CRUD API

## Project Description
This project is a REST API developed using FastAPI, Python, SQLite, and Ollama. It provides CRUD operations for notes and integrates a locally running Llama 3.2 AI model.

## Technologies Used
- Python
- FastAPI
- SQLite
- SQLAlchemy
- Ollama
- Llama 3.2
- HTTPX
- Linux systemd

## Features
- Create, Read, Update, and Delete notes.
- Ask questions using a local AI model.
- Save AI questions and answers in the database.
- View AI conversation history.
- Run the API as a background systemd service.
- Automatic service restart after failure.

## How to Run

1. Create and activate a virtual environment.
2. Install dependencies:

   pip install -r requirements.txt

3. Start Ollama and make sure the Llama 3.2 model is available:

   ollama run llama3.2

4. Start the API:

   uvicorn app.main:app --host 0.0.0.0 --port 8000

5. Open the API documentation:

   http://localhost:8000/docs
