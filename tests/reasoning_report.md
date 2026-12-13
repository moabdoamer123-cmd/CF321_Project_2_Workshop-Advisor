# Reasoning Evidence

## Facts Asserted

### Workshop: FaceDetection
| Property | Value |
|---|---|
| rdf:type | ComputerVisionWorkshop |
| hasLevel | Beginner |
| hasDurationHours | 8 |
| hasSeats | 25 |
| hasTopic | Face Detection |

### Class: BeginnerAIWorkshop
| Property | Value |
|---|---|
| equivalentClass | AIWorkshop AND (hasLevel value Beginner) |

## Axiom Applied

- **Inheritance:** FaceDetection is typed as ComputerVisionWorkshop, which is a subclass of AIWorkshop => FaceDetection IN AIWorkshop
- **Definition:** BeginnerAIWorkshop = AIWorkshop AND (hasLevel value Beginner)
## Inferred Results

### FaceDetection in AIWorkshop
| Result | True |
| Reason | FaceDetection is a ComputerVisionWorkshop (subclass of AIWorkshop) |

### FaceDetection in BeginnerAIWorkshop
| Result | True |
| Reason | FaceDetection is AIWorkshop AND hasLevel is Beginner |

### DL Query Answers

| Query | Answer |
|---|---|
| AIWorkshop | {FaceDetection, ChatbotBasics, DeepVision, ObjectRecognition, TransformersTransform} |
| BeginnerAIWorkshop | {FaceDetection, ChatbotBasics} |
| ComputerVisionWorkshop | {FaceDetection, DeepVision, ObjectRecognition} |

### Functional Property Test: DeepVision
| Property | Value |
|---|---|
| hasLevel | Advanced |
| hasDurationHours | 16 |
| hasSeats | 15 |
| hasTopic | Deep Vision |
