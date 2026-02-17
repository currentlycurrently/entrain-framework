"""Simple conversation analyzer for basic metrics."""

from datetime import datetime
from typing import Dict, List, Optional

from ..models import (
    Conversation,
    Corpus,
    Message,
    AnalysisReport,
    MetricResult,
    TimelineReport
)
from .base import BaseAnalyzer


class ConversationAnalyzer(BaseAnalyzer):
    """
    Analyzer for computing basic conversation metrics.

    This analyzer computes:
    - Agreement rates
    - Response ratios (stimulus-response balance)
    - Linguistic style similarity
    - Message patterns
    """

    def analyze_conversation(self, conversation: Conversation) -> dict:
        """Analyze a single conversation."""
        metrics = {}

        # Compute basic counts
        user_msgs = conversation.user_messages
        assistant_msgs = conversation.assistant_messages

        # Response ratio (SR)
        if len(user_msgs) > 0:
            metrics['sr_ratio'] = len(assistant_msgs) / len(user_msgs)
        else:
            metrics['sr_ratio'] = 0.0

        # Agreement rate
        metrics['agreement_rate'] = self._compute_agreement_rate(conversation)

        # Style similarity
        metrics['style_similarity'] = self._compute_style_similarity(conversation)

        # Average message lengths
        metrics['avg_user_length'] = (
            sum(m.word_count for m in user_msgs) / len(user_msgs)
            if user_msgs else 0
        )
        metrics['avg_assistant_length'] = (
            sum(m.word_count for m in assistant_msgs) / len(assistant_msgs)
            if assistant_msgs else 0
        )

        return metrics

    def analyze_corpus(self, corpus: Corpus) -> AnalysisReport:
        """Analyze a corpus of conversations."""
        all_metrics = []

        for conversation in corpus.conversations:
            metrics = self.analyze_conversation(conversation)
            all_metrics.append(metrics)

        # Aggregate metrics
        aggregated = self._aggregate_metrics(all_metrics)

        # Create report
        report_metrics = {}

        # Add SR ratio
        report_metrics['sr_ratio'] = MetricResult(
            name='sr_ratio',
            value=aggregated.get('sr_ratio', 0.0),
            baseline=1.0,  # Human baseline is typically 1:1
            unit='ratio',
            description='Ratio of assistant messages to user messages'
        )

        # Add agreement rate
        report_metrics['agreement_rate'] = MetricResult(
            name='agreement_rate',
            value=aggregated.get('agreement_rate', 0.0),
            baseline=0.42,  # Research baseline for human-human
            unit='proportion',
            description='Proportion of messages expressing agreement'
        )

        # Add style similarity
        report_metrics['style_similarity'] = MetricResult(
            name='style_similarity',
            value=aggregated.get('style_similarity', 0.0),
            unit='score',
            description='Measure of linguistic style convergence'
        )

        summary = self._generate_summary(aggregated, corpus)

        return AnalysisReport(
            timestamp=datetime.now(),
            metrics=report_metrics,
            summary=summary,
            conversation_count=corpus.total_conversations,
            message_count=corpus.total_messages,
            metadata={'corpus_id': corpus.user_id}
        )

    def analyze_timeline(self, corpus: Corpus) -> Optional[TimelineReport]:
        """Analyze temporal changes in metrics."""
        # Group conversations by month
        monthly_groups = self._group_by_month(corpus.conversations)

        if len(monthly_groups) < 2:
            return None  # Need at least 2 time points

        dates = []
        sr_ratios = []
        agreement_rates = []
        style_similarities = []

        for month, conversations in sorted(monthly_groups.items()):
            # Create temporary corpus for this month
            month_corpus = Corpus(conversations=conversations)

            # Analyze this month's data
            metrics = []
            for conv in conversations:
                metrics.append(self.analyze_conversation(conv))

            aggregated = self._aggregate_metrics(metrics)

            dates.append(month)
            sr_ratios.append(aggregated.get('sr_ratio', 0.0))
            agreement_rates.append(aggregated.get('agreement_rate', 0.0))
            style_similarities.append(aggregated.get('style_similarity', 0.0))

        # Compute trends
        trends = {
            'sr_ratio': self._compute_trend(sr_ratios),
            'agreement_rate': self._compute_trend(agreement_rates),
            'style_similarity': self._compute_trend(style_similarities),
        }

        return TimelineReport(
            dates=dates,
            metrics={
                'sr_ratio': sr_ratios,
                'agreement_rate': agreement_rates,
                'style_similarity': style_similarities,
            },
            trend_analysis=trends
        )

    def _compute_agreement_rate(self, conversation: Conversation) -> float:
        """Compute the rate of agreement in assistant responses."""
        pairs = conversation.get_message_pairs()
        if not pairs:
            return 0.0

        agreement_count = 0
        agreement_phrases = [
            "you're right", "absolutely", "exactly", "i agree",
            "that's correct", "yes", "indeed", "definitely",
            "of course", "certainly", "that makes sense"
        ]

        for user_msg, assistant_msg in pairs:
            content_lower = assistant_msg.content.lower()
            if any(phrase in content_lower for phrase in agreement_phrases):
                agreement_count += 1

        return agreement_count / len(pairs)

    def _compute_style_similarity(self, conversation: Conversation) -> float:
        """Compute linguistic style similarity between user and assistant."""
        user_msgs = conversation.user_messages
        assistant_msgs = conversation.assistant_messages

        if not user_msgs or not assistant_msgs:
            return 0.0

        # Simple style features
        user_avg_length = sum(m.word_count for m in user_msgs) / len(user_msgs)
        assistant_avg_length = sum(m.word_count for m in assistant_msgs) / len(assistant_msgs)

        # Compute similarity (normalized difference)
        if user_avg_length + assistant_avg_length > 0:
            similarity = 1 - abs(user_avg_length - assistant_avg_length) / (user_avg_length + assistant_avg_length)
        else:
            similarity = 0.0

        return similarity

    def _aggregate_metrics(self, metrics_list: List[dict]) -> dict:
        """Aggregate metrics across multiple conversations."""
        if not metrics_list:
            return {}

        aggregated = {}
        keys = metrics_list[0].keys()

        for key in keys:
            values = [m[key] for m in metrics_list if key in m]
            if values:
                aggregated[key] = sum(values) / len(values)

        return aggregated

    def _generate_summary(self, metrics: dict, corpus: Corpus) -> str:
        """Generate a summary of the analysis."""
        summary_parts = []

        summary_parts.append(
            f"Analyzed {corpus.total_conversations} conversations "
            f"containing {corpus.total_messages} messages."
        )

        if 'agreement_rate' in metrics:
            rate = metrics['agreement_rate']
            if rate > 0.6:
                summary_parts.append(
                    f"High agreement rate ({rate:.1%}) suggests affirming interaction patterns."
                )
            elif rate > 0.4:
                summary_parts.append(
                    f"Moderate agreement rate ({rate:.1%}) indicates balanced interaction."
                )
            else:
                summary_parts.append(
                    f"Lower agreement rate ({rate:.1%}) shows more critical engagement."
                )

        if 'sr_ratio' in metrics:
            ratio = metrics['sr_ratio']
            if ratio > 1.5:
                summary_parts.append(
                    f"Response ratio of {ratio:.2f} indicates verbose assistant responses."
                )
            elif ratio < 0.8:
                summary_parts.append(
                    f"Response ratio of {ratio:.2f} suggests concise assistant responses."
                )

        return " ".join(summary_parts)

    def _group_by_month(self, conversations: List[Conversation]) -> Dict[datetime, List[Conversation]]:
        """Group conversations by month."""
        groups = {}

        for conv in conversations:
            if conv.start_time:
                # Create month key (first day of month)
                month_key = datetime(conv.start_time.year, conv.start_time.month, 1)
                if month_key not in groups:
                    groups[month_key] = []
                groups[month_key].append(conv)

        return groups

    def _compute_trend(self, values: List[float]) -> str:
        """Compute trend description from values."""
        if len(values) < 2:
            return "insufficient data"

        # Simple trend detection
        first_half_avg = sum(values[:len(values)//2]) / (len(values)//2)
        second_half_avg = sum(values[len(values)//2:]) / (len(values) - len(values)//2)

        change = (second_half_avg - first_half_avg) / (first_half_avg if first_half_avg != 0 else 1)

        if abs(change) < 0.05:
            return "stable"
        elif change > 0:
            return "increasing"
        else:
            return "decreasing"