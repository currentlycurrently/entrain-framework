"""Base classes for conversation analyzers."""

from abc import ABC, abstractmethod
from typing import Optional

from ..models import Corpus, Conversation, AnalysisReport, TimelineReport


class BaseAnalyzer(ABC):
    """Abstract base class for conversation analyzers."""

    @abstractmethod
    def analyze_conversation(self, conversation: Conversation) -> dict:
        """
        Analyze a single conversation.

        Args:
            conversation: The conversation to analyze

        Returns:
            Dictionary of computed metrics
        """
        pass

    @abstractmethod
    def analyze_corpus(self, corpus: Corpus) -> AnalysisReport:
        """
        Analyze a corpus of conversations.

        Args:
            corpus: The corpus to analyze

        Returns:
            Analysis report with computed metrics
        """
        pass

    def analyze_timeline(self, corpus: Corpus) -> Optional[TimelineReport]:
        """
        Analyze changes over time in a corpus.

        Args:
            corpus: The corpus to analyze

        Returns:
            Timeline report if temporal analysis is possible
        """
        return None