# Spam Classifier using Machine Learning (NLP)

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix

# Step 1: Dataset (messages + labels)
messages = [
    "Win a free prize now",
    "Limited offer claim reward",
    "Meeting at 5 pm",
    "Let's study together",
    "Congratulations you won lottery",
    "Call me when you are free",
    "Get free entry in contest",
    "Project discussion tomorrow"
]

labels = [
    "Spam",
    "Spam",
    "Not Spam",
    "Not Spam",
    "Spam",
    "Not Spam",
    "Spam",
    "Not Spam"
]

# Step 2: Convert text → numerical (Vectorization)
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

# Step 3: Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, labels, test_size=0.25)

# Step 4: Train model (Naive Bayes)
model = MultinomialNB()
model.fit(X_train, y_train)

# Step 5: Predictions
predictions = model.predict(X_test)

# Step 6: Evaluation
print("Predictions:", predictions)
print("Accuracy:", accuracy_score(y_test, predictions))
print("Confusion Matrix:\n", confusion_matrix(y_test, predictions))

# Step 7: Test new messages
test_messages = [
    "Free money offer",
    "Let's meet tomorrow",
    "Win cash prize now"
]

test_data = vectorizer.transform(test_messages)
results = model.predict(test_data)

print("\nNew Message Predictions:")
for msg, res in zip(test_messages, results):
    print(f"Message: '{msg}' → {res}")