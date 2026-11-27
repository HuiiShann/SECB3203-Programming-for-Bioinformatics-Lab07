# SECB3203 Lab 7 - Object-oriented programming

Student: Tan Hui Shan, A24CS0197

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/models.py` : DNASequence, BiologicalSample and SampleCollection (my code)
- `src/sequence_utils.py` : given, complete (Week 5 module). Do not edit it.
- `tests/` : visible tests and my own tests (`test_lab07_models.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
**Design decision:** `DNASequence` validates the sequence inside `__init__` (using `is_valid_dna`) and exposes `name` and `sequence` as read-only `@property` attributes backed by `_name` and `_sequence`. Validating in the constructor and preventing post-creation mutation guarantees that an invalid `DNASequence` object can never exist or enter downstream analysis, and keeps its hash and equality consistent when used in sets or dictionary keys.
