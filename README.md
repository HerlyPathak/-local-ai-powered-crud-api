# Local AI-Powered CRUD API

**Developed by:** Herly Pathak

## Project Description

This project is a REST API developed using Python and FastAPI. It provides CRUD operations for managing notes using an SQLite database and integrates a locally running Llama 3.2 AI model through Ollama.

The application also runs as a Linux background service using systemd.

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

- Create, read, update and delete notes.
- Ask questions using a locally running AI model.
- Save AI questions and answers in the database.
- View AI conversation history.
- Automatically restart the API service if it stops.

## API Endpoints

Method        Endpoint                 Description 

  GET         /                        Check API status 
  POST        /notes                   Create a note 
  GET         /notes                   Get all notes 
  GET         /notes/{note_id}         Get a particular note 
  PUT         /notes/{note_id}         Update a note 
  DELETE      /notes/{note_id}         Delete a note 
  POST        /ai/ask                  Ask the local AI model 
  GET         /ai/history              View saved AI conversations 

## AI Model Used

**Llama 3.2 through Ollama**

Llama 3.2 was selected because it can run locally on the computer without requiring a paid external AI API.

## How to Run

1. Create and activate a Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Make sure Ollama is installed and the Llama 3.2 model is available:

```bash
ollama list
```

4. Start the API:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

5. Open the API documentation:

`http://localhost:8000/docs`

## Linux Service Management

The API is configured to run in the background using systemd.

Check service status:

```bash
sudo systemctl status local-ai-api
```

View service logs:

```bash
sudo journalctl -u local-ai-api -n 30 --no-pager
```

## Problem Faced and Solution

**Problem:** The `.gitignore` file appeared as hidden while uploading files through GitHub.

**Solution:** The file was added separately using GitHub's upload process, and it became visible in the repository.

## Screenshots

The screenshots folder contains proof of the project setup and working features:

1. Ollama installation and model verification.
2. CRUD API operations.
3. AI question and answer.
4. Saved AI conversation history.
5. Systemd service status after automatic restart.
6. Systemd journal logs.

