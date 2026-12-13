# Test Results

| ID | Test | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| T1 | Consistency check on original ontology | load ontology, run HermiT | consistent | consistent | PASS |
| T2 | FaceDetection is inferred AIWorkshop | FaceDetection is a ComputerVisionWorkshop | True | True | PASS |
| T3 | All AIWorkshops | CV and NLP are subclasses of AIWorkshop | ['ChatbotBasics', 'DeepVision', 'FaceDetection', 'ObjectRecognition', 'TransformersTransform'] | ['ChatbotBasics', 'DeepVision', 'FaceDetection', 'ObjectRecognition', 'TransformersTransform'] | PASS |
| T4 | BeginnerAIWorkshop members | AIWorkshop and hasLevel Beginner | ['ChatbotBasics', 'FaceDetection'] | ['ChatbotBasics', 'FaceDetection'] | PASS |
| T5 | Change fact: FaceDetection level -> Advanced | hasLevel Beginner replaced by Advanced | ['ChatbotBasics'] | ['ChatbotBasics'] | PASS |
| T6 | HTMLBasics also typed NLPWorkshop | WebWorkshop and AIWorkshop are disjoint | inconsistent | inconsistent | PASS |
| T7 | Functional property axiom - duplicate hasLevel | Add second hasLevel value to DeepVision | True | True | PASS |
| T8 | Data properties asserted | DeepVision should have hasDurationHours, hasSeats, hasTopic | True | True | PASS |
