 # Text Summarizer 

A simple Flask-based web app that summarizes large text into concise sentences using **TextBlob** and **NLTK**.

## Features
- Summarizes text into a fixed number of sentences.
- Built with Python, Flask, TextBlob, and NLTK.
- Easy to run locally or deploy to cloud platforms (Heroku, Render, etc.).

## Installation

1. Clone the repository:
   
   git clone https://github.com/yourusername/text_summarizer.git
   cd text_summarizer

2. Install dependencies:

   
   pip install -r requirements.txt
   

3. Download required NLTK & TextBlob corpora:

   
   python -m nltk.downloader punkt punkt_tab averaged_perceptron_tagger
   python -m textblob.download_corpora
   

## Usage

1. Run the Flask app:

   
   python app.py
   
2. Open the browser and go to:


   http://127.0.0.1:5000
   
3. Paste your text and get the summarized version instantly.

## Requirements

* Python 3.8+
* Flask
* TextBlob
* NLTK

## License

This project is licensed under the MIT License - feel free to use and modify.



