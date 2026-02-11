import os
import argostranslate.package
import argostranslate.translate

# ✅ Fix permission issue by setting local data directory
os.environ["ARGOS_DATA_DIR"] = os.path.join(os.getcwd(), "argostranslate_data")
if not os.path.exists(os.environ["ARGOS_DATA_DIR"]):
    os.makedirs(os.environ["ARGOS_DATA_DIR"], exist_ok=True)

def translate_to_english(text: str, from_lang_code: str = "auto") -> str:
    """Translate any supported language text to English"""
    installed_languages = argostranslate.translate.get_installed_languages()

    # If no packages installed → return original text
    if not installed_languages:
        return text

    from_lang = None
    to_lang = None
    for lang in installed_languages:
        if lang.code == from_lang_code or from_lang_code == "auto":
            from_lang = lang
        if lang.code == "en":
            to_lang = lang

    if not from_lang or not to_lang:
        return text

    translation = from_lang.get_translation(to_lang)
    return translation.translate(text)

def translate_from_english(text: str, to_lang_code: str = "en") -> str:
    """Translate English text to target language"""
    installed_languages = argostranslate.translate.get_installed_languages()
    if not installed_languages:
        return text

    from_lang = None
    to_lang = None
    for lang in installed_languages:
        if lang.code == "en":
            from_lang = lang
        if lang.code == to_lang_code:
            to_lang = lang

    if not from_lang or not to_lang:
        return text

    translation = from_lang.get_translation(to_lang)
    return translation.translate(text)
