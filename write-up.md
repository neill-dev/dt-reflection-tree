# Design Rationale: The Daily Reflection Tree
**Role:** Knowledge Engineer (BA/DS Candidate)

## 1. Psychological Grounding & Question Design
The core objective of this deterministic tree is to guide the user through a progressive state of self-awareness without triggering defensiveness. I designed the questions to avoid "moralizing"—the options validate the user's feelings while subtly mapping them to established psychological frameworks.

**Axis 1: Locus of Control (Julian Rotter)**
* **The Design:** I opened with "Where was the friction coming from?" because tired employees naturally want to vent. Giving them the option to blame "broken processes" creates psychological safety. 
* **The Pivot:** The follow-up questions force a pivot. If they chose external friction, the tree asks for their *reaction* to it. This maps directly to Rotter’s framework: even in highly external-locus situations, the user retains internal agency over their response.

**Axis 2: Orientation (Campbell's Entitlement vs. Organ's OCB)**
* **The Design:** Entitlement is largely invisible to the person experiencing it; it usually manifests as feeling "unsupported." I designed the questions to ask about a "significant interaction" rather than asking directly about effort. 
* **The Pivot:** By asking how their effort *felt* or what their core *frustration* was, the tree deterministically separates Organizational Citizenship Behavior (giving) from Psychological Entitlement (expecting). 

**Axis 3: Radius of Concern (Maslow & Batson)**
* **The Design:** The final axis bridges the gap to Self-Transcendence. Under stress, an employee's radius of concern shrinks to self-preservation. 
* **The Pivot:** The question "Who was at the center of that stress?" explicitly maps out the radius. The reflections aim for cognitive perspective-taking, reminding the self-centric user that they are part of a larger system.

## 2. Branching Logic & Trade-Offs
* **Deterministic Routing:** I utilized invisible `decision` nodes to route users based on prior answers. This ensures 100% predictability and auditability, removing the risk of LLM hallucination at runtime.
* **State Accumulation:** Instead of a rigid point system, the tree tags choices with `signals`. This allows the decision nodes to look for "dominant" traits.
* **The Trade-off:** The primary trade-off of a deterministic tree is the lack of open-ended venting. I mitigated this by ensuring the fixed options cover the most common corporate archetypes of frustration.