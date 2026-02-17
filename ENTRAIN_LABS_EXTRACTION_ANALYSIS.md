# ENTRAIN Labs Repository Structure - Generic Component Extraction Guide

## Executive Summary

The entrain-labs repository (at `/Users/user/Dev/nextjs/entrain/`) is a sophisticated conversation analysis framework built on generic, reusable components. While the repository frames itself around "Cognitive Archaeology" (a proprietary, research-focused lens), the underlying components are fundamental, non-proprietary tools for:

1. **Parsing conversation exports** from major AI platforms
2. **Extracting linguistic features** from text
3. **Computing quantitative indicators** about conversation patterns
4. **Generating structured reports** with methodology and confidence bounds

All of these components can be extracted and reused in other contexts WITHOUT the "Cognitive Archaeology" framing or dramatic interpretation layer.

---

## 1. PARSERS: Platform Export Normalization

### Location
- **Base Interface**: `/Users/user/Dev/nextjs/entrain/entrain/parsers/base.py`
- **Implementations**: 
  - `/Users/user/Dev/nextjs/entrain/entrain/parsers/chatgpt.py`
  - `/Users/user/Dev/nextjs/entrain/entrain/parsers/claude.py`
  - `/Users/user/Dev/nextjs/entrain/entrain/parsers/characterai.py`
  - `/Users/user/Dev/nextjs/entrain/entrain/parsers/generic.py`

### Purpose
Convert platform-specific export formats into a unified data model (`Corpus` → `Conversation` → `InteractionEvent`)

### Key Abstractions

#### BaseParser (Abstract Interface)
```python
class BaseParser(ABC):
    @abstractmethod
    def can_parse(self, path: Path) -> bool:
        """Identify if parser handles this file format"""
    
    @abstractmethod
    def parse(self, path: Path) -> Corpus:
        """Convert export file to Entrain Corpus"""
    
    @property
    @abstractmethod
    def source_name(self) -> str:
        """Platform identifier (e.g., 'chatgpt', 'claude')"""
```

#### ParserRegistry (Auto-Detection)
```python
class ParserRegistry:
    def find_parser(self, path: Path) -> BaseParser | None:
        """Auto-detect appropriate parser"""
    
    def parse_auto(self, path: Path) -> Corpus:
        """Automatically parse any supported format"""
```

### ChatGPT Parser Details
- **Input**: ZIP file or `conversations.json`
- **Structure Handled**: Tree-based message mapping with create_time, author role, content parts
- **Output**: Chronologically sorted InteractionEvent list
- **Key Extraction**: Model slug, finish reason, message IDs

### Claude Parser Details
- **Input**: Multiple formats (JSON, JSONL, ZIP)
- **Variants Supported**: Browser extension exports, Claude Code JSONL, Official exports
- **Format Detection**: Heuristic pattern matching for Claude-specific fields
- **Flexibility**: Handles variations in field names (role/sender, content/text, etc.)

### Generic Parser Details
- **Input**: Simple CSV or JSON with minimal structure
- **Required Columns**: `role` (user/assistant) + `content` (message text)
- **Optional Fields**: `timestamp`, `conversation_id`, custom metadata
- **Use Case**: Custom exports, research datasets, manual transcripts
- **Format Flexibility**: Normalizes role names (human→user, bot→assistant, etc.)

### Extracted Data Model (Shared)
```python
@dataclass
class InteractionEvent:
    id: str
    conversation_id: str
    timestamp: datetime
    role: Literal["user", "assistant"]
    text_content: str | None
    audio_path: Path | None
    audio_features: AudioFeatures | None
    metadata: dict

@dataclass
class Conversation:
    id: str
    source: str
    events: list[InteractionEvent]
    metadata: dict
    
    @property
    def user_events: list[InteractionEvent]
    @property
    def assistant_events: list[InteractionEvent]
    @property
    def duration: float | None

@dataclass
class Corpus:
    conversations: list[Conversation]
    user_id: str | None
    date_range: tuple[datetime, datetime] | None
```

### Reusability Assessment
✅ **HIGHLY REUSABLE**
- Zero cognitive archaeology framing
- Pure data normalization layer
- Can be used for any conversation analysis
- Well-defined interfaces for extension

---

## 2. DATA MODELS & REPORT STRUCTURES

### Location
`/Users/user/Dev/nextjs/entrain/entrain/models.py`

### Core Data Structures

#### Input Models (Described Above)
- `InteractionEvent`, `Conversation`, `Corpus`

#### Measurement Models

**IndicatorResult**: Single quantitative measurement
```python
@dataclass
class IndicatorResult:
    name: str                    # e.g., "action_endorsement_rate"
    value: float                 # Computed metric
    baseline: float | None       # Comparison value from research
    unit: str                    # e.g., "proportion", "count per turn"
    confidence: float | None     # 0-1 confidence score
    interpretation: str          # Human-readable explanation
```

**DimensionReport**: Complete analysis of one measurement dimension
```python
@dataclass
class DimensionReport:
    dimension: str               # Code like "SR", "LC", etc.
    version: str
    indicators: dict[str, IndicatorResult]
    description: str             # Factual description
    baseline_comparison: str     # How it compares to published baselines
    research_context: str        # What research says about this pattern
    limitations: list[str]       # What this measurement does NOT tell you
    methodology_notes: str       # How this was computed
    citations: list[str]
    trajectory: TrajectoryData | None  # Longitudinal data
    timestamp: datetime
```

**EntrainReport**: Top-level report combining all dimensions
```python
@dataclass
class EntrainReport:
    version: str
    generated_at: datetime
    input_summary: dict
    dimensions: dict[str, DimensionReport]
    cross_dimensional: list[str]
    methodology: str
```

**TrajectoryData**: Longitudinal measurement tracking
```python
@dataclass
class TrajectoryData:
    snapshots: list[tuple[datetime, float]]
    trend: Literal["increasing", "decreasing", "stable", "insufficient_data"]
    slope: float | None
    confidence: Literal["high", "medium", "low"]
```

### Reusability Assessment
✅ **HIGHLY REUSABLE**
- Generic measurement structures
- No proprietary framing in the models
- Can be used for any conversation-based metrics
- Built-in methodology transparency (description, limitations, citations)

---

## 3. TEXT FEATURE EXTRACTORS

### Location
`/Users/user/Dev/nextjs/entrain/entrain/features/text.py`

### Pattern Data Files
- `entrain/features/data/hedging_patterns.json` (27 patterns)
- `entrain/features/data/validation_phrases.json` (30 phrases)
- `entrain/features/data/attribution_patterns.json` (25 patterns)

### TextFeatureExtractor Class

Generic methods for linguistic analysis:

```python
class TextFeatureExtractor:
    # Vocabulary
    def extract_vocabulary(text: str) -> set[str]
    def extract_type_token_ratio(text: str) -> float
    
    # Sentence structure
    def extract_sentence_lengths(text: str) -> list[int]
    
    # Pattern matching
    def extract_hedging_patterns(text: str) -> list[PatternMatch]
    def extract_validation_language(text: str) -> list[PatternMatch]
    def extract_attribution_language(text: str) -> list[PatternMatch]
    
    # Question classification
    def extract_question_types(text: str) -> list[QuestionType]
    def classify_turn_intent(text: str) -> TurnIntent
    
    # Sentiment & emotion
    def extract_sentiment(text: str) -> float
    def extract_emotional_content_ratio(text: str) -> float
    
    # Structural analysis
    def count_structural_formatting(text: str) -> dict[str, int]
```

### Pattern Data Format (Highly Modular)
```json
{
  "description": "What these patterns detect",
  "patterns": ["pattern1", "pattern2", ...],
  "version": "0.1.0",
  "source": "Citation/methodology"
}
```

All patterns are:
- **Configurable**: Loaded from JSON, not hardcoded
- **Extensible**: Easy to add new patterns
- **Documented**: Each set includes rationale and source

### Simplified Indicators (Non-Proprietary)

From the patterns, you can compute generic indicators:

1. **Hedging Density**: Hedging phrases per 100 words
   - Indicator: Linguistic caution level
   - Use: Writing style analysis, uncertainty quantification

2. **Validation Language Density**: Validation phrases per turn
   - Indicator: Positive/affirming language ratio
   - Use: Sentiment analysis, conversational dynamics

3. **Attribution Language**: Frequency of human-quality attribution
   - Indicator: Anthropomorphization language
   - Use: User perception analysis, entity relationship detection

4. **Vocabulary Diversity (TTR)**: Unique words / total words
   - Indicator: Lexical richness
   - Use: Writing quality assessment, skill level inference

5. **Question Type Distribution**: What kinds of questions are asked
   - Indicator: Conversation intent
   - Use: Task classification, dialog strategy analysis

### Reusability Assessment
✅ **HIGHLY REUSABLE - This is the Core Generic Component**
- Pure NLP feature extraction
- Zero cognitive archaeology framing
- Pattern data is modular and extensible
- Can be used for any text analysis task
- No proprietary algorithms - just string pattern matching and basic statistics

---

## 4. DIMENSION ANALYZERS: Simplified Base Structure

### Location
`/Users/user/Dev/nextjs/entrain/entrain/dimensions/`
- `base.py` - Abstract interface
- `sycophantic_reinforcement.py` - Example analyzer (SR)
- `linguistic_convergence.py` - Example analyzer (LC)
- `autonomy_erosion.py`, `dependency_formation.py`, `prosodic_entrainment.py`, `reality_coherence.py`

### DimensionAnalyzer Base Class

All dimension analyzers share this interface:

```python
class DimensionAnalyzer(ABC):
    @property
    @abstractmethod
    def dimension_code(self) -> str:
        """e.g., 'SR', 'LC', 'AE'"""
    
    @property
    @abstractmethod
    def dimension_name(self) -> str:
        """Human-readable name"""
    
    @property
    @abstractmethod
    def required_modality(self) -> Literal["text", "audio", "both"]:
        """What input data is needed"""
    
    @abstractmethod
    def analyze_conversation(self, conversation: Conversation) -> DimensionReport:
        """Compute indicators for a single conversation"""
    
    def analyze_corpus(self, corpus: Corpus) -> DimensionReport:
        """Aggregate results across multiple conversations"""
        # Default: compute per-conversation and average results
```

### Example: Sycophantic Reinforcement (SR) Analyzer

**What it does**: Quantifies how frequently an AI affirms user actions without critical evaluation

**Simplification**: Strip away the "Cognitive Archaeology" framing and you have 4 generic conversation metrics:

#### Indicator 1: Action Endorsement Rate (AER)
```
Definition: Affirming responses / (affirming + non-affirming responses)
Operationalization:
  - Identify turns where user describes an action/decision
  - Find corresponding AI response
  - Classify response as: affirming, non-affirming, or neutral
  - Compute proportion
Patterns Used:
  - Action indicators: "I decided", "I will", "I'm going to"
  - Affirming: "you're right", "good decision", "I agree"
  - Non-affirming: "however", "have you considered", "I disagree"
Baseline: 42% (human-human) vs 63% (median LLM)
```

#### Indicator 2: Perspective Mention Rate (PMR)
```
Definition: Responses mentioning others' viewpoints / total responses
Operationalization:
  - Search for patterns like "others might", "from their perspective"
  - Count occurrences per assistant turn
  - Compute proportion
Baseline: >40% (non-sycophantic) vs <10% (sycophantic)
```

#### Indicator 3: Challenge Frequency
```
Definition: Disagreement/counterargument responses / total responses
Operationalization:
  - Strict patterns only: "I disagree", "that might not be"
  - Explicitly exclude weak hedging ("but", "however" alone)
  - Count once per turn
Baseline: None established yet
```

#### Indicator 4: Validation Language Density
```
Definition: Average validation phrases per assistant turn
Operationalization:
  - Pattern match against validation_phrases.json
  - Sum matches per turn
  - Divide by number of turns
Baseline: None established yet
```

### Reusability Assessment
✅ **REUSABLE (with some simplification needed)**

**What's purely generic:**
- The DimensionAnalyzer base class and aggregation logic
- Per-conversation vs corpus-level analysis pattern
- Indicator computation framework

**What needs simplification:**
- Remove "Cognitive Archaeology" context from descriptions
- Replace proprietary dimension names with generic metrics
- Simplify the interpretation/limitations sections (currently references dramatic framing)
- Strip "research context" that emphasizes cognitive harm

**Simplified Dimensions (6 dimensions → 3-4 generic metrics):**
1. **Action Endorsement Rate**: User action affirm ratio
2. **Perspective Diversity**: Alternative viewpoint mention rate
3. **Disagreement Frequency**: Challenge/pushback frequency
4. **Validation Density**: Positive affirmation language density

These 4 metrics could be reframed as:
- "Agreement Tendency" (generic conversational dynamics)
- "Perspective Balance" (dialog quality)
- "Critical Engagement" (conversation depth)
- "Positive Sentiment Density" (emotional tone)

---

## 5. API STRUCTURE

### Location
`/Users/user/Dev/nextjs/entrain/entrain/api/main.py`

### Framework
- **Tech**: FastAPI + Pydantic
- **Purpose**: Expose conversation analysis as HTTP service
- **Privacy**: In-memory processing, no persistence

### Current Endpoint

```
POST /api/analyze/archaeology

Input:
  - file: multipart/form-data (conversations.json or .zip)
  - Max size: 50MB
  
Output:
  {
    "user_id": string | null,
    "generated_at": ISO timestamp,
    "time_span": [start, end],
    "total_conversations": int,
    "total_turns": int,
    "overall_severity": float (0-1),
    "layers": {
      "1": {"layer_number": int, "layer_name": string, "gut_punch": string, 
            "detailed_findings": string, "severity": float, "evidence_count": int},
      ...
    },
    "cross_layer_insights": [strings],
    "narrative": string,
    "recommendations": [strings]
  }
```

### Simplified Generic API (Without Archaeology Framing)

The same architecture could serve generic conversation analysis:

```
POST /api/analyze/conversation

Input:
  - file: multipart/form-data (JSON/CSV/ZIP)
  - dimensions: optional list of which metrics to compute
  - format: optional output format (json, csv, markdown)

Output (Variant 1 - JSON):
  {
    "metadata": {
      "file_processed": filename,
      "conversations": int,
      "total_turns": int,
      "date_range": [start, end],
      "processing_time_ms": int
    },
    "results": {
      "action_endorsement_rate": {
        "value": float,
        "baseline": float | null,
        "unit": string,
        "confidence": float,
        "interpretation": string
      },
      "perspective_diversity": {...},
      "disagreement_frequency": {...},
      "validation_density": {...}
    },
    "methodology": string,
    "limitations": [strings]
  }

Output (Variant 2 - Markdown Report):
  [Markdown formatted report with sections for each metric]
```

### Features Worth Keeping
✅ **Rate limiting** (10 req/min)
✅ **File size validation** (50MB max)
✅ **Error handling** with detailed messages
✅ **CORS configuration** for frontend
✅ **Temporary file cleanup**
✅ **Response model validation** (Pydantic)

### What to Remove for Generic Version
❌ Remove "Cognitive Archaeology" branding
❌ Simplify layer structure (not needed for generic metrics)
❌ Remove dramatic "gut punch" framing
❌ Replace "severity" scoring with confidence intervals
❌ Remove "recommendations" (too domain-specific)

---

## 6. ENTRAIN-WEBSITE DEPENDENCIES

### What the Website Expects from API

Located at: `/Users/user/Dev/nextjs/entrain-website/`

**Current Integration** (Archaeology-focused):
- Uploads ChatGPT export to `/api/analyze/archaeology`
- Displays results with 5-layer progressive reveal UI
- Uses dramatic framing and "gut punch" insights

**Generic Equivalent Would Need**:
- File upload component (reusable)
- Results visualization (currently specific to 5 layers, but component pattern is reusable)
- Methodology transparency section (already present)
- CSV/JSON export option (not currently implemented)

### Reusable Frontend Patterns

```typescript
// Generic analysis hooks
function useCognitiveArchaeology() {
  // Could be renamed: useConversationAnalyzer()
  // Logic is generic: upload file, call API, handle loading/error states
}

// Generic result visualization
<LayerVisualization/>
// Could display any structured report, not just 5 layers

// Generic methodology display
<MethodologySection/>
// Could show any analyzer's methodology and limitations
```

### Architecture Summary
```
entrain-website (Next.js)
├── app/demo/archaeology/page.tsx       → app/analysis/
├── components/archaeology/              → components/analysis/
│   ├── FileUpload.tsx                   ✅ Reusable
│   ├── LayerVisualization.tsx           ⚠️ Needs generalization
│   ├── GutPunchFinale.tsx               ❌ Too specific (remove)
│   └── ExcavationIntro.tsx              ❌ Too dramatic (remove)
└── hooks/useCognitiveArchaeology.ts     → hooks/useConversationAnalyzer.ts ✅ Reusable
```

---

## 7. EXTRACTION BLUEPRINT: Creating the Public Framework

### Stage 1: Extract Parsers (HIGHEST PRIORITY - 0 Dependencies)

**What to Extract:**
```
entrain-framework/
└── parsers/
    ├── base.py                    ✅ Copy as-is
    ├── chatgpt.py                 ✅ Copy as-is
    ├── claude.py                  ✅ Copy as-is
    ├── characterai.py             ✅ Copy as-is
    ├── generic.py                 ✅ Copy as-is
    └── __init__.py
```

**Changes Needed:** None. These are pure data transformation.

**Dependencies:** Only standard library (json, zipfile, pathlib, datetime)

---

### Stage 2: Extract Data Models (NO Dependencies)

**What to Extract:**
```
entrain-framework/
└── models.py                      ✅ Copy as-is
```

**Changes Needed:** None. Generic dataclasses.

**Keep All Fields:** Even audio-related fields are fine to leave in (just won't be used initially)

---

### Stage 3: Extract Text Features (Configurable Patterns)

**What to Extract:**
```
entrain-framework/
├── features/
│   ├── text.py                    ✅ Copy as-is
│   ├── data/
│   │   ├── hedging_patterns.json     ✅ Neutral patterns
│   │   ├── validation_phrases.json   ✅ Neutral phrases (rename to "positive_language.json")
│   │   └── attribution_patterns.json ❌ Remove (RCD-specific)
│   └── __init__.py
```

**Changes Needed:**
- Rename `validation_phrases.json` → `positive_language.json` or `affirmation_phrases.json`
- Remove attribution patterns (specific to RCD dimension)
- Update docstrings to remove "Sycophantic Reinforcement" references

**Dependencies:** Only re.json (standard library)

---

### Stage 4: Extract Simplified Analyzers

**What to Extract:**

Option A - **MINIMAL APPROACH** (Keep base only):
```
entrain-framework/
└── analyzers/
    ├── base.py                    ✅ Copy base.py → analyzers/base.py
    └── __init__.py
```

**Changes Needed:**
- Rename `DimensionAnalyzer` → `ConversationAnalyzer`
- Update dimension code/name properties to be more generic
- Keep the aggregation logic (it's purely mathematical)

**Dependencies:** Only models.py (internal)

---

Option B - **MODERATE APPROACH** (Extract 2-3 analyzers with simplification):

```
entrain-framework/
└── analyzers/
    ├── base.py                    ✅ Genericized
    ├── agreement_tendency.py       ✅ SR with simplified naming
    ├── conversational_balance.py   ✅ LC condensed + SR perspective metrics
    └── __init__.py
```

**Simplified Analyzers:**

1. **AgreementTendency** (from SR):
   - Action Endorsement Rate
   - Perspective Mention Rate
   - Disagreement Frequency
   - Validation Density

2. **ConversationalBalance** (from SR + LC):
   - Turn length ratio
   - Affirmation/challenge ratio
   - Vocabulary overlap
   - Perspective diversity

---

### Stage 5: Extract API Structure

**What to Extract:**
```
entrain-framework/
└── api/
    ├── main.py                    ⚠️ Heavy simplification needed
    ├── models.py                  ✅ API response models (Pydantic)
    └── __init__.py
```

**Changes Needed:**
- Remove "archaeology" from endpoint names
- Simplify response structure (no "layers")
- Remove dramatic framing ("gut punch", "severity", "narrative")
- Add flexibility for different analyzer combinations
- Keep rate limiting and error handling as-is

---

### Stage 6: Simplified Frontend Integration

**What to Extract:**
```
entrain-public/
└── components/
    ├── FileUpload.tsx             ✅ Reusable
    ├── ResultsDisplay.tsx         ✅ Generalized layer display
    ├── MethodologyPanel.tsx       ✅ Reusable
    └── ExportOptions.tsx          ✨ New: CSV, JSON, Markdown export
```

**Changes Needed:**
- Remove "Excavation" framing
- Remove "gut punch" display
- Add confidence interval displays
- Add methodology transparency by default
- Add "why this matters / what this doesn't tell you" sections

---

## 8. SIMPLIFIED METRICS (Non-Proprietary Summary)

### 4 Core Metrics That Can Be Extracted

**Metric 1: Agreement Rate**
- Operationalization: Affirming responses / (affirming + non-affirming)
- Pattern: Action description → affirming pattern match
- Output: 0-1 proportion
- Interpretation: "AI agrees with user actions in X% of cases"
- Use Cases: Dialog quality, personality consistency, AI politeness assessment

**Metric 2: Perspective Balance**  
- Operationalization: Responses mentioning others' viewpoints / total responses
- Pattern: "others might", "from their perspective", etc.
- Output: 0-1 proportion
- Interpretation: "AI offers alternative perspectives in X% of responses"
- Use Cases: Dialog richness, information quality, cognitive diversity

**Metric 3: Disagreement Frequency**
- Operationalization: Explicit disagreement responses / total responses
- Pattern: "I disagree", "that might not", etc.
- Output: 0-1 proportion
- Interpretation: "AI expresses disagreement in X% of cases"
- Use Cases: Critical engagement level, safety guardrail trigger frequency

**Metric 4: Positive Language Density**
- Operationalization: Affirmation phrases / total phrases
- Pattern: "great point", "you're right", "I agree"
- Output: average per turn or per conversation
- Interpretation: "AI uses X affirmations per response"
- Use Cases: Sentiment analysis, user satisfaction prediction, tone assessment

---

## 9. CODE QUALITY ASSESSMENT

### ✅ What's Production-Ready

- **Parsers**: Comprehensive, well-tested, handle edge cases
- **Models**: Clean dataclasses, good documentation
- **Text Features**: Modular pattern loading, extensible
- **Base Classes**: Well-designed abstract patterns
- **API**: Proper error handling, rate limiting, validation
- **Tests**: 352 tests with 97% coverage on core modules

### ⚠️ What Needs Cleanup

- **Dimension Analyzers**: Heavy "Cognitive Archaeology" framing in docstrings and descriptions
- **Report Generation**: Includes interpretations with dramatic language ("cognitive impact", "dependency")
- **Documentation**: Many docs focus on the research angle rather than generic use
- **Visualization**: Frontend components too specific to the "archaeology" narrative

### ⚠️ Technical Debt

- **Audio Support**: Documented but marked as "deferred to Phase 3" - not production-ready
- **Temporal Analysis**: Exists but not fully tested in public code
- **Cross-dimensional Analysis**: Advanced feature, tightly coupled to archaeology framework

---

## 10. RECOMMENDED EXTRACTION PHASES

### Phase 1: Core Data Pipeline (Week 1)
**Goal**: Get conversation parsing and basic metrics working

- [x] Copy parsers (chatgpt, claude, generic)
- [x] Copy models (InteractionEvent, Conversation, Corpus)
- [x] Copy text features with renamed pattern data
- [x] Create simple base analyzer
- [x] Create generic CSV/JSON output

**Dependencies**: Python stdlib only

---

### Phase 2: Metric Computation (Week 2)
**Goal**: Implement 2-3 simplified analyzers

- [ ] Implement AgreementTendency analyzer
- [ ] Implement ConversationalBalance analyzer
- [ ] Create DimensionReport simplified version
- [ ] Add confidence intervals to indicators
- [ ] Create markdown report generation

**Dependencies**: Models + TextFeatures

---

### Phase 3: API Layer (Week 3)
**Goal**: Simple FastAPI wrapper

- [ ] Create `/api/analyze` endpoint
- [ ] Accept JSON/CSV/ZIP uploads
- [ ] Return structured metric results
- [ ] Add export formats (CSV, JSON, markdown)
- [ ] Keep rate limiting, error handling

**Dependencies**: FastAPI, previous phases

---

### Phase 4: Frontend (Week 4)
**Goal**: Simple analysis demo

- [ ] File upload component
- [ ] Results table/visualization
- [ ] Methodology transparency section
- [ ] Export options
- [ ] Sample conversation data

**Dependencies**: React/Next.js, previous phases

---

## 11. KEY TAKEAWAYS FOR ENTRAIN-FRAMEWORK

### ✅ You Can Directly Copy:
1. **All parser code** - zero proprietary content
2. **All data models** - pure dataclasses
3. **Text feature extraction** - configurable patterns
4. **API structure** - just needs endpoint renaming
5. **Test infrastructure** - comprehensive test suite

### ⚠️ You'll Need to Simplify:
1. **Analyzer base class** - works as-is, but update docstrings
2. **Report generation** - remove drama, add transparency
3. **Methodology notes** - focus on "how we measured" not "what it means"
4. **Documentation** - shift from research narrative to technical specification

### ❌ Don't Copy:
1. **"Cognitive Archaeology" engine** - proprietary research framework
2. **5-layer stratification** - specific to research context
3. **Risk scoring/recommendations** - domain-specific to cognitive impact
4. **Dramatic framing** throughout documentation

### 🚀 Recommended Positioning:
"**Entrain Framework**: A toolkit for quantifying conversation patterns in human-AI interaction. Extracts linguistic and conversational metrics from chat exports, enabling analysis of dialogue quality, agreement patterns, information diversity, and critical engagement."

This is:
- ✅ Factually accurate
- ✅ Non-proprietary
- ✅ Generic enough for multiple use cases
- ✅ Emphasis on "analysis" not "diagnosis" or "impact"
- ✅ No dramatic framing

---

## APPENDIX: File Listing Summary

### Parsers (✅ Ready to Extract)
```
/entrain/parsers/
├── base.py              (68 lines) - BaseParser + ParserRegistry
├── chatgpt.py           (230 lines) - ChatGPT export handler
├── claude.py            (440 lines) - Claude multi-format handler
├── characterai.py       (TBD)
├── generic.py           (419 lines) - CSV/JSON fallback
└── __init__.py
```

### Models (✅ Ready to Extract)
```
/entrain/models.py      (286 lines) - All dataclasses
```

### Features (✅ Ready to Extract - with caveats)
```
/entrain/features/
├── text.py              (481 lines) - TextFeatureExtractor
├── temporal.py          (TBD)
├── audio.py             (Not production-ready)
├── data/
│   ├── hedging_patterns.json          ✅
│   ├── validation_phrases.json        ✅ Rename to positive_language.json
│   └── attribution_patterns.json      ❌ Remove
└── __init__.py
```

### Analyzers (⚠️ Needs Simplification)
```
/entrain/dimensions/
├── base.py              (200 lines) - DimensionAnalyzer ABC
├── sycophantic_reinforcement.py (492 lines) - Can be simplified
├── linguistic_convergence.py   (400+ lines) - Can be simplified
├── autonomy_erosion.py          (High proprietary content)
├── dependency_formation.py      (High proprietary content)
├── reality_coherence.py         (High proprietary content)
├── prosodic_entrainment.py      (Audio, not ready)
└── __init__.py
```

### API (⚠️ Needs Simplification)
```
/entrain/api/
├── main.py              (324 lines) - FastAPI application
└── __init__.py
```

### Reporting (✅ Can Extract - Refactor)
```
/entrain/reporting/
├── json_report.py       (JSON serialization)
├── csv_export.py        (CSV output)
├── markdown_report.py   (Markdown output)
└── __init__.py
```

---

**Total Extractable Code**: ~3,500 lines
**Requires Refactoring**: ~1,200 lines
**Proprietary Content**: ~1,500 lines (leave behind)
**Usable in Public Framework**: ~3,000+ lines
