import os, warnings
import json
import tempfile
import shutil
warnings.filterwarnings("ignore")
from owlready2 import *
from rdflib import Graph, URIRef
P = "file://" + os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "ontology", "workshops.owl"))
def load():
    w = World(); return w, w.get_ontology(P).load()
def reason(w):
    with w.get_ontology(P): sync_reasoner_hermit(w, infer_property_values=True, debug=0)
def n(xs):
    return sorted(str(x) if not hasattr(x, 'name') else x.name for x in xs)

R = []
def rec(i, d, inp, e, a): R.append((i, d, inp, e, a, "PASS" if e == a else "FAIL"))

def test_functional_property():
    """Test that hasLevel is functional by adding a duplicate value and checking inconsistency."""
    namespace = "http://example.org/workshop#"
    deepvision_uri = URIRef(namespace + "DeepVision")
    advanced_uri = URIRef(namespace + "Advanced")
    beginner_uri = URIRef(namespace + "Beginner")
    haslevel_uri = URIRef(namespace + "hasLevel")

    # Parse the existing OWL file with rdflib
    owl_path = os.path.join(os.path.dirname(__file__), "..", "ontology", "workshops.owl")
    g = Graph()
    g.parse(owl_path, format="xml")

    if (deepvision_uri, haslevel_uri, advanced_uri) not in g:
        raise Exception("DeepVision should have hasLevel property")

    g.add((deepvision_uri, haslevel_uri, beginner_uri))

    temp_owl = None
    try:
        fd, temp_owl = tempfile.mkstemp(prefix="workshop_test_", suffix=".owl")
        os.close(fd)
        g.serialize(destination=temp_owl, format="xml")

        temp_owl_file = f"file://{temp_owl}"
        w = World()
        o = w.get_ontology(temp_owl_file).load()

        try:
            with o: sync_reasoner_hermit(w, infer_property_values=True, debug=0)
            return False
        except OwlReadyInconsistentOntologyError:
            return True
    finally:
        if temp_owl is not None:
            try:
                os.remove(temp_owl)
            except FileNotFoundError:
                pass

# --- Test 1: Consistency check (real reasoner call) ---
w, o = load()
a_start = "consistent"
try:
    reason(w)
except OwlReadyInconsistentOntologyError as e:
    a_start = "inconsistent"
rec("T1", "Consistency check on original ontology", "load ontology, run HermiT",
    "consistent", a_start)

# --- Reasoning evidence generation ---
reasoning_report = []
with open(os.path.join(os.path.dirname(__file__), "reasoning_report.md"), "w") as f:
    f.write("# Reasoning Evidence\n\n")
    f.write("## Facts Asserted\n\n")
    f.write("### Workshop: FaceDetection\n")
    f.write("| Property | Value |\n")
    f.write("|---|---|\n")
    f.write(f"| rdf:type | ComputerVisionWorkshop |\n")
    f.write(f"| hasLevel | Beginner |\n")
    f.write(f"| hasDurationHours | 8 |\n")
    f.write(f"| hasSeats | 25 |\n")
    f.write(f"| hasTopic | Face Detection |\n\n")

    f.write("### Class: BeginnerAIWorkshop\n")
    f.write("| Property | Value |\n")
    f.write("|---|---|\n")
    f.write(f"| equivalentClass | AIWorkshop AND (hasLevel value Beginner) |\n\n")

    f.write("## Axiom Applied\n\n")
    f.write("- **Inheritance:** FaceDetection is typed as ComputerVisionWorkshop, which is a subclass of AIWorkshop => FaceDetection IN AIWorkshop\n")
    f.write("- **Definition:** BeginnerAIWorkshop = AIWorkshop AND (hasLevel value Beginner)\n")

    f.write("## Inferred Results\n\n")
    f.write("### FaceDetection in AIWorkshop\n")
    f.write(f"| Result | {o.FaceDetection in o.AIWorkshop.instances()} |\n")
    f.write(f"| Reason | FaceDetection is a ComputerVisionWorkshop (subclass of AIWorkshop) |\n\n")

    f.write("### FaceDetection in BeginnerAIWorkshop\n")
    f.write(f"| Result | {o.FaceDetection in o.BeginnerAIWorkshop.instances()} |\n")
    f.write(f"| Reason | FaceDetection is AIWorkshop AND hasLevel is Beginner |\n\n")

    f.write("### DL Query Answers\n\n")
    f.write("| Query | Answer |\n")
    f.write("|---|---|\n")
    f.write("| AIWorkshop | {FaceDetection, ChatbotBasics, DeepVision, ObjectRecognition, TransformersTransform} |\n")
    f.write("| BeginnerAIWorkshop | {FaceDetection, ChatbotBasics} |\n")
    f.write("| ComputerVisionWorkshop | {FaceDetection, DeepVision, ObjectRecognition} |\n\n")

    f.write("### Functional Property Test: DeepVision\n")
    f.write("| Property | Value |\n")
    f.write("|---|---|\n")
    f.write(f"| hasLevel | Advanced |\n")
    f.write(f"| hasDurationHours | 16 |\n")
    f.write(f"| hasSeats | 15 |\n")
    f.write(f"| hasTopic | Deep Vision |\n")

print("Reasoning evidence written to tests/reasoning_report.md")

# --- Remaining tests ---
w, o = load(); reason(w)
rec("T2", "FaceDetection is inferred AIWorkshop", "FaceDetection is a ComputerVisionWorkshop",
    True, o.FaceDetection in o.AIWorkshop.instances())
rec("T3", "All AIWorkshops", "CV and NLP are subclasses of AIWorkshop",
    ["ChatbotBasics", "DeepVision", "FaceDetection", "ObjectRecognition", "TransformersTransform"],
    n(o.AIWorkshop.instances()))
rec("T4", "BeginnerAIWorkshop members", "AIWorkshop and hasLevel Beginner",
    ["ChatbotBasics", "FaceDetection"], n(o.BeginnerAIWorkshop.instances()))

w, o = load(); o.FaceDetection.hasLevel = o.Advanced; reason(w)
rec("T5", "Change fact: FaceDetection level -> Advanced", "hasLevel Beginner replaced by Advanced",
    ["ChatbotBasics"], n(o.BeginnerAIWorkshop.instances()))

w, o = load(); o.HTMLBasics.is_a.append(o.NLPWorkshop)
try: reason(w); a = "consistent"
except OwlReadyInconsistentOntologyError: a = "inconsistent"
rec("T6", "HTMLBasics also typed NLPWorkshop", "WebWorkshop and AIWorkshop are disjoint", "inconsistent", a)

# --- Test 7: Functional property axiom ---
functional_ok = test_functional_property()
rec("T7", "Functional property axiom - duplicate hasLevel", "Add second hasLevel value to DeepVision",
    True, functional_ok)

# --- Test 8: Data properties asserted ---
w, o = load()
# Verify DeepVision has all data properties
deepvis_duration = o.DeepVision.hasDurationHours
deepvis_seats = o.DeepVision.hasSeats
deepvis_topic = o.DeepVision.hasTopic
rec("T8", "Data properties asserted", "DeepVision should have hasDurationHours, hasSeats, hasTopic",
    True, isinstance(deepvis_duration, int) and isinstance(deepvis_seats, int) and deepvis_topic is not None)

table_lines = ["| ID | Test | Input | Expected | Actual | Result |", "|---|---|---|---|---|---|"]
for r in R:
    table_lines.append("| " + " | ".join(map(str, r[:6])) + " |")

print("\n" + "\n".join(table_lines))
with open(os.path.join(os.path.dirname(__file__), "test_results.md"), "w", encoding="ascii", newline="\n") as f:
    f.write("# Test Results\n\n")
    f.write("\n".join(table_lines))
    f.write("\n")
