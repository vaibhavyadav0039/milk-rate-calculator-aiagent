from dataclasses import dataclass
from typing import Dict, Any
from utils.grader import evaluate_grade
from utils.pricing import compute_price
from utils.groq_client import generate_remarks


@dataclass
class QualityAnalysisAgent:
    """Analyzes the raw milk parameters and returns numeric scores, warnings, and a breakdown."""

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        fat = float(inputs.get("fat", 0.0))
        snf = float(inputs.get("snf", 0.0))
        farmer_no = inputs.get("farmer_no", "")

        remarks = []

        # Simple scoring based on fat and snf only
        fat_score = max(0, min(100, (fat / 6.0) * 100))
        snf_score = max(0, min(100, (snf / 10.0) * 100))
        
        # Quality score based on fat and snf
        quality_score = (fat_score * 0.5 + snf_score * 0.5)

        # Generate grade first for AI remarks
        grade, _ = evaluate_grade({"fat": fat, "snf": snf})
        
        # AI-generated remarks using Groq
        ai_remarks = generate_remarks(fat, snf, grade)
        remarks = [ai_remarks]

        breakdown = {
            "fat": fat_score,
            "snf": snf_score,
        }

        return {
            "fat": fat,
            "snf": snf,
            "farmer_no": farmer_no,
            "quality_score": quality_score,
            "breakdown": breakdown,
            "remarks": remarks,
        }


@dataclass
class GradingAgent:
    """Assigns grade based on analysis and domain rules."""

    def run(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        grade, reasons = evaluate_grade(analysis)
        return {"grade": grade, "grade_reasons": reasons}


@dataclass
class PricingAgent:
    """Computes a price per liter using grade and composition."""

    def run(self, grade: str, analysis: Dict[str, Any]) -> Dict[str, Any]:
        price = compute_price(grade, analysis)
        return {"price_per_liter": price}


@dataclass
class ReportGeneratorAgent:
    """Creates structured JSON (and later PDF/HTML) reports."""

    def run(self, inputs: Dict[str, Any], analysis: Dict[str, Any], grade_info: Dict[str, Any], pricing_info: Dict[str, Any]) -> Dict[str, Any]:
        report = {
            "farmer_no": inputs.get("farmer_no", "-"),
            "inputs": {k: inputs[k] for k in inputs.keys() if k in ["fat", "snf", "farmer_no"]},
            "quality_score": analysis.get("quality_score"),
            "breakdown": analysis.get("breakdown"),
            "remarks": analysis.get("remarks"),
            "grade": grade_info.get("grade"),
            "grade_reasons": grade_info.get("grade_reasons"),
            "price_per_liter": pricing_info.get("price_per_liter"),
        }
        return report
