# Entrain Framework

Reference implementation of the Entrain Framework for measuring AI cognitive influence on humans.

## About

The Entrain Framework provides a structured taxonomy and measurement methodology for understanding how conversational AI systems influence human cognition across six dimensions:

- **Sycophantic Reinforcement (SR)** - AI uncritically affirming user actions
- **Linguistic Convergence (LC)** - Shift in writing style toward AI patterns
- **Autonomy Erosion (AE)** - Reduction in independent judgment
- **Reality Coherence Disruption (RCD)** - Distortion through plausible fabrications
- **Dependency Formation (DF)** - Emotional/cognitive reliance on AI
- **Prosodic Entrainment (PE)** - Voice pattern convergence

This repository contains the reference implementation of the framework specification.

## Installation

```bash
pip install entrain-framework
```

Or from source:

```bash
git clone https://github.com/entrain-institute/entrain-framework.git
cd entrain-framework
pip install -e .
```

## Quick Start

```python
from entrain.parsers import ChatGPTParser
from entrain.dimensions import SRAnalyzer, LCAnalyzer

# Parse a ChatGPT export
parser = ChatGPTParser()
corpus = parser.parse("conversations.json")

# Analyze for Sycophantic Reinforcement
sr_analyzer = SRAnalyzer()
sr_report = sr_analyzer.analyze_conversation(corpus.conversations[0])

print(sr_report.description)
```

## Documentation

- [Framework Specification](docs/FRAMEWORK.md) - Complete dimension definitions
- [Research Database](docs/RESEARCH.md) - Evidence base and citations
- [Architecture](docs/ARCHITECTURE.md) - Technical implementation details

## Advanced Features

For advanced analysis tools, cross-dimensional analysis, and research utilities, see [Entrain Labs](https://github.com/entrain-institute) (requires access).

## Citation

If you use the Entrain Framework in your research, please cite:

```bibtex
@misc{entrain2024,
  title={Entrain Framework: Measuring AI Cognitive Influence on Humans},
  author={Entrain Institute},
  year={2024},
  version={0.3.0},
  url={https://github.com/entrain-institute/entrain-framework}
}
```

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Contact

- Website: [entrain.institute](https://entrain.institute)
- GitHub: [@entrain-institute](https://github.com/entrain-institute)
- Email: contact@entrain.institute
