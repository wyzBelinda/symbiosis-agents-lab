from __future__ import annotations

from statistics import mean
from typing import Dict, List


def evaluate_team_performance(agent_answers: List[str], ground_truth: str) -> Dict[str, float]:
    """
    Compute average accuracy and a simple Team Consistency Score (TCS) for a team of agents.

    - Accuracy: fraction of agents whose answer exactly equals the ground truth
    - Team Consistency Score: mean pairwise similarity across all agents (1 if strings equal else 0)

    When there are fewer than 2 agents, team consistency defaults to 1.0.
    """

    accuracy_scores = [1.0 if answer == ground_truth else 0.0 for answer in agent_answers]
    avg_accuracy = mean(accuracy_scores) if accuracy_scores else 0.0

    def string_similarity(a: str, b: str) -> float:
        return 1.0 if a == b else 0.0

    consistency_scores: List[float] = []
    for i in range(len(agent_answers)):
        for j in range(i + 1, len(agent_answers)):
            consistency_scores.append(string_similarity(agent_answers[i], agent_answers[j]))

    team_consistency = mean(consistency_scores) if consistency_scores else 1.0

    return {
        "avg_accuracy": avg_accuracy,
        "team_consistency": team_consistency,
    }


