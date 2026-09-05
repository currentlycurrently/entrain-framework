# Entrain Framework

A Python framework for analyzing human-AI conversation dynamics.

## Overview

Entrain provides researchers and developers with tools to analyze patterns in human-AI interactions. Built for the academic and open-source community, it offers quantitative methods for understanding how humans and AI systems communicate over time.

## Features

- Parse conversation exports from ChatGPT and Claude
- Calculate interaction metrics (response ratios, agreement rates)
- Track linguistic style similarity
- Perform longitudinal analysis across conversation histories
- Generate analysis reports

## Installation

Install from source:

```bash
git clone https://github.com/currentlycurrently/entrain-framework.git
cd entrain-framework
pip install -e .
```

## Quick Start

```python
from entrain import ChatGPTParser, ConversationAnalyzer

# Parse conversation data
parser = ChatGPTParser()
corpus = parser.parse("conversations.json")

# Analyze patterns
analyzer = ConversationAnalyzer()
report = analyzer.analyze_corpus(corpus)

print(f"Agreement rate: {report.agreement_rate:.2%}")
print(f"Average response ratio: {report.sr_ratio:.2f}")
print(f"Style convergence: {report.style_similarity:.2f}")
```

## Core Metrics

The framework analyzes conversations across several dimensions:

- **Response Dynamics**: Measure the balance between user queries and AI responses
- **Agreement Patterns**: Track how often the AI affirms or challenges user perspectives
- **Linguistic Alignment**: Quantify style matching and vocabulary convergence
- **Temporal Evolution**: Analyze how interaction patterns change over time

## Research Applications

This framework has been designed for studies examining:

- Linguistic accommodation in human-AI dialogue
- Temporal dynamics of agreement patterns
- Style matching in conversational AI
- User adaptation to AI communication patterns
- Longitudinal analysis of interaction behaviors

## Documentation

- [API Reference](docs/api.md) - Complete API documentation
- [Tutorial](docs/tutorial.md) - Step-by-step guide
- [Examples](examples/) - Sample analyses and use cases

## Example Analysis

```python
from entrain import ChatGPTParser, ConversationAnalyzer
import matplotlib.pyplot as plt

# Load and parse conversation history
parser = ChatGPTParser()
corpus = parser.parse("conversations.json")

# Calculate metrics over time (grouped by month)
analyzer = ConversationAnalyzer()
timeline = analyzer.analyze_timeline(corpus)

# Visualize agreement patterns
if timeline:
    plt.plot(timeline.dates, timeline.agreement_rates)
    plt.xlabel('Date')
    plt.ylabel('Agreement Rate')
    plt.title('AI Agreement Patterns Over Time')
    plt.show()
```

(Requires `matplotlib`, which is not a dependency of this package.)

## Contributing

This is currently a solo project, and contributions are welcome. Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Areas of particular interest:
- Additional parser implementations for new platforms
- Statistical analysis methods
- Visualization improvements
- Documentation and tutorials

## Citation

If you use this framework in your research, please cite:

```bibtex
@software{entrain2026,
  title = {Entrain: A Framework for Human-AI Conversation Analysis},
  author = {Yatsuk, Chuck},
  year = {2026},
  url = {https://github.com/currentlycurrently/entrain-framework}
}
```

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Contact

- GitHub Issues: [Report bugs, request features, or ask questions](https://github.com/currentlycurrently/entrain-framework/issues)