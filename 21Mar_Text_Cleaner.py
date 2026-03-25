# Text Cleaner (NLP Preprocessing)

import re

# Sample messy text
text = "Hey!!! This is sooo COOL 😂😂!!! Visit NOW @ site.com"

# Step 1: Lowercase
text = text.lower()

# Step 2: Remove punctuation & special characters
text = re.sub(r"[^a-z\s]", "", text)

# Step 3: Remove extra spaces
text = re.sub(r"\s+", " ", text).strip()

# Step 4: Remove stopwords
stopwords = ["is", "this", "now", "at", "the", "a"]

words = text.split()
filtered_words = [word for word in words if word not in stopwords]

clean_text = " ".join(filtered_words)

print("Original Text:")
print("Hey!!! This is sooo COOL 😂😂!!! Visit NOW @ site.com")

print("\nCleaned Text:")
print(clean_text)