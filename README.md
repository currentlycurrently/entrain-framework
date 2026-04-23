# Entrain Framework

A Python framework for analyzing human-AI conversation dynamics.

## Overview

Entrain provides researchers and developers with tools to analyze patterns in human-AI interactions. Built for the academic and open-source community, it offers quantitative methods for understanding how humans and AI systems communicate over time.

## Features

- Parse exports from ChatGPT, Claude, and other AI platforms
- Calculate interaction metrics (response ratios, agreement rates)
- Track linguistic style evolution
- Perform longitudinal analysis across conversation histories
- Generate research-ready visualizations and reports

## Installation

```bash
pip install entrain-framework
```

Or install from source:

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
report = analyzer.analyze(corpus)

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
from entrain import ChatGPTParser, MetricsCalculator
import matplotlib.pyplot as plt

# Load and parse conversation history
parser = ChatGPTParser()
corpus = parser.parse("my_conversations.json")

# Calculate metrics over time
calculator = MetricsCalculator()
timeline = calculator.calculate_timeline(corpus)

# Visualize agreement patterns
plt.plot(timeline.dates, timeline.agreement_rates)
plt.xlabel('Date')
plt.ylabel('Agreement Rate')
plt.title('AI Agreement Patterns Over Time')
plt.show()
```

## Contributing

We welcome contributions from the research community. Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Areas of particular interest:
- Additional parser implementations for new platforms
- Statistical analysis methods
- Visualization improvements
- Documentation and tutorials

## Citation

If you use this framework in your research, please cite:

```bibtex
@software{entrain2025,
  title = {Entrain: A Framework for Human-AI Conversation Analysis},
  author = {Entrain Framework Contributors},
  year = {2025},
  url = {https://github.com/currentlycurrently/entrain-framework}
}
```

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Contact

- GitHub Issues: [Report bugs or request features](https://github.com/currentlycurrently/entrain-framework/issues)
- Discussions: [Join the community](https://github.com/currentlycurrently/entrain-framework/discussions)

## Acknowledgments

This framework was developed to support open research in human-AI interaction. We thank all contributors and the research community for their valuable feedback and contributions.