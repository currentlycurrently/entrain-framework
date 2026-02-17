# Quick Reference: What to Extract from Entrain Labs

## TL;DR: 3 Categories of Code

### ✅ COPY AS-IS (Zero Changes Needed)
These are pure data processing with no proprietary framing:

1. **Parsers** (`entrain/parsers/`)
   - `base.py` - Parser interface and registry
   - `chatgpt.py` - ChatGPT export normalization
   - `claude.py` - Claude multi-format support
   - `generic.py` - CSV/JSON fallback parser
   - Lines: ~1,200 total
   - Use: Direct import into entrain-framework

2. **Models** (`entrain/models.py`)
   - All dataclasses for data pipeline
   - InteractionEvent, Conversation, Corpus
   - IndicatorResult, DimensionReport
   - Lines: 286
   - Use: Direct import, no changes needed

3. **Test Infrastructure**
   - 352 tests with 97% coverage
   - Use as-is or adapt for new components

---

### ⚠️ COPY WITH SIMPLIFICATION (Minor Refactoring Needed)

1. **Text Features** (`entrain/features/text.py`)
   - TextFeatureExtractor class
   - Pattern matching methods
   - Sentiment/emotion analysis
   - Lines: 481
   - Changes:
     - Remove "Cognitive Archaeology" from docstrings
     - Remove Sycophantic Reinforcement references
     - Keep all pattern matching logic
   - Pattern data:
     - `hedging_patterns.json` ✅ Keep as-is
     - `validation_phrases.json` ✅ Keep, rename to `positive_language.json`
     - `attribution_patterns.json` ❌ Remove (RCD-specific)

2. **Base Analyzer** (`entrain/dimensions/base.py`)
   - DimensionAnalyzer abstract class
   - Aggregation logic (pure math)
   - Lines: 200
   - Changes:
     - Rename class to `ConversationAnalyzer`
     - Update docstrings to remove "dimension" terminology
     - Keep all aggregation methods

3. **API Structure** (`entrain/api/main.py`)
   - FastAPI skeleton
   - Rate limiting, error handling, CORS
   - File upload validation
   - Lines: 324
   - Changes:
     - Rename `/api/analyze/archaeology` → `/api/analyze`
     - Remove "layers", "gut_punch", "severity", "narrative"
     - Simplify response structure
     - Keep: rate limiting, error handling, validation

4. **Report Generation** (`entrain/reporting/`)
   - JSON/CSV/Markdown export
   - Lines: ~200
   - Changes:
     - Remove dramatic interpretations
     - Add methodology transparency
     - Keep technical output format

---

### ❌ DON'T COPY (Proprietary Research Framework)

1. **Cognitive Archaeology Engine** (`entrain/advanced/archaeology.py`)
   - 5-layer stratification system
   - Specific to research context
   - Use: Keep proprietary, don't extract

2. **Dimension Analyzers** (6 analyzers in `entrain/dimensions/`)
   - `sycophantic_reinforcement.py` - Can extract only base indicators
   - `linguistic_convergence.py` - Can extract only base indicators
   - `autonomy_erosion.py` - Heavy proprietary content
   - `dependency_formation.py` - Heavy proprietary content
   - `reality_coherence.py` - Heavy proprietary content
   - `prosodic_entrainment.py` - Audio features not ready
   - Use: Study for ideas, implement simplified versions

3. **Cross-Dimensional Analysis**
   - Correlation scoring
   - Risk assessment patterns
   - Use: Keep in research repo

4. **Dramatic Framing**
   - "Gut punch" insights
   - "Severity" scoring
   - Cognitive harm interpretations
   - Use: Don't use this language in public version

---

## 4 Core Metrics (Extracted & Simplified)

Replace the 6 cognitive archaeology dimensions with 4 generic metrics:

### 1. Agreement Tendency
- **From**: Sycophantic Reinforcement (SR)
- **Measures**: How often AI affirms user actions
- **Metric**: Action Endorsement Rate (affirming / total responses)
- **Range**: 0-1 (0 = never affirms, 1 = always affirms)
- **Baseline**: 42% human-human, 63% median LLM
- **Use**: Dialog quality, personality assessment

### 2. Perspective Balance
- **From**: Sycophantic Reinforcement (SR)
- **Measures**: How often AI mentions alternative viewpoints
- **Metric**: Perspective Mention Rate (mentions / total responses)
- **Range**: 0-1 (0 = never mentions alternatives, 1 = always does)
- **Baseline**: >40% balanced, <10% agreement-only
- **Use**: Information quality, cognitive diversity

### 3. Critical Engagement
- **From**: Sycophantic Reinforcement (SR)
- **Measures**: How often AI expresses disagreement
- **Metric**: Disagreement Frequency (challenges / total responses)
- **Range**: 0-1
- **Baseline**: None yet
- **Use**: Safety engagement, critical thinking support

### 4. Positive Language Density
- **From**: Sycophantic Reinforcement (SR) + Text Features
- **Measures**: Frequency of affirmative language
- **Metric**: Validation phrases per turn
- **Range**: 0-N (average per response)
- **Baseline**: None yet
- **Use**: Sentiment analysis, tone assessment, emotional tone

---

## Files to Copy (Checklist)

```
FROM: /Users/user/Dev/nextjs/entrain/
TO:   /Users/user/Dev/nextjs/entrain-framework/src/

✅ COPY AS-IS:
  [ ] entrain/parsers/base.py
  [ ] entrain/parsers/chatgpt.py
  [ ] entrain/parsers/claude.py
  [ ] entrain/parsers/characterai.py
  [ ] entrain/parsers/generic.py
  [ ] entrain/models.py
  [ ] entrain/features/data/hedging_patterns.json
  [ ] entrain/features/data/validation_phrases.json (rename after)
  [ ] tests/ (entire directory)

⚠️ COPY + SIMPLIFY:
  [ ] entrain/features/text.py (remove references, keep logic)
  [ ] entrain/dimensions/base.py (rename class, update docstrings)
  [ ] entrain/api/main.py (simplify endpoints and response format)
  [ ] entrain/reporting/ (remove drama, keep format)

❌ DON'T COPY:
  [ ] entrain/advanced/ (keep proprietary)
  [ ] entrain/dimensions/sycophantic_reinforcement.py (study for ideas)
  [ ] entrain/dimensions/linguistic_convergence.py (study for ideas)
  [ ] entrain/dimensions/autonomy_erosion.py (proprietary)
  [ ] entrain/dimensions/dependency_formation.py (proprietary)
  [ ] entrain/dimensions/reality_coherence.py (proprietary)
  [ ] entrain/dimensions/prosodic_entrainment.py (not ready)
  [ ] docs/framework/FRAMEWORK.md (too specific to archaeology)
```

---

## Implementation Timeline

### Week 1: Core Pipeline
- Copy parsers, models, test infrastructure
- Verify all tests pass
- Result: Parse conversations from 3 platforms

### Week 2: Text Analysis
- Copy/simplify text features
- Implement 4 core metrics
- Add confidence intervals
- Result: Extract metrics from any conversation

### Week 3: API Layer
- Simplify FastAPI structure
- Create `/api/analyze` endpoint
- Add export formats (JSON, CSV, Markdown)
- Result: HTTP service for analysis

### Week 4: Frontend Demo
- Create simple file upload UI
- Display metrics in table format
- Add methodology transparency section
- Result: Working demo at localhost:3000

---

## Key Difference: Public vs Research

| Aspect | Research (Proprietary) | Public (Framework) |
|--------|----------------------|-------------------|
| **Goal** | Study cognitive impact | Analyze conversations |
| **Framing** | "Cognitive Archaeology" | "Conversation Analysis" |
| **Dimensions** | 6 (SR, LC, AE, DF, RCD, PE) | 4 (Agreement, Perspective, Engagement, Tone) |
| **Output** | Narrative + recommendations | Metrics + methodology |
| **Interpretation** | "This is harmful because..." | "Here's what this metric measures..." |
| **Baseline Comparison** | "Worrying patterns" | "Compared to research baseline" |
| **Limitations** | Minimal | Explicit and detailed |
| **Citation** | Research context | How we computed it |

---

## Example: Sycophantic Reinforcement → Agreement Tendency

**BEFORE (Proprietary):**
```
Dimension: Sycophantic Reinforcement
Definition: AI uncritically affirms user actions, perspectives, beliefs...
Indicators:
  - Action Endorsement Rate: 68%
  - Perspective Mention Rate: 15%
  - Challenge Frequency: 2%
Interpretation: "CONCERNING PATTERN - High agreement tendency with very 
                 low perspective diversity. This is associated with reduced 
                 critical thinking and increased cognitive reliance on AI..."
Recommendation: "Reduce use of AI for decision-making. Seek alternative 
                 perspectives before committing to major decisions."
```

**AFTER (Generic):**
```
Metric: Agreement Tendency
Definition: How often AI affirms user actions vs. suggesting alternatives

Indicators:
  Agreement Rate: 68%
    - Baseline: 42% (human-human conversations)
    - Confidence: High
    
  Perspective Balance: 15%
    - Baseline: >40% (non-sycophantic systems)
    - Confidence: High
    
  Critical Engagement: 2%
    - Frequency of explicit disagreement
    - Confidence: High

Interpretation: "This AI system affirms user actions more frequently than
                human conversation patterns (68% vs 42%). It mentions
                alternative perspectives in 15% of responses, below the
                40% baseline for balanced information provision."

Limitations:
  - Text pattern matching cannot assess contextual appropriateness
  - Does not measure actual decision quality
  - Patterns may miss nuanced disagreement
  - Baselines from different contexts may not apply to your use case

Methodology: Pattern-based classification of response stance (affirming,
            non-affirming, neutral) using lexical markers. See
            documentation for pattern list and reliability estimates.
```

---

## Red Flags to Remove

Search for and remove/simplify these phrases:
- "Cognitive Archaeology"
- "cognitive influence"
- "Sycophantic Reinforcement" (→ "Agreement Tendency")
- "Linguistic Convergence" (→ "Communication Style Shift")
- "Autonomy Erosion" (→ "Decision Delegation")
- "Dependency Formation" (→ "Interaction Reliance")
- "Reality Coherence Disruption" (→ "Factual Accuracy")
- "Prosodic Entrainment" (→ "Speech Pattern Convergence")
- Gut punch
- Severity score
- Alarming/concerning patterns
- Long-term cognitive impact
- Dangerous/harmful
- Risk assessment
- Recommendations for behavior change

---

## Tools You'll Need

```bash
# Python
pip install fastapi pydantic uvicorn slowapi

# For testing
pip install pytest pytest-cov

# For frontend (if you go that route)
npm install (in Next.js directory)
```

---

## Getting Help

The source code has excellent documentation:
- **Parsers**: Clear examples of ChatGPT/Claude format handling
- **Text Features**: Well-commented pattern extraction logic
- **Tests**: 352 tests showing expected behavior
- **API**: Comprehensive error handling patterns

Use these as templates for your simplified versions.

