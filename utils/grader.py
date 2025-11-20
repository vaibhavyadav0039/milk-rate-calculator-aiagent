from typing import Dict, Any, Tuple


def evaluate_grade(analysis: Dict[str, Any]) -> Tuple[str, list]:
    """Decide A/B/C/Reject using fat and SNF only.
    
    Rules:
    - Reject if fat < 2.5 or snf < 7.5
    - Grade A: fat >= 3.5, snf >= 8.5
    - Grade B: fat >= 3.0, snf >= 8.0
    - Else Grade C
    """
    fat = analysis.get("fat", 0.0)
    snf = analysis.get("snf", 0.0)
    
    reasons = []

    if fat < 2.5:
        reasons.append(f"Very low fat: {fat:.2f}% (Reject)")
        return "Reject", reasons
    if snf < 7.5:
        reasons.append(f"Very low SNF: {snf:.2f}% (Reject)")
        return "Reject", reasons

    # Grade A
    if fat >= 3.5 and snf >= 8.5:
        reasons.append("High quality - fat and SNF meet Grade A standards")
        return "A", reasons

    # Grade B
    if fat >= 3.0 and snf >= 8.0:
        reasons.append("Good quality - meets Grade B standards")
        return "B", reasons

    # Grade C
    reasons.append("Basic quality - Grade C")
    return "C", reasons
