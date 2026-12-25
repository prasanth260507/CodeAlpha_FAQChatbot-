# CodeAlpha_FAQChatbot

FAQ chatbot for an online store, built for **Task 2: Chatbot for FAQs** of the CodeAlpha Artificial Intelligence Internship.

## Features
- Cleans text with NLTK (lowercasing, tokenization, stopword removal, stemming)
- Matches questions using TF-IDF and cosine similarity
- Replies to simple greetings
- Suggests a question when the match is weak
- Flask chat page with quick question buttons

## Files
- `app.py` - Flask app and chat page
- `chatbot.py` - matching and responses
- `preprocess.py` - text cleaning
- `faqs.py` - questions and answers
- `requirements.txt` - required libraries

## How to Run
```bash
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 in your browser. The first run needs internet to download NLTK data.

## Limitations
The chatbot answers from a fixed FAQ list, matches words rather than meanings, and does not remember earlier messages. Store details are sample data.

## Author
Prasanth N
