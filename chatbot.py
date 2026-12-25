from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from faqs import faqs
from preprocess import clean_text

questions = [clean_text(question) for question, answer in faqs]

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

def get_answer(user_question):
    if user_question.lower().strip() in ["hi", "hii", "hello", "hlo", "hey"]:
        return "Hello! Ask me about delivery, returns, refunds or payments."

    user_vector = vectorizer.transform([clean_text(user_question)])
    scores = cosine_similarity(user_vector, question_vectors)[0]
    best = scores.argmax()
    if scores[best] < 0.15:
        return "I can help with orders, delivery, returns, refunds and payments. For anything else, email support@example.com."
    if scores[best] < 0.3:
        return "Did you mean: " + faqs[best][0]
    return faqs[best][1]

if __name__ == "__main__":
    print("Chatbot ready! Type 'bye' to exit.")
    while True:
        user_question = input("You: ")
        if user_question.lower() == "bye":
            break
        print("Bot:", get_answer(user_question))