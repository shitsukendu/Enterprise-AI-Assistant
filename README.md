# 🌿 Enterprise AI Knowledge Assistant

An AI-powered knowledge assistant that lets users upload PDF documents,
ask questions about their content, and receive context-aware answers
using Retrieval-Augmented Generation (RAG).

**Live Demo:** [Open the Streamlit App](https://enterprise-ai-assistant-9jc6ujm4pbwsrcsedmzwet.streamlit.app/)

------------------------------------------------------------------------

## 🚀 Live Demo

Try the application: [Enterprise AI Knowledge
Assistant](https://enterprise-ai-assistant-9jc6ujm4pbwsrcsedmzwet.streamlit.app/)

Replace the placeholder URLs above with your actual GitHub repository
and Streamlit app links.

## 📸 Screenshots

Create a folder named `screenshots` in the project root and add your six
screenshots using these filenames.

### 1. Registration -- Create New Account

![Registration Page](screenshots/01-registration.png)

### 2. Overview

![Overview Page](screenshots/02-overview.png)

### 3. AI Workspace

![AI Workspace](screenshots/03-ai-workspace.png)

### 4. Knowledge Library

![Knowledge Library](screenshots/04-knowledge-library.png)

### 5. Chat History

![Chat History](screenshots/05-chat-history.png)

### 6. Profile & Settings

![Profile and Settings](screenshots/06-profile-settings.png)

------------------------------------------------------------------------

## ✨ Features

-   **User Authentication:** Registration and login with JWT-based
    authentication.
-   **PDF Upload:** Upload PDF documents to the knowledge library.
-   **Document Processing:** Extract text from PDFs and split it into
    manageable chunks.
-   **Semantic Search:** Generate embeddings and retrieve relevant
    document chunks.
-   **AI-Powered Answers:** Generate context-aware responses using the
    Groq API and RAG pipeline.
-   **Knowledge Library:** Manage uploaded documents.
-   **Chat History:** Review previous conversations.
-   **Profile & Settings:** View account information and application
    settings.
-   **Cloud Deployment:** Streamlit frontend, FastAPI backend, and
    PostgreSQL database hosted in the cloud.

## 🧰 Technology Stack

  Area                  Technology
  --------------------- ---------------------------
  Frontend              Streamlit
  Backend               FastAPI
  Database              PostgreSQL (Neon)
  ORM                   SQLAlchemy
  Database Migrations   Alembic
  Authentication        JWT
  LLM API               Groq
  Embeddings            FastEmbed
  PDF Processing        PyPDF
  Frontend Hosting      Streamlit Community Cloud
  Backend Hosting       Render

## 🧠 How It Works

1.  A user creates an account and logs in.
2.  The user uploads a PDF document.
3.  The backend extracts the document text and splits it into chunks.
4.  FastEmbed generates embeddings for the text chunks.
5.  When the user asks a question, the application retrieves relevant
    chunks from the stored document data.
6.  The retrieved context is sent to the Groq API to generate an answer.
7.  The answer and conversation are shown in the AI Workspace and Chat
    History.

## 🏗️ Project Architecture

``` text
                 User / Browser
                       |
                       v
              Streamlit Frontend
             (Streamlit Community Cloud)
                       |
                    HTTP API
                       |
                       v
                FastAPI Backend
                    (Render)
                  /         \
                 v           v
          PostgreSQL       RAG / AI Pipeline
             (Neon)        FastEmbed + Groq
```

## 📁 Project Structure

``` text
EnterpriseAI/
├── app/                    # FastAPI backend
│   ├── core/               # Configuration and security
│   ├── db/                 # Database connection and sessions
│   ├── models/             # SQLAlchemy models
│   ├── schemas/            # Pydantic schemas
│   ├── routers/            # API routes
│   └── services/           # Business logic and RAG services
├── frontend/
│   └── app.py              # Streamlit application
├── migrations/             # Alembic database migrations
├── tests/                  # Backend tests
├── screenshots/            # Application screenshots
├── requirements.txt
├── alembic.ini
└── .gitignore
```

> This is a high-level overview. Some folders or filenames may differ in
> your repository.

## ⚙️ Run Locally

### 1. Clone the repository

``` bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd EnterpriseAI
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

``` powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

``` bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

``` env
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=your_database_host
DB_PORT=5432
DB_NAME=your_database_name

JWT_SECRET_KEY=your_long_random_secret_key
GROQ_API_KEY=your_groq_api_key
```

**Important:** Never commit `.env` or expose database passwords, JWT
secrets, or API keys publicly. Keep `.env` in `.gitignore`.

### 5. Run database migrations

``` bash
alembic upgrade head
```

### 6. Start the FastAPI backend

``` bash
python -m uvicorn app.main:app --reload
```

API documentation: `http://127.0.0.1:8000/docs`

### 7. Start the Streamlit frontend

Open another terminal, activate the virtual environment, and run:

``` bash
python -m streamlit run frontend/app.py
```

## 🔐 Environment Variables

  Variable           Description
  ------------------ -------------------------------------------
  `DB_USER`          PostgreSQL database username
  `DB_PASSWORD`      PostgreSQL database password
  `DB_HOST`          PostgreSQL database hostname
  `DB_PORT`          PostgreSQL database port
  `DB_NAME`          PostgreSQL database name
  `JWT_SECRET_KEY`   Secret used to sign authentication tokens
  `GROQ_API_KEY`     API key used to access the Groq API

For cloud deployment, configure secrets in the hosting platforms. Do not
put real credentials in this README.

## ☁️ Deployment

-   **Frontend:** Streamlit Community Cloud
-   **Backend:** Render
-   **Database:** Neon PostgreSQL

**Project Links**

-   GitHub Repository: [Enterprise AI Knowledge
    Assistant](YOUR_GITHUB_REPOSITORY_URL)
-   Live Application: [Open Live Demo](https://enterprise-ai-assistant-9jc6ujm4pbwsrcsedmzwet.streamlit.app/)

## 🛣️ Future Improvements

-   Add support for more document formats.
-   Improve document search and retrieval.
-   Add richer document-management capabilities.
-   Improve monitoring, logging, and deployment reliability.
-   Add more evaluation and automated tests for RAG responses.

## 👨‍💻 Author

**SUKENDU SHIT**

-   Linkedin: [Linkedin Profile](https://www.linkedin.com/in/sukendu-shit-825203283/)

------------------------------------------------------------------------

*Built with ❤️ using FastAPI, Streamlit, PostgreSQL, and Generative AI.*
