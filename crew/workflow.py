from .agents import QualityAnalysisAgent, GradingAgent, PricingAgent, ReportGeneratorAgent


def run_workflow(inputs: dict) -> dict:
    """Orchestrates the multi-agent pipeline and returns final JSON result."""
    qa = QualityAnalysisAgent()
    ga = GradingAgent()
    pa = PricingAgent()
    ra = ReportGeneratorAgent()

    analysis = qa.run(inputs)
    grade_info = ga.run(analysis)
    pricing_info = pa.run(grade_info.get("grade"), analysis)
    report = ra.run(inputs, analysis, grade_info, pricing_info)

    # Enrich output for UI
    output = report.copy()
    output["quality_score"] = analysis.get("quality_score")
    return output
