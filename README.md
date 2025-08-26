# Symbiosis Agents Lab

## Core Problem
How can multi-agent systems achieve **long-term self-evolution** while forming **mutualistic symbiosis with humans**, rather than competitive replacement?

## Core Contribution
We propose a research path based on **three dimensions**:  
1. Open-ended evolution mechanisms,  
2. Cooperative & welfare-oriented metrics,  
3. Auditable frameworks for human-AI symbiosis.

## Core Value
Proving that human-AI symbiosis is not only a **technical possibility**, but also a **societal necessity** for sustainable progress and human flourishing.

## Team Consistency Score (TCS)

Minimal metric to extend AgentBench-style evaluations with a welfare-oriented dimension.

### Python API

```python
from symbiosis_agents_lab.metrics import evaluate_team_performance

agent_answers = ["42", "42", "41"]
ground_truth = "42"
print(evaluate_team_performance(agent_answers, ground_truth))
# {'avg_accuracy': 0.6666666666666666, 'team_consistency': 0.6666666666666666}
```

### Definition
- avg_accuracy: mean of per-agent exact match against ground truth
- team_consistency: mean pairwise string equality across agents (1 if equal else 0)

When agents < 2, team_consistency defaults to 1.0.
