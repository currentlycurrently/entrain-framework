#!/usr/bin/env python3
"""
Basic example of using the Entrain Framework to analyze conversations.

This example demonstrates:
- Parsing conversation exports from ChatGPT or Claude
- Computing basic conversation metrics
- Generating analysis reports
"""

from pathlib import Path
from entrain import (
    ChatGPTParser,
    ClaudeParser,
    ConversationAnalyzer,
    get_default_registry
)


def analyze_single_file(file_path: str):
    """Analyze a single conversation export file."""
    path = Path(file_path)

    # Auto-detect parser
    registry = get_default_registry()
    parser = registry.find_parser(path)

    if not parser:
        print(f"No parser found for {file_path}")
        return

    print(f"Using {parser.source_name} parser...")

    # Parse the conversations
    corpus = parser.parse(path)
    print(f"Parsed {corpus.total_conversations} conversations")
    print(f"Total messages: {corpus.total_messages}")

    # Analyze the corpus
    analyzer = ConversationAnalyzer()
    report = analyzer.analyze_corpus(corpus)

    # Print results
    print("\n=== Analysis Results ===")
    print(report.summary)
    print("\n=== Metrics ===")

    for name, metric in report.metrics.items():
        print(f"\n{metric.description}:")
        print(f"  Value: {metric.value:.3f}")
        if metric.baseline is not None:
            print(f"  Baseline: {metric.baseline:.3f}")
            diff = ((metric.value - metric.baseline) / metric.baseline) * 100
            print(f"  Difference: {diff:+.1f}%")

    # Check for temporal patterns
    timeline = analyzer.analyze_timeline(corpus)
    if timeline:
        print("\n=== Temporal Analysis ===")
        print(f"Analyzed {len(timeline.dates)} time periods")
        for metric_name, trend in timeline.trend_analysis.items():
            print(f"{metric_name}: {trend}")


def analyze_specific_conversation(file_path: str, conversation_index: int = 0):
    """Analyze a specific conversation from an export."""
    path = Path(file_path)

    # Parse the file
    registry = get_default_registry()
    parser = registry.find_parser(path)

    if not parser:
        print(f"No parser found for {file_path}")
        return

    corpus = parser.parse(path)

    if conversation_index >= len(corpus.conversations):
        print(f"Conversation index {conversation_index} out of range")
        return

    conversation = corpus.conversations[conversation_index]
    print(f"Analyzing conversation: {conversation.id}")
    print(f"Messages: {conversation.message_count}")

    # Analyze single conversation
    analyzer = ConversationAnalyzer()
    metrics = analyzer.analyze_conversation(conversation)

    print("\n=== Conversation Metrics ===")
    for key, value in metrics.items():
        print(f"{key}: {value:.3f}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python basic_analysis.py <conversation_file>")
        print("\nExample files:")
        print("  - conversations.json (ChatGPT export)")
        print("  - claude_export.json (Claude export)")
        sys.exit(1)

    file_path = sys.argv[1]

    if not Path(file_path).exists():
        print(f"File not found: {file_path}")
        sys.exit(1)

    # Run analysis
    analyze_single_file(file_path)

    # Optionally analyze first conversation in detail
    print("\n" + "="*50)
    print("First Conversation Detail:")
    analyze_specific_conversation(file_path, 0)