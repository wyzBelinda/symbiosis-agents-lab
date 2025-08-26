from symbiosis_agents_lab.metrics import evaluate_team_performance


def test_metrics_all_correct_and_consistent():
    agent_answers = ["42", "42", "42"]
    ground_truth = "42"
    result = evaluate_team_performance(agent_answers, ground_truth)
    assert result["avg_accuracy"] == 1.0
    assert result["team_consistency"] == 1.0


def test_metrics_mixed_answers():
    agent_answers = ["42", "42", "41"]
    ground_truth = "42"
    result = evaluate_team_performance(agent_answers, ground_truth)
    assert result["avg_accuracy"] == 2 / 3
    assert result["team_consistency"] == 2 / 3


def test_metrics_empty_agents():
    agent_answers = []
    ground_truth = "42"
    result = evaluate_team_performance(agent_answers, ground_truth)
    assert result["avg_accuracy"] == 0.0
    assert result["team_consistency"] == 1.0


def test_metrics_single_agent():
    agent_answers = ["41"]
    ground_truth = "42"
    result = evaluate_team_performance(agent_answers, ground_truth)
    assert result["avg_accuracy"] == 0.0
    assert result["team_consistency"] == 1.0


