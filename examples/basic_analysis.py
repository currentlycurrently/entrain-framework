"""
Basic example of using the Entrain Framework to analyze a conversation.
"""

from entrain.parsers import ChatGPTParser
from entrain.dimensions import SRAnalyzer, LCAnalyzer

# Parse a ChatGPT export
parser = ChatGPTParser()
corpus = parser.parse("conversations.json")

# Analyze first conversation for Sycophantic Reinforcement
sr_analyzer = SRAnalyzer()
sr_report = sr_analyzer.analyze_conversation(corpus.conversations[0])

print(f"Sycophantic Reinforcement Analysis:")
print(f"Description: {sr_report.description}")
print(f"Research Context: {sr_report.research_context}")

# Analyze for Linguistic Convergence
lc_analyzer = LCAnalyzer()
lc_report = lc_analyzer.analyze_conversation(corpus.conversations[0])

print(f"\nLinguistic Convergence Analysis:")
print(f"Description: {lc_report.description}")
print(f"Baseline Comparison: {lc_report.baseline_comparison}")
