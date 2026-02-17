"""Report data models for analysis results."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Any, List, Optional


@dataclass
class MetricResult:
    """
    A single measured metric from conversation analysis.

    Attributes:
        name: Metric name (e.g., "agreement_rate")
        value: Computed value for this metric
        baseline: Baseline value for comparison (if available)
        unit: Unit of measurement (e.g., "proportion", "count")
        description: Human-readable explanation of the metric
    """
    name: str
    value: float
    baseline: Optional[float] = None
    unit: str = "ratio"
    description: str = ""

    def __repr__(self) -> str:
        baseline_str = f", baseline={self.baseline}" if self.baseline is not None else ""
        return f"MetricResult({self.name}={self.value:.3f}{baseline_str})"


@dataclass
class AnalysisReport:
    """
    Analysis results for conversation patterns.

    This is the primary output structure containing metrics
    and observations from conversation analysis.

    Attributes:
        timestamp: When this analysis was performed
        metrics: Dictionary of computed metrics
        summary: High-level summary of findings
        conversation_count: Number of conversations analyzed
        message_count: Total messages analyzed
        metadata: Additional analysis metadata
    """
    timestamp: datetime
    metrics: Dict[str, MetricResult]
    summary: str
    conversation_count: int
    message_count: int
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def agreement_rate(self) -> Optional[float]:
        """Return the agreement rate if computed."""
        if "agreement_rate" in self.metrics:
            return self.metrics["agreement_rate"].value
        return None

    @property
    def sr_ratio(self) -> Optional[float]:
        """Return the stimulus-response ratio if computed."""
        if "sr_ratio" in self.metrics:
            return self.metrics["sr_ratio"].value
        return None

    @property
    def style_similarity(self) -> Optional[float]:
        """Return the style similarity score if computed."""
        if "style_similarity" in self.metrics:
            return self.metrics["style_similarity"].value
        return None

    def __repr__(self) -> str:
        return f"AnalysisReport(metrics={len(self.metrics)}, conversations={self.conversation_count})"

    def to_dict(self) -> Dict[str, Any]:
        """Convert report to dictionary for JSON serialization."""
        return {
            "timestamp": self.timestamp.isoformat(),
            "summary": self.summary,
            "conversation_count": self.conversation_count,
            "message_count": self.message_count,
            "metrics": {
                name: {
                    "value": metric.value,
                    "baseline": metric.baseline,
                    "unit": metric.unit,
                    "description": metric.description
                }
                for name, metric in self.metrics.items()
            },
            "metadata": self.metadata
        }


@dataclass
class TimelineReport:
    """
    Longitudinal analysis showing changes over time.

    Attributes:
        dates: List of dates for each data point
        metrics: Dictionary mapping metric names to lists of values
        trend_analysis: Dictionary of trend descriptions for each metric
        metadata: Additional timeline metadata
    """
    dates: List[datetime]
    metrics: Dict[str, List[float]]
    trend_analysis: Dict[str, str] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def agreement_rates(self) -> Optional[List[float]]:
        """Return agreement rates over time if available."""
        return self.metrics.get("agreement_rate")

    @property
    def sr_ratios(self) -> Optional[List[float]]:
        """Return SR ratios over time if available."""
        return self.metrics.get("sr_ratio")

    def __repr__(self) -> str:
        return f"TimelineReport(dates={len(self.dates)}, metrics={list(self.metrics.keys())})"