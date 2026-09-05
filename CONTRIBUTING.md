# Contributing to Entrain Framework

Entrain is a solo project, and contributions from the research and developer community are welcome. This document provides guidelines for contributing to the Entrain Framework.

## How to Contribute

### Reporting Issues

- Use [GitHub Issues](https://github.com/currentlycurrently/entrain-framework/issues) to report bugs
- Include a clear description and minimal reproducible example
- Specify your Python version and operating system

### Suggesting Features

- Open an [Issue](https://github.com/currentlycurrently/entrain-framework/issues) first
- Describe the use case and potential implementation
- Reference relevant research papers if applicable

### Contributing Code

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Make your changes with clear commits
4. Add tests for new functionality
5. Update documentation as needed
6. Submit a pull request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/entrain-framework.git
cd entrain-framework

# Install in development mode
pip install -e .

# Run tests (the suite is currently minimal)
pip install pytest
pytest tests/
```

## Areas of Interest

Contributions are particularly welcome in these areas:

### Parser Implementations
- Support for new AI platforms
- Improved format detection
- Handling of edge cases

### Analysis Metrics
- New conversation metrics with research backing
- Statistical analysis methods
- Performance optimizations

### Visualizations
- Data visualization tools
- Interactive analysis notebooks
- Export formats for research tools

### Documentation
- Usage tutorials
- Research case studies
- Translation to other languages

## Code Style

- Follow PEP 8 style guidelines
- Use type hints where appropriate
- Add docstrings to all public functions
- Keep line length under 100 characters

Example:
```python
def analyze_metric(data: List[float], baseline: float = 0.5) -> MetricResult:
    """
    Analyze a metric against baseline.

    Args:
        data: List of metric values
        baseline: Expected baseline value

    Returns:
        MetricResult with computed statistics
    """
    # Implementation
```

## Testing

- Write tests for new features
- Maintain existing test coverage
- Use meaningful test names

```python
def test_agreement_rate_calculation():
    """Test that agreement rate is correctly calculated."""
    # Test implementation
```

## Documentation

- Update docstrings for API changes
- Add examples for new features
- Update tutorials if behavior changes

## Research Citations

When implementing metrics based on research:

1. Include paper citations in docstrings
2. Reference baseline values from literature
3. Document assumptions and limitations

Example:
```python
def compute_agreement_rate(messages: List[Message]) -> float:
    """
    Compute agreement rate in conversation.

    Based on findings from:
    - Author et al. (Year): "Paper title"
    - Baseline: <value> from the cited literature

    Returns:
        Agreement rate between 0.0 and 1.0
    """
```

## Pull Request Process

1. **Description**: Clearly describe changes and motivation
2. **Tests**: Ensure all tests pass
3. **Documentation**: Update relevant docs
4. **Review**: Address reviewer feedback promptly

## Community Guidelines

- Be respectful and constructive
- Focus on technical merit
- Welcome newcomers
- Credit others' contributions

## Questions?

- Open an [Issue](https://github.com/currentlycurrently/entrain-framework/issues)
- Check existing issues first
- Provide context and examples

Thank you for contributing to open research in human-AI interaction!