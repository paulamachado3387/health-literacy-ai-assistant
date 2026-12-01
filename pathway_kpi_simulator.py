import json
from datetime import datetime, timedelta

class OncologyPathwayAnalyzer:
    """
    Open-source KPI & Bottleneck Analyzer for Oncology Patient Pathways.
    Developed within the MSc in Digital Competencies in Health (NOVA FCT).
    """

    # Clinical target thresholds in days (aligned with European/Portuguese oncology benchmarks)
    CLINICAL_BENCHMARKS = {
        "suspicion_to_first_consult": 7,
        "consult_to_diagnosis_complete": 14,
        "diagnosis_to_mdt_board": 7,
        "mdt_to_treatment_start": 10,
        "total_suspicion_to_treatment": 38
    }

    def __init__(self, patient_record: dict):
        self.record = patient_record

    def calculate_intervals(self) -> dict:
        fmt = "%Y-%m-%d"
        d_suspicion = datetime.strptime(self.record["referral_date"], fmt)
        d_consult = datetime.strptime(self.record["first_oncology_consult"], fmt)
        d_diagnosis = datetime.strptime(self.record["pathology_confirmed_date"], fmt)
        d_mdt = datetime.strptime(self.record["mdt_tumor_board_date"], fmt)
        d_treatment = datetime.strptime(self.record["treatment_start_date"], fmt)

        return {
            "suspicion_to_first_consult": (d_consult - d_suspicion).days,
            "consult_to_diagnosis_complete": (d_diagnosis - d_consult).days,
            "diagnosis_to_mdt_board": (d_mdt - d_diagnosis).days,
            "mdt_to_treatment_start": (d_treatment - d_mdt).days,
            "total_suspicion_to_treatment": (d_treatment - d_suspicion).days,
        }

    def evaluate_compliance(self) -> dict:
        intervals = self.calculate_intervals()
        report = {}
        for metric, days in intervals.items():
            target = self.CLINICAL_BENCHMARKS[metric]
            status = "ON_TARGET" if days <= target else f"DELAYED (+{days - target}d)"
            report[metric] = {
                "actual_days": days,
                "benchmark_days": target,
                "status": status
            }
        return report

if __name__ == "__main__":
    # Synthetic, anonymized sample case for workflow validation
    sample_patient = {
        "case_id": "SYNTH-ONC-001",
        "tumor_site": "Breast (Early Stage)",
        "referral_date": "2026-03-01",
        "first_oncology_consult": "2026-03-06",
        "pathology_confirmed_date": "2026-03-22",
        "mdt_tumor_board_date": "2026-03-27",
        "treatment_start_date": "2026-04-04"
    }

    analyzer = OncologyPathwayAnalyzer(sample_patient)
    evaluation = analyzer.evaluate_compliance()
    print(json.dumps(evaluation, indent=2))
