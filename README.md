# AI Text Summarization System

## Overview

The AI Text Summarization System is a web-based application that generates concise summaries from long articles and documents using Natural Language Processing (NLP) and Transformer-based Deep Learning models.

The system consists of a React frontend and a Flask backend integrated with the Hugging Face Transformers library. Users can input lengthy text, and the application automatically generates a meaningful summary.

---

## Features

* Automatic text summarization
* User-friendly React interface
* Flask REST API backend
* Transformer-based summarization model
* Text preprocessing before summarization
* Cross-Origin Resource Sharing (CORS) support
* Copy generated summary feature
* ROUGE evaluation support
* Model training module included

---

## Technology Stack

### Frontend

* React.js
* JavaScript
* CSS

### Backend

* Python
* Flask
* Flask-CORS

### Machine Learning / NLP

* Hugging Face Transformers
* DistilBART (sshleifer/distilbart-cnn-12-6)
* BART Large CNN
* Datasets Library
* Evaluate Library (ROUGE)

---

## Project Structure

backend/
│
├── app.py
│
|___requirements.txt
├── src/
│ ├── data_loader.py
│ ├── preprocess.py
│ ├── summarize.py
│ ├── evaluate_model.py
│ └── train.py
│
└
frontend/
│
├── src/
│ ├── App.jsx
│ ├── App.css
│ ├── main.jsx
│ └── index.css

---

## Module Description

### data_loader.py

Loads articles and text data from text files.

### preprocess.py

Cleans and normalizes text before processing.

### summarize.py

Loads the DistilBART model and generates summaries.

### evaluate_model.py

Evaluates generated summaries using ROUGE metrics.

### train.py

Provides functionality for fine-tuning the BART model.

### app.py

Flask API server handling client requests and summary generation.

---

## API Endpoint

### Home Route

GET /

Returns API status.

Response:

AI Text Summarization API is running

---

### Summarization Route

POST /summarize

Request Body:

{
"text": "Your article text here"
}

Response:

{
"original_text": "...",
"summary": "Generated summary"
}

---

## Installation

### Clone Repository

git clone https://github.com/bilalahmed642/AI-Text-Summarization-System

cd project-folder

---

### Backend Setup

Create Virtual Environment

python -m venv .venv

Activate Environment

Windows:

.venv\Scripts\activate

Install Dependencies

pip install flask flask-cors transformers datasets evaluate torch sentencepiece

Run Backend

python app.py

Backend runs on:

http://127.0.0.1:5000

---

### Frontend Setup

Install Packages

npm install

Start React Application

npm run dev

Frontend runs on:

http://localhost:5173

---

## Workflow

1. User enters article text.
2. React frontend sends POST request.
3. Flask API receives text.
4. Text preprocessing is performed.
5. DistilBART model generates summary.
6. Summary is returned as JSON.
7. Frontend displays summary to the user.

---

## Future Enhancements

* PDF document summarization
* Upload text files
* Multi-language support
* Abstractive and Extractive summarization modes
* User authentication
* Summary download as PDF
* Deploy on cloud platforms
* Fine-tuning on custom datasets

---

## Author

Bilalahmed642

BS Computer Science

Artificial Intelligence Project

---

## License

This project is developed for educational and academic purposes.
