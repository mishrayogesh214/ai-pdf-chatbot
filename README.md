# AI PDF Chatbot

An AI-powered chatbot that allows users to upload PDF files and ask questions about the document.

## Features

- Upload PDF files
- Extract text from PDFs
- Ask questions from documents
- AI-generated responses
- Semantic search

## Tech Stack

- Python
- FastAPI
- Google Gemini API
- PyPDF2
- Scikit-learn
- Jinja2

## Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/ai-pdf-chatbot.git

Install dependencies:

pip install -r requirements.txt

## Setup

Create a .env file:

GEMINI_API_KEY=YOUR_API_KEY

## Run

uvicorn main:app --reload

## Open in Browser

http://127.0.0.1:8000

## Project Structure

ai-pdf-chatbot/
│
├── main.py
├── templates/
├── uploads/
├── .env
├── requirements.txt
├── .gitignore
└── README.md

## Future Improvements

- Chat history
- Multiple PDF support
- Vector database
- Better semantic search
- User authentication

## Author

Yogesh Mishra
