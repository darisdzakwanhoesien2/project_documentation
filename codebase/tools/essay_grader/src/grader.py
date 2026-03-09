from typing import Dict, List
import json

class EssayGrader:
    def __init__(self, rubric):
        self.rubric = rubric

    def grade(self, essay: str) -> Dict[str, float]:
        features = extract_features(essay)
        scores = {}

        for criterion in self.rubric["criteria"]:
            score = evaluate_criterion(criterion, features)
            scores[criterion["name"]] = score
            scores[f"{criterion['name']}_weighted"] = score * criterion["weights"]

        return {"total_score": sum(scores.values()), "scores": scores}

def evaluate_criterion(criterion: Dict, features: Dict) -> float:
    # Example: Score based on sentence length (simplified)
    if criterion["name"] == "Logical Consistency":
        return min(5, features["avg_sentence_length"] * 2)  # Placeholder
    else:
        return 3.0  # Default score
