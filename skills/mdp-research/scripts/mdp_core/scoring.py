from fractions import Fraction

from .storage import MDPError

WEIGHTS = dict(user_value=25, demand_intensity=20, differentiation=20,
               technical_feasibility=15, business_value=10, market_space=10)


def opportunity_score(weights, scores):
    if set(weights) != set(WEIGHTS) or set(scores) != set(weights):
        raise MDPError("score_dimensions", "Exactly six declared dimensions are required.")
    if any(type(w) is not int or w < 0 for w in weights.values()) or sum(weights.values()) != 100:
        raise MDPError("score_weights", "Integer nonnegative weights must sum to 100.")
    if any(s is not None and (type(s) is not int or not 1 <= s <= 5) for s in scores.values()):
        raise MDPError("score_value", "Scores must be integer 1–5 or null.")
    low = sum(Fraction(w * (scores[k] if scores[k] is not None else 1), 5)
              for k, w in weights.items())
    high = sum(Fraction(w * (scores[k] if scores[k] is not None else 5), 5)
               for k, w in weights.items())
    coverage = sum(w for k, w in weights.items() if scores[k] is not None)
    return dict(min=float(low), max=float(high), coverage_pct=coverage,
                score=float(low) if coverage == 100 else None,
                interval_type="unknown-dimension bounds; not a confidence interval")
