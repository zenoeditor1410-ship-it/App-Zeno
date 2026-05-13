import os
from deep_translator import GoogleTranslator

class Translator:
    """Handle text translation"""
    
    SUPPORTED_LANGUAGES = {
        "en": "English",
        "es": "Spanish",
        "fr": "French",
        "de": "German",
        "it": "Italian",
        "pt": "Portuguese",
        "ru": "Russian",
        "ja": "Japanese",
        "zh": "Chinese",
        "ar": "Arabic",
        "ko": "Korean",
        "tr": "Turkish",
        "pl": "Polish",
        "nl": "Dutch",
        "sv": "Swedish"
    }
    
    async def translate(self, text: str, target_language: str) -> str:
        """
        Translate text to target language
        
        Args:
            text: Text to translate
            target_language: Target language code
        
        Returns:
            Translated text
        """
        
        if target_language == "original":
            return text
        
        if target_language not in self.SUPPORTED_LANGUAGES:
            raise ValueError(f"Unsupported language: {target_language}")
        
        try:
            translator = GoogleTranslator(source='auto', target=target_language)
            translated = translator.translate(text)
            return translated
        
        except Exception as e:
            raise Exception(f"Translation error: {str(e)}")
    
    def get_supported_languages(self) -> dict:
        """Get list of supported languages"""
        return self.SUPPORTED_LANGUAGES
