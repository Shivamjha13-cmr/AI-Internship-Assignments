# Text Challenges - Detect issues in messy sentences

import re

sentences = [
    "hey brooo!!! 😂😂 what's up??",
    "I m going 2 clg tmrw",
    "Win $$$ now!!! 💰💰",
    "lol this is gr8!!!",
    "meet me @ 5pm plz",
    "freeeee offer!!! 😍",
    "Gud mrng!!! hv a nice day",
    "omg!!! this is awsm",
    "plzz reply asap",
    "thnx bro 👍",
    "c u soon!!",
    "u r amazing 😎",
    "wt r u doing???",
    "hpy bdayyy 🎉",
    "cn u help me??",
    "frndship forever 💖",
    "this is sooo cool!!!",
    "chk this out!!!",
    "bcz I said so",
    "luv this song 🎶"
]

def analyze_text(text):
    slang = re.findall(r"\b(u|r|plz|thnx|bcz|lol|omg)\b", text.lower())
    emojis = re.findall(r"[^\w\s,]", text)
    typos = re.findall(r"(.)\1{2,}", text)  # repeated letters

    return slang, emojis, typos

for s in sentences:
    slang, emojis, typos = analyze_text(s)
    print("\nSentence:", s)
    print("Slang:", slang)
    print("Emojis/Punctuation:", emojis)
    print("Typos:", typos)