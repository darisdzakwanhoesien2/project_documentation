import spacy
from transformers import pipeline

nlp = spacy.load("en_core_web_sm")
sentence_classifier = pipeline("text-classification", model="bert-base-uncased")

def extract_features(text):
    doc = nlp(text)
    features = {
        "avg_sentence_length": sum(len(sent) for sent in doc.sents) / len(doc.sents),
        "lexical_diversity": len(set([token.text.lower() for token in doc])) / len(doc),
        "grammar_errors": count_grammar_errors(text),  # Custom function
    }
    return features

def count_grammar_errors(text):
    """Simple grammar error counter (can be improved with Spacy rules)."""
    return sum(1 for token in nlp(text) if not token.is_alpha)

def calculate_weighted_score(raw_scores, criteria):
    """
    Calculate an overall score based on weighted criteria.

    Args:
        raw_scores (dict): Raw scores for each criterion (e.g., {"Thesis Strength": 4}).
        criteria (list): List of criteria with weights (from your JSON).

    Returns:
        float: Weighted average score (0-5).
    """
    total_weight = sum(c["weights"] for c in criteria)
    weighted_sum = sum(
        raw_scores.get(c["name"], 1) * c["weights"]
        for c in criteria
    )

    # Normalize to [0, 5] scale
    max_possible_score = sum(5 * c["weights"] for c in criteria)
    normalized_score = weighted_sum / total_weight

    return min(max(normalized_score, 1), 5)  # Clamp between 1 and 5
