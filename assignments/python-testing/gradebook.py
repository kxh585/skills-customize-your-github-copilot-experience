def add_score(scores, score):
    """Return a new score list with score added."""
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
    return scores + [score]


def average_score(scores):
    """Return the average score, or raise ValueError when there are no scores."""
    if not scores:
        raise ValueError("cannot calculate an average without scores")
    return sum(scores) / len(scores)


def letter_grade(score):
    """Return the letter grade for a score from 0 to 100."""
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"
