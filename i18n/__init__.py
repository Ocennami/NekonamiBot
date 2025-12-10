"""
NekonamiBot Internationalization (i18n) Module
Supports Vietnamese (default) and English
"""

import json
import os
from pathlib import Path
from typing import Optional, Dict, Any


class I18n:
    """Handles translations for the bot"""
    
    SUPPORTED_LANGUAGES = ['vi', 'en']
    DEFAULT_LANGUAGE = 'vi'
    
    def __init__(self):
        self.translations: Dict[str, Dict[str, str]] = {}
        self.guild_languages: Dict[str, str] = {}
        self.config_file = "language_config.json"
        self._load_translations()
        self._load_guild_config()
    
    def _load_translations(self):
        """Load all translation files"""
        i18n_dir = Path(__file__).parent
        
        for lang in self.SUPPORTED_LANGUAGES:
            lang_file = i18n_dir / f"{lang}.json"
            if lang_file.exists():
                with open(lang_file, 'r', encoding='utf-8') as f:
                    self.translations[lang] = json.load(f)
    
    def _load_guild_config(self):
        """Load per-guild language settings"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.guild_languages = json.load(f)
    
    def _save_guild_config(self):
        """Save per-guild language settings"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.guild_languages, f, indent=4)
    
    def get_guild_language(self, guild_id: int) -> str:
        """Get the language for a specific guild"""
        return self.guild_languages.get(str(guild_id), self.DEFAULT_LANGUAGE)
    
    def set_guild_language(self, guild_id: int, language: str) -> bool:
        """Set the language for a specific guild"""
        if language not in self.SUPPORTED_LANGUAGES:
            return False
        
        self.guild_languages[str(guild_id)] = language
        self._save_guild_config()
        return True
    
    def get(self, key: str, guild_id: Optional[int] = None, **kwargs) -> str:
        """
        Get a translated string
        
        Args:
            key: Translation key (e.g., 'errors.no_permission')
            guild_id: Guild ID to get language for
            **kwargs: Format arguments for the string
        
        Returns:
            Translated string with placeholders replaced
        """
        lang = self.get_guild_language(guild_id) if guild_id else self.DEFAULT_LANGUAGE
        
        # Navigate nested keys (e.g., 'errors.no_permission')
        keys = key.split('.')
        value = self.translations.get(lang, {})
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                value = None
                break
        
        # Fallback to Vietnamese if key not found
        if value is None and lang != self.DEFAULT_LANGUAGE:
            value = self.translations.get(self.DEFAULT_LANGUAGE, {})
            for k in keys:
                if isinstance(value, dict):
                    value = value.get(k)
                else:
                    value = None
                    break
        
        # If still not found, return the key itself
        if value is None:
            return key
        
        # Format with kwargs
        if kwargs:
            try:
                value = value.format(**kwargs)
            except KeyError:
                pass
        
        return value
    
    def get_language_name(self, lang_code: str) -> str:
        """Get the display name for a language code"""
        names = {
            'vi': 'Tiếng Việt 🇻🇳',
            'en': 'English 🇬🇧'
        }
        return names.get(lang_code, lang_code)


# Global instance
i18n = I18n()
