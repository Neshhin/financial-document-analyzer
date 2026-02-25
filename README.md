# Financial Document Analyzer - Fixed & Enhanced

A professional, robust financial document analysis system using CrewAI, FastAPI, Google Gemini, and SQLite.

## 🐛 Bugs Found & Resolutions

During the debugging process, several critical issues were identified and resolved to make the system production-ready:

1.  **Undefined Variable Crashes**: 
    - *Bug*: Standard variables like `llm` and `Pdf` were referenced in `agents.py` and `tools.py` without being initialized.
    - *Fix*: Implemented a robust `get_llm()` factory function and properly imported and initialized all dependencies.
2.  **Incorrect CrewAI Attribute**: 
    - *Bug*: Agents were defined with a `tool` attribute, which CrewAI does not recognize (it expects `tools`).
    - *Fix*: Updated all agent definitions to use the correct `tools` list.
3.  **Broken PDF Parsing**: 
    - *Bug*: The original PDF reading logic was primitive and often failed to extract text from complex financial layouts.
    - *Fix*: Integrated `PyPDFLoader` from `langchain-community`, which provides reliable text extraction and cleaning for multi-page documents.
4.  **Synchronous Analysis Block**: 
    - *Bug*: The original API ran analysis synchronously, causing timeouts for larger documents.
    - *Fix*: Re-architected the system to use a **Queue Worker Model** via FastAPI `BackgroundTasks`.
5.  **UTF-8 Encoding Issues**:
    - *Bug*: The `.env` file was causing `UnicodeDecodeError` on certain Windows configurations.
    - *Fix*: Forced UTF-8 encoding for all environment file operations.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Google Gemini API Key (Preferred) or OpenAI API Key

### Installation
1. **Clone the repository and install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   Create a `.env` file in the root directory:
   ```env
   # Set to false for real API analysis
   FORCE_MOCK=false

   # Required for Gemini support (gemini-2.0-flash / gemini-2.5-flash)
   GEMINI_API_KEY=your_gemini_api_key_here

   # Optional OpenAI support
   OPENAI_API_KEY=your_openai_key_here
   ```

---

## 🛠 Usage & API Documentation

### 1. Start the Server
```sh
python main.py
```
The server will start at `http://localhost:8000`.

### 2. Available Endpoints

#### `POST /analyze`
Uploads a financial document and starts a background analysis task.
- **Parameters**: 
  - `file`: (UploadFile) The PDF document.
  - `query`: (Form data, Optional) Specific focus area for analysis.
- **Returns**: A JSON object containing the `task_id`.

#### `GET /result/{task_id}`
Retrieves the status and result of a specific analysis.
- **Response**:
  - `status`: "pending" or "completed".
  - `analysis`: The full AI-generated financial report (if completed).
  - `filename`: Original name of the processed file.

#### `GET /`
Health check endpoint to ensure the API is live.

### 3. Verification Test
You can run the automated test script to verify the end-to-end flow:
```sh
python test_analyzer.py
```

---

## 🏗 Project Architecture
- **CrewAI**: Orchestrates multiple specialized agents (Analyst, Verifier, Risk Expert, Advisor).
- **FastAPI**: Provides the asynchronous web interface.
- **SQLite**: Persistently stores analysis results in `data/results.db`.
- **LangChain**: Handles the LLM interaction and document loading.

---

## ⚠️ Troubleshooting
- **Port Conflict (Errno 10048)**: If the server fails to start, use `taskkill /F /IM python.exe` in PowerShell to clear any stuck background processes.
- **Quota Errors (429)**: Ensure your Gemini/OpenAI key has active credits. Use `FORCE_MOCK=true` in `.env` to test the API plumbing without hitting the AI.
