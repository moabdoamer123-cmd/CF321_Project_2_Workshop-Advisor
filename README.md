# Smart Workshop Recommender (CF321 Project 2)

## Problem definition

**Intended user:** A student choosing which workshop to attend during the IT workshop series.

**Knowledge the system needs:**
- **Workshop categories:** Distinct types such as AI workshops, Web workshops, Computer Vision workshops, and NLP workshops, organized in a class hierarchy.
- **Class hierarchy:** Base class `Workshop` with subcategories `AIWorkshop`, `ComputerVisionWorkshop`, `NLPWorkshop`, and `WebWorkshop`. ComputerVisionWorkshop and NLPWorkshop are both subclasses of AIWorkshop.
- **Skill levels:** Each workshop belongs to either Beginner or Advanced level, indicating the recommended audience skill level.

**Questions the system answers:**
- "Which workshops are AI workshops?" (type-checking)
- "Which AI workshops are suitable for beginners?" (class definition and inference)
- "Which workshops are Computer Vision workshops?" (type-checking)

**Inference made by the ontology:** Workshop instances that are subtypes of `AIWorkshop` are automatically inferred as members of `AIWorkshop`. Workshop instances that are `AIWorkshop` with a `hasLevel` value of `Beginner` are inferred as members of the defined class `BeginnerAIWorkshop`.

## Idea

Workshops are classified in a hierarchy; the reasoner infers extra classes and recommendations.

## Ontology

`ontology/workshops.owl` (same content in `workshops.ttl`).

**Classes**
- `Workshop` (base class)
- `AIWorkshop` (subclasses: `ComputerVisionWorkshop`, `NLPWorkshop`)
- `WebWorkshop`
- `Level` (beginner/advanced levels as individuals)

**Object property**
- `hasLevel` (functional): each workshop has exactly one level (Beginner or Advanced)

**Data properties**
- `hasDurationHours`: integer duration in hours for each workshop (datatype xsd:integer)
- `hasSeats`: available seat count for each workshop (datatype xsd:integer)
- `hasTopic`: topic string for each workshop (datatype xsd:string)

**Classes and axioms**
- `BeginnerAIWorkshop`: equivalent class = `AIWorkshop and hasLevel value Beginner`
- `AIWorkshop` and `WebWorkshop` are disjoint (AllDisjointClasses)

**Individuals**
- Workshops: `FaceDetection`, `ChatbotBasics`, `DeepVision`, `HTMLBasics`, plus additional workshops for each type
- Levels: `Beginner`, `Advanced`

## Demo script

**Prerequisites:**
1. Java Runtime Environment (JRE 8 or later) needed for HermiT reasoner
2. Protégé 5.6 (download and install)

**Live discussion steps:**

1. Open the ontology in Protégé:
   ```
   File > Open > select ontology/workshops.owl
   ```

2. Start the reasoner:
   - Click "Reasoner" in the bottom panel
   - Select "HermiT"
   - Click "Start"

3. Run the DL queries (Protégé > DL Query tab):
   - Query: `AIWorkshop`
     - Expected answer: `{'FaceDetection', 'ChatbotBasics', 'DeepVision', ...}`
     - Explanation: FaceDetection and DeepVision are ComputerVisionWorkshop, ChatbotBasics is NLPWorkshop – all are inferred as AIWorkshop.
   - Query: `BeginnerAIWorkshop`
     - Expected answer: `{'FaceDetection', 'ChatbotBasics', ...}`
     - Explanation: These are AIWorkshop with hasLevel Beginner.
   - Query: `ComputerVisionWorkshop`
     - Expected answer: `{'FaceDetection', 'DeepVision'}`
     - Explanation: Direct type assertion.

4. Demonstrate inference and functional property:
   - Change FaceDetection's hasLevel value to `Advanced`
   - Restart HermiT (Reasoner > Start)
   - Run `BeginnerAIWorkshop` query:
     - Expected: `{'ChatbotBasics'}` only (no FaceDetection)
     - Explanation: FaceDetection is now Advanced, so it is not BeginnerAIWorkshop.
   - Revert FaceDetection's level back to `Beginner` for a consistent ontology.

## Demo script (Python)

1. Install dependencies:
   ```bash
   pip install owlready2 rdflib
   ```
   (Requires Java Runtime Environment for HermiT reasoner)

2. Run all tests:
   ```bash
   python tests/run_tests.py
   ```
   Output written to `tests/test_results.md`

3. Generate reasoning evidence:
   ```bash
   python tests/run_tests.py --reasoning
   ```
   Output written to `tests/reasoning_report.md`

## Requirements

- Python 3.7+
- Java Runtime Environment (JRE 8 or later, required for HermiT)
- Dependencies: owlready2, rdflib

**requirements.txt**
```
owlready2==1.12.8
rdflib==6.3.2
```
(Version pins recommended for reproducibility.)
