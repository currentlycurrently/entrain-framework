# Tutorial: Analyzing Human-AI Conversations

This tutorial will guide you through using the Entrain Framework to analyze conversation patterns between humans and AI systems.

## Table of Contents
1. [Installation](#installation)
2. [Getting Your Data](#getting-your-data)
3. [Basic Analysis](#basic-analysis)
4. [Understanding Metrics](#understanding-metrics)
5. [Advanced Usage](#advanced-usage)

## Installation

Install the framework using pip:

```bash
pip install entrain-framework
```

Or install from source:

```bash
git clone https://github.com/entrain-institute/entrain-framework.git
cd entrain-framework
pip install -e .
```

## Getting Your Data

### Exporting from ChatGPT

1. Go to [chat.openai.com](https://chat.openai.com)
2. Click on your profile ’ Settings ’ Data controls
3. Click "Export data"
4. Download the ZIP file containing `conversations.json`

### Exporting from Claude

1. Use the Claude browser interface
2. Use browser developer tools or extensions to export conversations as JSON
3. Save as a `.json` file

## Basic Analysis

### Step 1: Import the Framework

```python
from entrain import ChatGPTParser, ConversationAnalyzer
from pathlib import Path
```

### Step 2: Parse Your Conversations

```python
# For ChatGPT exports
parser = ChatGPTParser()
corpus = parser.parse("conversations.json")

print(f"Loaded {corpus.total_conversations} conversations")
print(f"Total messages: {corpus.total_messages}")
```

### Step 3: Run Analysis

```python
# Create analyzer
analyzer = ConversationAnalyzer()

# Analyze the corpus
report = analyzer.analyze_corpus(corpus)

# View results
print(report.summary)
```

### Step 4: Examine Metrics

```python
# Access specific metrics
for name, metric in report.metrics.items():
    print(f"{metric.description}:")
    print(f"  Your value: {metric.value:.3f}")
    if metric.baseline:
        print(f"  Baseline: {metric.baseline:.3f}")
```

## Understanding Metrics

### Agreement Rate
Measures how often the AI affirms or agrees with user statements.

- **Human baseline**: 42% (from research on human-human conversations)
- **Higher values**: More affirming/agreeable AI responses
- **Lower values**: More critical or challenging AI responses

Example interpretation:
```python
agreement = report.metrics['agreement_rate']
if agreement.value > 0.6:
    print("High agreement - AI is very affirming")
elif agreement.value > 0.4:
    print("Moderate agreement - balanced interaction")
else:
    print("Low agreement - AI is more critical")
```

### Response Ratio (SR)
Measures the balance between user and AI participation.

- **Baseline**: 1.0 (equal participation)
- **Values > 1**: AI responds with more/longer messages
- **Values < 1**: User messages are longer/more numerous

Example:
```python
sr_ratio = report.metrics['sr_ratio']
if sr_ratio.value > 1.5:
    print("AI is very verbose")
elif sr_ratio.value < 0.7:
    print("AI responses are concise")
```

### Style Similarity
Measures linguistic convergence between user and AI.

- **Range**: 0.0 (completely different) to 1.0 (identical style)
- **Higher values**: More style matching/convergence

## Advanced Usage

### Analyzing Single Conversations

```python
# Analyze a specific conversation
conversation = corpus.conversations[0]
metrics = analyzer.analyze_conversation(conversation)

print(f"Conversation ID: {conversation.id}")
print(f"Messages: {conversation.message_count}")
print(f"Agreement rate: {metrics['agreement_rate']:.2%}")
```

### Temporal Analysis

Track how patterns change over time:

```python
# Analyze timeline
timeline = analyzer.analyze_timeline(corpus)

if timeline:
    print(f"Analyzed {len(timeline.dates)} time periods")

    # Check trends
    for metric_name, trend in timeline.trend_analysis.items():
        print(f"{metric_name}: {trend}")

    # Plot changes
    import matplotlib.pyplot as plt

    plt.figure(figsize=(10, 6))
    plt.plot(timeline.dates, timeline.agreement_rates)
    plt.xlabel('Date')
    plt.ylabel('Agreement Rate')
    plt.title('AI Agreement Patterns Over Time')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
```

### Filtering by Date

```python
from datetime import datetime

# Filter to specific time period
start = datetime(2024, 6, 1)
end = datetime(2024, 12, 31)

filtered_convs = corpus.get_conversations_by_date(start, end)
subset = Corpus(conversations=filtered_convs)

# Analyze subset
subset_report = analyzer.analyze_corpus(subset)
print(f"Analyzed {subset.total_conversations} conversations from period")
```

### Working with Multiple Files

```python
from entrain import get_default_registry

# Auto-detect parser
registry = get_default_registry()

files = ["chatgpt_export.json", "claude_export.json"]
all_conversations = []

for file_path in files:
    parser = registry.find_parser(Path(file_path))
    if parser:
        corpus = parser.parse(Path(file_path))
        all_conversations.extend(corpus.conversations)

# Combine into single corpus
combined = Corpus(conversations=all_conversations)
report = analyzer.analyze_corpus(combined)
```

### Custom Analysis

```python
# Find conversations with high agreement
high_agreement_convs = []

for conv in corpus.conversations:
    metrics = analyzer.analyze_conversation(conv)
    if metrics['agreement_rate'] > 0.7:
        high_agreement_convs.append(conv)

print(f"Found {len(high_agreement_convs)} high-agreement conversations")

# Examine patterns
for conv in high_agreement_convs[:3]:
    print(f"\nConversation {conv.id}:")
    for msg in conv.messages[:4]:  # First 4 messages
        print(f"  {msg.role}: {msg.content[:100]}...")
```

## Interpreting Results

### What to Look For

1. **Baseline Comparisons**: Compare your metrics to research baselines
2. **Temporal Trends**: Look for changes over time
3. **Outliers**: Identify conversations with unusual patterns

### Research Context

The metrics are based on published research:

- Agreement rates in human conversation average 42% (research baseline)
- Higher AI agreement rates may indicate sycophantic behavior
- Style convergence is a natural phenomenon in human dialogue
- Response ratios indicate participation balance

### Limitations

Remember that these metrics are:
- **Descriptive**, not prescriptive
- **Averages** that may hide variation
- **Context-dependent** - interpretation varies by use case

## Next Steps

1. **Export your data** from your AI platforms
2. **Run basic analysis** to understand your patterns
3. **Track changes** over time with temporal analysis
4. **Compare platforms** by analyzing multiple sources
5. **Share findings** with the research community

## Getting Help

- [GitHub Issues](https://github.com/entrain-institute/entrain-framework/issues) - Report bugs or request features
- [Discussions](https://github.com/entrain-institute/entrain-framework/discussions) - Ask questions and share insights
- [API Reference](api.md) - Detailed documentation of all classes and methods

## Contributing

We welcome contributions! Areas of interest:
- New parser implementations
- Additional metrics
- Visualization improvements
- Research citations

See [CONTRIBUTING.md](../CONTRIBUTING.md) for guidelines.