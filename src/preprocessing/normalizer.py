from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

factory = StemmerFactory()
stemmer = factory.create_stemmer()

STOPWORDS = {
    "yang", "dan", "di", "ke", "dari",
    "ini", "itu", "untuk", "dengan",
    "pada", "adalah", "atau", "karena",
    "saya", "kamu", "anda", "kami",
    "nya", "aja", "sih", "dong",
    "dalam", "oleh", "sebuah", "para",
    "akan", "dapat", "sudah", "telah"
}

NEGATION_WORDS = {
    "tidak", "bukan", "belum", "jangan",
    "kurang", "tanpa"
}

SENTIMENT_WORDS = {
    "bagus", "buruk", "kecewa", "suka",
    "senang", "puas", "mahal", "murah",
    "lambat", "cepat", "ramah", "rusak",
    "menarik", "keren", "jelek", "baik"
}

def normalize_text(text: str) -> str:
    if not isinstance(text, str):
        return ""

    words = text.split()
    filtered = []

    for word in words:
        if (
            word not in STOPWORDS
            or word in NEGATION_WORDS
            or word in SENTIMENT_WORDS
            or word.startswith("emoji_")
        ):
            filtered.append(word)

    result = " ".join(filtered)

    return stemmer.stem(result)