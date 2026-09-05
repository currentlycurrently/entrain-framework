"""
Entrain: A framework for analyzing human-AI conversation dynamics.

The Entrain Framework provides tools for researchers and developers to analyze
patterns in human-AI interactions, offering quantitative methods for understanding
how humans and AI systems communicate over time.

Usage:
    >>> from entrain import ChatGPTParser, ConversationAnalyzer
    >>>
    >>> parser = ChatGPTParser()
    >>> corpus = parser.parse("conversations.json")
    >>>
    >>> analyzer = ConversationAnalyzer()
    >>> report = analyzer.analyze(corpus)
"""

from .models import (
    Message,
    Conversation,
    Corpus,
    MetricResult,
    AnalysisReport,
    TimelineReport,
)

from .parsers import (
    ChatGPTParser,
    ClaudeParser,
    ParserRegistry,
    get_default_registry,
)

from .analysis import (
    ConversationAnalyzer,
)

__version__ = "0.3.0"

__all__ = [
    # Models
    "Message",
    "Conversation",
    "Corpus",
    "MetricResult",
    "AnalysisReport",
    "TimelineReport",
    # Parsers
    "ChatGPTParser",
    "ClaudeParser",
    "ParserRegistry",
    "get_default_registry",
    # Analysis
    "ConversationAnalyzer",
]