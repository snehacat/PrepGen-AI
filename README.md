# PrepGen AI

A Flask-based AI question generation application that converts a topic, pasted text, or an uploaded PDF into structured MCQs, viva questions, and interview questions using prompt engineering with Groq or OpenAI.

## Overview

PrepGen AI helps students, teachers, and interviewers generate assessment material quickly from source content. Users can provide a topic, paste text, or upload a PDF, then choose the question type, difficulty level, and number of questions.

The app builds a dynamic prompt and sends it to the configured AI provider to return the requested output.

## Why this project exists

This project demonstrates practical prompt engineering. Instead of using one fixed prompt, the application adjusts its prompt based on:

- question type
- difficulty
- number of questions
- optional custom instructions

That makes the project a strong example of AI-assisted content generation with a clean web interface.

## Features

- Topic, manual text, and PDF input support
- MCQ generation with answer options and explanations
- Viva question generation with model answers
- Interview question generation with structured answer guidance
- Difficulty selection: Easy, Medium, Hard
- Custom question count
- Downloadable generated output
- Feedback collection for improvement tracking

## Tech Stack

- Python
- Flask
- PyMuPDF
- Requests
- python-dotenv

## Project Structure

```text
PrepGen/
+-- app.py                 # Flask entry point
+-- prompt_engine.py       # Prompt building and AI request flow
+-- pdf_reader.py          # PDF text extraction
+-- feedback.py            # Feedback CSV handling
+-- requirements.txt       # Python dependencies
+-- .env.example           # Template for environment variables
+-- .gitignore             # Ignore rules for secrets and local artifacts
+-- static/                # Frontend assets
+-- templates/             # HTML templates
+-- uploads/               # Runtime upload folder
+-- outputs/               # Runtime generated output folder
+-- README.md              # Project documentation
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/snehacat/PrepGen-AI.git
cd PrepGen-AI
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example file and add your API key:

```bash
copy .env.example .env
```

Then set one of the following in `.env`:

```env
GROQ_API_KEY=your_api_key_here
# OR
OPENAI_API_KEY=your_api_key_here
```

## Run the Application

```bash
python app.py
```

Open the app in your browser at:

```text
http://127.0.0.1:5000
```

## How it works

1. The user provides a topic, text, or PDF.
2. The backend reads the input content.
3. The chosen question type and difficulty are used to build a structured prompt.
4. The prompt is sent to the configured AI provider.
5. The generated results are displayed in the UI.
6. The output is saved to `outputs/generated_questions.txt`.
7. User feedback is saved to `feedback.csv`.

## Example Output

The app can generate:

- MCQ questions with four options and correct answers
- viva questions with concise model answers
- interview questions with structured answer guidance

## Repository Notes

- The real `.env` file is intentionally ignored and should never be committed.
- The `uploads/` and `outputs/` folders are runtime folders and are kept as lightweight placeholders in Git.
- The project is designed for clean GitHub publishing with minimal generated artifacts.

## Future Improvements

- Export to PDF or DOCX
- Bloom's taxonomy-based question generation
- Better feedback analytics
- Multi-language support
- Voice-based input support

## License

This project is intended for educational and demonstration use.
