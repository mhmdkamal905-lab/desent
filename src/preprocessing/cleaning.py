import re
import html
import unicodedata

EMOJI_MAP = {
    "😍": " emoji_suka ",
    "🥰": " emoji_suka ",
    "❤️": " emoji_cinta ",
    "❤": " emoji_cinta ",
    "😊": " emoji_senang ",
    "😁": " emoji_senang ",
    "😂": " emoji_tertawa ",
    "🤣": " emoji_tertawa ",
    "😭": " emoji_sedih ",
    "😢": " emoji_sedih ",
    "😡": " emoji_marah ",
    "🤬": " emoji_marah ",
    "😠": " emoji_marah ",
    "😞": " emoji_kecewa ",
    "😔": " emoji_kecewa ",
    "👍": " emoji_bagus ",
    "👏": " emoji_apresiasi ",
    "🔥": " emoji_keren ",
    "💯": " emoji_sangat_bagus ",
    "🙏": " emoji_terima_kasih ",
    "🤮": " emoji_jijik ",
    "👎": " emoji_buruk ",
    "✨": " emoji_menarik ",
}

def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ""

    text = html.unescape(text)
    text = unicodedata.normalize("NFKC", text)

    for emoji, replacement in EMOJI_MAP.items():
        text = text.replace(emoji, replacement)

    # Normalisasi emotikon sederhana
    text = re.sub(r":\)", " emoji_senang ", text)
    text = re.sub(r":D", " emoji_senang ", text)
    text = re.sub(r"<3", " emoji_cinta ", text)
    text = re.sub(r":\(", " emoji_sedih ", text)

    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"@\w+", " ", text)
    text = re.sub(r"#(\w+)", r"\1", text)

    # Pertahankan huruf dan angka sementara.
    text = re.sub(r"[^\w\s]", " ", text, flags=re.UNICODE)
    text = text.lower()
    text = re.sub(r"\s+", " ", text).strip()

    return text