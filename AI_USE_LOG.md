# AI USE LOG


- Course: SECB3203
- Assessment: Lab 7
- Student name: Tan Hui Shan
- Matric no: A24CS0197
- Group ID: n/a
- AI level: 1
- Tools cited: Google (2026). Gemini. Retrieved 27 November 2026 from https://gemini.google.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 27 November 2026, 09:50 PM
- Tool: Google (2026). Gemini. Retrieved 27 November 2026 from https://gemini.google.com
- Purpose: explain
- Prompt: What is the different of  self.name and self_.name?
- Output: Corrected the syntax from `self_.name` to `self._name` and explained that `self._name` is the internal attribute used for storage inside `__init__`, whereas `self.name` is the public read-only `@property` interface.
- Verified by: Compared with the Lab 7 T1 hint in the lab brief and ran `python -m pytest` on `DNASequence`.
- My change: Stored the attributes as `self._name` and `self._sequence` in `DNASequence.__init__` and returned them through `@property` methods without setters.
- Used in: src/models.py (DNASequence.__init__, DNASequence.name, DNASequence.sequence)

## Entry 2

- Date: 27 November 2026, 09:55 PM
- Tool: Google (2026). Gemini. Retrieved 27 November 2026 from https://gemini.google.com
- Purpose: explain
- Prompt: What is cls?
- Output: Explained that `cls` is the first parameter of a `@classmethod` representing the class itself (just as `self` represents an instance), allowing `cls(record_id, sequence)` to return the correct type even when called from a subclass.
- Verified by: Checked against the Lab 7 T2 specification and tested `DNASequence.from_fasta_record` with `python -m pytest`.
- My change: Implemented `from_fasta_record` as a `@classmethod` using `cls(record_id, sequence)` instead of hardcoding `DNASequence(...)`.
- Used in: src/models.py (DNASequence.from_fasta_record)

## Entry 3

- Date: 27 November 2026, 10:00 PM
- Tool: Google (2026). Gemini. Retrieved 27 November 2026 from https://gemini.google.com
- Purpose: explain
- Prompt: What is the uses of def (__repr__, __eq__,__hash__)?
- Output: Explained that `__repr__` formats the developer-facing string representation, `__eq__` defines value-based equality between `DNASequence` objects, and `__hash__` generates a matching hash so equal objects can be used in sets and dictionaries.
- Verified by: Checked against the Lab 7 T3 requirements and verified equality, hashing, and `repr()` output with `python -m pytest`.
- My change: Implemented `__repr__`, `__eq__`, and `__hash__` in `DNASequence` using the `(self._name, self._sequence)` tuple consistently.
- Used in: src/models.py (DNASequence.__repr__, DNASequence.__eq__, DNASequence.__hash__)
