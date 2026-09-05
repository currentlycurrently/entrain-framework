# API Reference

## Overview

The Entrain Framework provides a Python API for analyzing human-AI conversation dynamics. This reference covers the main classes and functions available in the framework.

## Quick Start

```python
from entrain import ChatGPTParser, ConversationAnalyzer

# Parse conversations
parser = ChatGPTParser()
corpus = parser.parse("conversations.json")

# Analyze patterns
analyzer = ConversationAnalyzer()
report = analyzer.analyze_corpus(corpus)
```

## Core Classes

### Models

#### `Message`
Represents a single message in a conversation.

**Attributes:**
- `id` (str): Unique identifier
- `conversation_id` (str): Parent conversation ID
- `timestamp` (datetime): Message creation time
- `role` (str): Either "user" or "assistant"
- `content` (str): Message text content
- `metadata` (dict): Additional platform-specific data

**Properties:**
- `word_count`: Number of words in the message
- `character_count`: Number of characters in the message

#### `Conversation`
Represents a complete dialogue between user and AI.

**Attributes:**
- `id` (str): Unique conversation identifier
- `source` (str): Platform source (e.g., "chatgpt", "claude")
- `messages` (List[Message]): Ordered list of messages
- `metadata` (dict): Conversation-level metadata

**Properties:**
- `user_messages`: Filter for user messages only
- `assistant_messages`: Filter for assistant messages only
- `message_count`: Total number of messages
- `turn_count`: Number of conversation turns
- `duration`: Conversation duration in seconds (if timestamps available)

**Methods:**
- `get_message_pairs()`: Returns list of (user, assistant) message pairs

#### `Corpus`
Collection of conversations for analysis.

**Attributes:**
- `conversations` (List[Conversation]): All conversations
- `user_id` (str, optional): User identifier
- `metadata` (dict): Corpus-level metadata

**Properties:**
- `total_conversations`: Number of conversations
- `total_messages`: Total message count across all conversations
- `date_range`: Tuple of (earliest, latest) timestamps

**Methods:**
- `get_conversations_by_date(start_date, end_date)`: Filter conversations by date range
- `get_statistics()`: Compute basic corpus statistics

### Parsers

#### `ChatGPTParser`
Parser for ChatGPT export format (conversations.json).

**Methods:**
- `can_parse(path)`: Check if file is ChatGPT format
- `parse(path)`: Parse file into Corpus

**Supported formats:**
- ZIP files containing conversations.json
- Direct conversations.json files

#### `ClaudeParser`
Parser for Claude export formats.

**Methods:**
- `can_parse(path)`: Check if file is Claude format
- `parse(path)`: Parse file into Corpus

**Supported formats:**
- JSON files with conversation arrays
- Browser extension exports

#### `ParserRegistry`
Auto-detection and management of parsers.

**Methods:**
- `register(parser)`: Add a parser to the registry
- `find_parser(path)`: Auto-detect appropriate parser
- `parse_auto(path)`: Auto-detect and parse in one step

### Analysis

#### `ConversationAnalyzer`
Analyzer for computing conversation metrics.

**Methods:**
- `analyze_conversation(conversation)`: Analyze single conversation
- `analyze_corpus(corpus)`: Analyze entire corpus
- `analyze_timeline(corpus)`: Compute temporal trends

**Computed Metrics:**
- **Agreement Rate**: How often the AI affirms user statements
  - Baseline: 0.42 (built-in comparison default)
- **Response Ratio**: Balance between user and assistant messages
  - Baseline: 1.0 (equal participation)
- **Style Similarity**: Linguistic convergence between participants
  - Range: 0.0 (different) to 1.0 (identical)

### Reports

#### `AnalysisReport`
Results from corpus analysis.

**Attributes:**
- `timestamp`: When analysis was performed
- `metrics`: Dictionary of MetricResult objects
- `summary`: High-level summary text
- `conversation_count`: Number of conversations analyzed
- `message_count`: Total messages analyzed

**Methods:**
- `to_dict()`: Convert to JSON-serializable dictionary

#### `MetricResult`
Individual metric measurement.

**Attributes:**
- `name`: Metric identifier
- `value`: Computed value
- `baseline`: Comparison baseline (if available)
- `unit`: Unit of measurement
- `description`: Human-readable description

#### `TimelineReport`
Longitudinal analysis results.

**Attributes:**
- `dates`: List of time points
- `metrics`: Dictionary of metric values over time
- `trend_analysis`: Trend descriptions for each metric

## Utilities

### `get_default_registry()`
Creates a ParserRegistry with all built-in parsers registered.

```python
from entrain import get_default_registry

registry = get_default_registry()
corpus = registry.parse_auto("conversations.json")
```

## Examples

### Basic Analysis
```python
from entrain import ChatGPTParser, ConversationAnalyzer

# Parse ChatGPT export
parser = ChatGPTParser()
corpus = parser.parse("conversations.json")

# Analyze all conversations
analyzer = ConversationAnalyzer()
report = analyzer.analyze_corpus(corpus)

print(f"Agreement rate: {report.agreement_rate:.2%}")
print(f"Response ratio: {report.sr_ratio:.2f}")
```

### Temporal Analysis
```python
# Analyze changes over time
timeline = analyzer.analyze_timeline(corpus)

if timeline:
    for metric, trend in timeline.trend_analysis.items():
        print(f"{metric}: {trend}")
```

### Custom Filtering
```python
# Analyze specific time period
from datetime import datetime
from entrain import Corpus

start = datetime(2024, 1, 1)
end = datetime(2024, 12, 31)

filtered = corpus.get_conversations_by_date(start, end)
subset = Corpus(conversations=filtered)

report = analyzer.analyze_corpus(subset)
```

## Error Handling

The framework uses standard Python exceptions:

- `FileNotFoundError`: Export file doesn't exist
- `ValueError`: Invalid format or unsupported file type
- `TypeError`: Invalid argument types

Example:
```python
try:
    corpus = parser.parse("nonexistent.json")
except FileNotFoundError:
    print("Export file not found")
except ValueError as e:
    print(f"Parse error: {e}")
```