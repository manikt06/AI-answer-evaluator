from scorer.grammar import grammar_and_spelling_score
from scorer.similarity import semantic_similarity

def final_score(spelling_score, grammar_score, similarity):
    # All scores are expected to be in [0, 1]
    # Weights as per requirements
    spelling_w = 0.10
    grammar_w = 0.15
    similarity_w = 0.75
    final = (
        spelling_score * spelling_w +
        grammar_score * grammar_w +
        similarity * similarity_w
    )
    return final * 100  # Scale to 0-100 


def evaluate_answer(model_answer, student_answer):
    grammar_score, spelling_score = grammar_and_spelling_score(student_answer)
    similarity = semantic_similarity(model_answer, student_answer)
    overall = final_score(spelling_score, grammar_score, similarity)
    return {
        "semantic_similarity": round(similarity * 100, 2),
        "spelling_score": round(spelling_score * 100, 2),
        "grammar_score": round(grammar_score * 100, 2),
        "overall_score": round(overall, 2)
    } 