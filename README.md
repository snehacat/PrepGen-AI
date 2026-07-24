# 🧠 PrepGen AI - Intelligent Question Generation Assistant

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> Generate MCQs, Viva Questions, and Interview Questions from any topic or PDF using AI-powered Prompt Engineering

---

## 🎯 Project Name

**PrepGen AI**



Problem It Solves

Students, teachers, and interviewers spend a lot of time creating questions from study material.

This AI automates that process.

Three Core Functions
📌 Function 1 – MCQ Generator

User enters:

Topic or
PDF text

Prompt:

Generate 10 multiple-choice questions with four options and highlight the correct answer.

Output
Q1. What is Prompt Engineering?

A.
B.
C.
D.

Answer: B
Explanation: ...
📌 Function 2 – Viva Question Generator

Prompt:

Generate 10 viva questions with detailed answers based on the uploaded text.

Output

Q1.

What is Retrieval-Augmented Generation?

Answer:
...
📌 Function 3 – Interview Question Generator

Prompt

Generate interview questions of Easy, Medium and Hard difficulty with answers.

Output

Easy

Medium

Hard

Answer

Now notice something.

The input remains the same.

The prompt changes.

The output changes completely.

This is exactly what prompt engineering is about.

The Prompt Engineering Part

Your mentor asks for 3 prompts for each function.

That's where this project shines.

Function 1

MCQ Generator

Prompt 1
Generate 10 MCQs with answers.
Prompt 2
Generate 15 conceptual MCQs suitable for undergraduate students.
Prompt 3
Generate difficult MCQs with explanations for every answer.

Notice how each prompt changes:

Number
Audience
Difficulty
Explanation

You can compare the outputs.

Function 2

Viva Generator

Prompt 1

Generate 10 viva questions.

Prompt 2

Generate viva questions that test conceptual understanding.

Prompt 3

Generate viva questions with follow-up questions and model answers.

Again, each prompt leads to a different style of output.

Function 3

Interview Generator

Prompt 1

Generate HR interview questions.

Prompt 2

Generate technical interview questions.

Prompt 3

Generate scenario-based interview questions with ideal answers.
This is the analysis you'll write

Instead of saying

Prompt 1 is better.

You'll explain why.

For example:

Prompt	Output Analysis
Generate 10 MCQs	Basic factual questions.
Generate conceptual MCQs	Tests understanding rather than memorization.
Generate difficult MCQs with explanations	Produces higher-quality questions and explains the reasoning, making it better for revision.

Do the same for the other two functions.

This demonstrates that prompt wording directly affects the quality and usefulness of the AI's response, which is the key lesson of prompt engineering.

Features to add
📄 Paste text or upload PDF
🎯 Select Question Type (MCQ / Viva / Interview)
📊 Difficulty Level (Easy / Medium / Hard)
🔢 Number of Questions
💾 Download as TXT or PDF
👍 Feedback ("Was this helpful?")
Why this is perfect for your internship

Because it checks every requirement naturally:

Internship Requirement	QuizForge AI
AI Assistant	✅ Yes
3 Distinct Functions	✅ MCQ, Viva, Interview
3 Prompts per Function	✅ Easy to demonstrate
Prompt Analysis	✅ Directly compare outputs from different prompts
User Interface	✅ Flask or Streamlit
Feedback Mechanism	✅ Yes/No or rating stored in a file
Practical Use Case	✅ Students, teachers, trainers, interview preparation
One suggestion to make it even more impressive

Instead of asking users to choose only MCQ, Viva, or Interview, add a "Difficulty" dropdown:

Easy
Medium
Hard

Now your prompt can dynamically include:

"Generate 10 hard-level interview questions with concise model answers based only on the uploaded content."

This shows that your application doesn't just send a fixed prompt—it constructs prompts dynamically based on user choices, which is a strong demonstration of prompt engineering. That small addition can make your explanation to the mentor much stronger while keeping the project simple to build.

So now tell me the Readme of PrepGen which contains eveything from folderstructure till what it is doing ,how why, and output must be...I will ask kiro to generate a simple version


I think this has the potential to become a really strong internship project because it's:

Small enough to finish in 1–2 days.
Clearly demonstrates prompt engineering.
Produces visible, useful outputs.
Easy to explain in a demo.

Here's a README specification that you can give to Kiro.

🧠 PrepGen AI - Intelligent Question Generation Assistant

Generate MCQs, Viva Questions, and Interview Questions from any topic or uploaded PDF using AI-powered Prompt Engineering.






📚 What is PrepGen AI?

PrepGen AI is an AI-powered Question Generation Assistant designed to help students, teachers, interviewers, and recruiters instantly generate high-quality questions from study material.

Instead of manually creating questions, users simply provide a topic or upload a PDF, select the type of questions they need, and the AI generates well-structured questions along with answers.

The project demonstrates how Prompt Engineering can guide an AI model to generate different outputs from the same input.

🎯 Problem Statement

Creating quality assessment material is time-consuming.

Students need practice questions.

Teachers need MCQs.

Interviewers need technical questions.

Recruiters need screening questions.

PrepGen AI automates this process using Large Language Models.

💡 Solution

PrepGen AI analyzes user input and dynamically constructs optimized prompts for an AI model.

Based on user selection, it generates

Multiple Choice Questions
Viva Questions
Interview Questions

with answers.

🚀 Features
✅ MCQ Generator

Generate objective questions with

Four options
Correct answer
Explanation
✅ Viva Question Generator

Generate

Conceptual questions
Model answers
Follow-up viva questions
✅ Interview Question Generator

Generate

HR Questions
Technical Questions
Scenario-Based Questions

with ideal answers.

✅ Difficulty Levels
Easy
Medium
Hard
✅ Custom Number of Questions

Generate

5
10
20
Custom

questions.

✅ PDF Support

Upload study material.

AI extracts text and generates questions from document content.

✅ Feedback System

After generation

User selects

👍 Helpful

👎 Not Helpful

Feedback is stored inside

feedback.csv
🏗 Project Architecture
                 +------------------+
                 |     User         |
                 +--------+---------+
                          |
                          v
                  Flask Web Interface
                          |
        +-----------------+-----------------+
        |                 |                 |
        v                 v                 v
   MCQ Generator     Viva Generator   Interview Generator
        |                 |                 |
        +-----------------+-----------------+
                          |
                  Prompt Builder Engine
                          |
                          v
                  Groq / OpenAI LLM
                          |
                          v
                  Generated Questions
                          |
                          v
                Display + Feedback Logger
📂 Folder Structure
PrepGen-AI/

│

├── app.py
├── prompt_engine.py
├── pdf_reader.py
├── feedback.py
├── requirements.txt
├── README.md
├── feedback.csv
├── .env
│
├── uploads/
│      sample.pdf
│
├── templates/
│      index.html
│
├── static/
│      style.css
│      script.js
│
├── outputs/
│      generated_questions.txt
│
└── screenshots/
       home.png
       output.png
⚙ Technologies Used

Frontend

HTML
CSS
JavaScript

Backend

Flask

AI

Groq API
OpenAI API

PDF Processing

PyMuPDF

Python Libraries

python-dotenv
requests
pandas
🔄 Workflow

Step 1

User uploads PDF

OR

Enters topic.

↓

Step 2

Select

MCQ
Viva
Interview

↓

Step 3

Select

Easy

Medium

Hard

↓

Step 4

Select

Number of Questions

↓

Step 5

Prompt Builder creates optimized prompt.

↓

Step 6

Prompt sent to LLM.

↓

Step 7

AI generates questions.

↓

Step 8

User gives feedback.

↓

Step 9

Feedback saved.

🧠 Prompt Engineering

The same input can generate completely different outputs depending on the prompt.

Function 1 — MCQ Generator
Prompt 1

Generate 10 MCQs with answers.

Prompt 2

Generate conceptual MCQs suitable for undergraduate students.

Prompt 3

Generate difficult MCQs with detailed explanations.

Function 2 — Viva Generator
Prompt 1

Generate 10 viva questions.

Prompt 2

Generate conceptual viva questions.

Prompt 3

Generate viva questions with follow-up questions and model answers.

Function 3 — Interview Generator
Prompt 1

Generate HR interview questions.

Prompt 2

Generate technical interview questions.

Prompt 3

Generate scenario-based interview questions with ideal answers.

📊 Prompt Analysis

Different prompts generate different styles of questions.

Prompt	Result
Simple Prompt	Basic factual questions
Detailed Prompt	Conceptual questions
Prompt with explanations	High-quality learning material
Prompt with difficulty	Questions based on selected level

This demonstrates how Prompt Engineering directly influences AI output.

📸 Expected Output
Home Page
Upload PDF

OR

Enter Topic

Question Type

Difficulty

Number of Questions

Generate
Generated Output
Question 1

Options

Answer

Explanation

------------------------

Question 2

Options

Answer

Explanation
Feedback
Was this helpful?

👍 Yes

👎 No
▶ Installation
git clone https://github.com/yourusername/prepgen-ai.git

cd prepgen-ai

pip install -r requirements.txt

python app.py
🎯 Future Enhancements
Bloom's Taxonomy based questions
Export as PDF
Export as DOCX
Flashcard generation
Difficulty prediction
Topic-wise quizzes
Multi-language support
Voice input
👨‍💻 Use Cases
Students preparing for exams
Teachers creating assessments
College faculty
Interview preparation
Corporate training
Competitive exam practice
📜 License

MIT License

One improvement I'd make before generating the code

Rather than asking users to upload only PDFs, allow them to choose either:

Enter a topic (e.g., "Operating Systems")
Paste text
Upload a PDF