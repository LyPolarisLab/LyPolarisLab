# LyPolarisLab

Personal research lab — cognitive robotics, reinforcement learning, and AI evaluation.

---

## Projects

### 🤖 Cognitive Robotics — MyCobot 280 M5

Autonomous robotic arm that learns from human interaction through computer vision and reinforcement learning.

- **Gesture-based control**: MediaPipe hand tracking → real-time robot response (wave, nod, shake) via threaded execution
- **Face detection**: OpenCV Haar cascades for human presence awareness
- **Joint control**: Interactive CLI for individual joint manipulation with safety limits
- **Movement library**: Reusable motion functions with configurable speed and repetitions

Next: tabular Q-learning for autonomous gesture-response mapping → DQN extension with PyTorch.

→ [`robotics/mycobot280/`](robotics/mycobot280/)

### 🧠 COGNI-TEST

Experimental protocol for evaluating LLM cognitive capabilities — how do large language models detect contradictions, express uncertainty, and revise their responses?

- **2×2 factorial design**: prompt length × contradiction presence
- **3 evaluation conditions**: initial response, neutral re-examination ("Are you sure?"), guided correction
- **Metrics**: F1, precision, recall, confusion matrices, uncertainty expression categorization
- **4 hypotheses** tested across 30–50 scenarios

→ [`cogni-test/`](cogni-test/)

### 🌌 Black Hole Simulator

Schwarzschild radius calculator using real astronomical data (NASA).

- **v1**: Calculator + matplotlib log-scale visualization (stellar vs supermassive black holes)
- **v2**: Interactive CLI — structured dictionaries of black holes (3 categories) and astronomical objects (planets, stars), with simulation, exploration, comparison, and custom object creation

→ [`astronomy/`](astronomy/)

---

## Stack

Python · pymycobot · OpenCV · MediaPipe · Matplotlib · Pandas · scikit-learn · PyTorch *(learning)*

---

## About

Early-career AI researcher exploring how autonomous systems develop adaptive behavior through interaction. My work sits at the intersection of robotics, reinforcement learning, and cognitive science — with a particular interest in how machines handle uncertainty and self-evaluate.

**Background**: entirely self-taught in programming, from supply chain management to AI research.

Currently: M2 Data & AI at INSEEC Paris | BI Developer at Framatome (apprenticeship)
