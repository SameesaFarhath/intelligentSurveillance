import sys
import time
import re
import emoji
from nltk import wordpunct_tokenize
from nltk.corpus import stopwords


# --------------------------------------------------
# BULLYING EMOJI LIST
# --------------------------------------------------
BULLYING_EMOJIS = {
    "🖕", "🤬", "😡", "🤮", "💩", "👎", "😠", "😤", "🔥"
}

# --------------------------------------------------
# PHISHING KEYWORDS & SHORTENERS
# --------------------------------------------------
PHISHING_KEYWORDS = [
    "login", "verify", "update", "secure", "account",
    "bank", "free", "gift", "click", "confirm"
]

URL_SHORTENERS = [
    "bit.ly", "tinyurl.com", "goo.gl", "t.co", "ow.ly", "is.gd"
]


# --------------------------------------------------
# LOAD BAD WORDS
# --------------------------------------------------
def load_bad_words():
    badwords_list = []
    try:
        with open("datasets/english.csv", "r", encoding="utf-8") as file:
            for word in file:
                badwords_list.append(word.lower().strip())
    except:
        print("Error loading bad words file")
    return badwords_list


# --------------------------------------------------
# EMOJI EXTRACTION
# --------------------------------------------------
def extract_emojis(text):
    return [char for char in text if char in emoji.EMOJI_DATA]


def detect_emoji_bullying(text):
    return [e for e in extract_emojis(text) if e in BULLYING_EMOJIS]


# --------------------------------------------------
# URL EXTRACTION (FIXED)
# --------------------------------------------------
def extract_urls(text):
    return re.findall(
        r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+[^\s]*',
        text
    )


def is_phishing_url(url):
    url = url.lower()

    # Shortened URLs
    if any(short in url for short in URL_SHORTENERS):
        return True

    # IP-based URLs
    if re.search(r'https?://\d+\.\d+\.\d+\.\d+', url):
        return True

    # Phishing keywords
    if any(keyword in url for keyword in PHISHING_KEYWORDS):
        return True

    # Excessively long URLs
    if len(url) > 75:
        return True

    return False


def detect_phishing_urls(text):
    urls = extract_urls(text)
    return [url for url in urls if is_phishing_url(url)]


# --------------------------------------------------
# MAIN FUNCTION
# --------------------------------------------------
def main(text="hello happy 😊"):

    print("\n----------------------------")
    print("Checking content for abuse & phishing")
    print("----------------------------\n")

    badwords = set(load_bad_words())

    text_list = text.split("\n")

    for sentence in text_list:
        line_number = text_list.index(sentence) + 1

        # 🔥 Detect URLs FIRST (IMPORTANT)
        phishing_urls = detect_phishing_urls(sentence)

        # Emoji bullying detection
        emoji_abuse = detect_emoji_bullying(sentence)

        # Clean text ONLY for word analysis
        clean_sentence = sentence
        for key in [".", ",", '"', "'", "?", "!", ":", ";", "(", ")", "[", "]", "{", "}"]:
            clean_sentence = clean_sentence.replace(key, "")

        # Bad word detection
        abuses = [w for w in clean_sentence.lower().split() if w in badwords]

        if not abuses and not emoji_abuse and not phishing_urls:
            print("Status : SAFE CONTENT ✅")
            return "Good"

        else:
            print("Status : THREAT DETECTED ❌")
            print("Line Number :", line_number)

            if abuses:
                print("Bad Words :", ", ".join(abuses))

            if emoji_abuse:
                print("Bullying Emojis :", " ".join(emoji_abuse))

            if phishing_urls:
                print("Phishing URLs:")
                for url in phishing_urls:
                    print(" -", url)

            print("-----------------\n")
            return "Bad"


# --------------------------------------------------
# TEST
# --------------------------------------------------
if __name__ == "__main__":
    text = "you are stupid 🤬 click here https://bit.ly/fake-login-now"
    result = main(text)
    print("Final Result :", result)
