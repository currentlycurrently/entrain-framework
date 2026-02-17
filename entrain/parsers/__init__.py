"""
Chat export format parsers.

Parsers convert platform-specific export formats into Entrain's
normalized data model.
"""

from .base import BaseParser, ParserRegistry
from .chatgpt import ChatGPTParser
from .claude import ClaudeParser

__all__ = [
    "BaseParser",
    "ParserRegistry",
    "ChatGPTParser",
    "ClaudeParser",
]


def get_default_registry() -> ParserRegistry:
    """
    Create a ParserRegistry with all available parsers.

    Parsers are registered in order of specificity:
    1. ChatGPT - specific export format
    2. Claude - specific format with variations

    Returns:
        ParserRegistry with all parsers registered
    """
    registry = ParserRegistry()
    registry.register(ChatGPTParser())
    registry.register(ClaudeParser())
    return registry