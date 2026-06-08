from langdetect import detect, detect_langs, DetectorFactory
import langcodes

DetectorFactory.seed = 0

LANGUAGE_EMOJIS = {
    "English": "🇬🇧", "Hindi": "🇮🇳", "French": "🇫🇷",
    "Spanish": "🇪🇸", "German": "🇩🇪", "Japanese": "🇯🇵",
    "Chinese": "🇨🇳", "Arabic": "🇸🇦", "Portuguese": "🇧🇷",
    "Russian": "🇷🇺", "Italian": "🇮🇹", "Korean": "🇰🇷",
    "Dutch": "🇳🇱", "Swedish": "🇸🇪", "Turkish": "🇹🇷"
}

def detect_language(text):
    if len(text.strip()) < 3:
        return None, "Text too short to detect!"

    try:
        lang_code = detect(text)
        lang_name = langcodes.get(lang_code).display_name()
        probabilities = detect_langs(text)
        emoji = LANGUAGE_EMOJIS.get(lang_name, "🌍")

        results = {
            "lang_code": lang_code.upper(),
            "lang_name": lang_name,
            "emoji": emoji,
            "confidence": round(probabilities[0].prob * 100, 1),
            "alternatives": [
                {
                    "name": langcodes.get(str(p.lang)).display_name(),
                    "confidence": round(p.prob * 100, 1)
                }
                for p in probabilities[1:4]
            ]
        }
        return results, None

    except Exception as e:
        return None, f"Could not detect language: {str(e)}"
