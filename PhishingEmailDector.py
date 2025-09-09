from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle

# Sample email dataset
emails = [
    "Urgent! Your account has been hacked, click here to recover.",
    "Congratulations! You won a lottery, claim your prize now.",
    "Dear customer, your bank statement is ready.",
    "Reminder: Your meeting is scheduled for tomorrow.",
]

labels = [1, 1, 0, 0]  # 1 = Phishing, 0 = Safe

# Train model
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(emails)
model = MultinomialNB()
model.fit(X, labels)

# Save model
pickle.dump((vectorizer, model), open("phishing_model.pkl", "wb"))

# Load model and test
def check_email(email_text):
    vectorizer, model = pickle.load(open("phishing_model.pkl", "rb"))
    email_vectorized = vectorizer.transform([email_text])
    return "Phishing Email!" if model.predict(email_vectorized)[0] else "Safe Email."

# Test
email = input("Enter email text: ")
print(check_email(email))
