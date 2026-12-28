"""AGENT 5 — Engineering Validation Agent: Formula preservation, SI units, physical bounds & terminology."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from app.agents.translation_agent import TranslationResult
from app.services.glossary_ru_uz import SI_UNIT_RU_TO_UZ
from app.services.pdf_extractor import detect_si_units, extract_formulas_from_text

# Physical impossibility detectors
_EFFICIENCY_OVER_100_RE = re.compile(
    r"(?:η|eta|кпд|fik|efficiency|foydali\s+ish\s+koeffitsiyenti)[^\n\d%]{0,20}(\d+(?:[\.,]\d+)?)\s*%",
    flags=re.IGNORECASE,
)
_NEGATIVE_KELVIN_RE = re.compile(
    r"(?:T\s*=\s*|harorat\s*=\s*|температура\s*=\s*)?(-\d+(?:[\.,]\d+)?)\s*K\b"
)
_NEGATIVE_PRESSURE_RE = re.compile(
    r"(?:P|p|bosim|давление)\s*=\s*(-\d+(?:[\.,]\d+)?)\s*(?:MPa|kPa|Pa|МПа|кПа)\b"
)


@dataclass
class ValidationIssue:
    code: str
    severity: str  # error | warning
    message: str


@dataclass
class ValidationReport:
    """Deterministic engineering validation result from Agent 5."""

    passed: bool
    score: float
    formula_match_rate: float
    si_unit_integrity: bool
    physical_bounds_ok: bool
    terminology_consistent: bool
    issues: list[ValidationIssue] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        return {
            "passed": self.passed,
            "score": self.score,
            "formula_match_rate": self.formula_match_rate,
            "si_unit_integrity": self.si_unit_integrity,
            "physical_bounds_ok": self.physical_bounds_ok,
            "terminology_consistent": self.terminology_consistent,
            "issues": [
                {"code": i.code, "severity": i.severity, "message": i.message}
                for i in self.issues
            ],
        }


def _normalize_formula_for_compare(formula: str) -> str:
    return re.sub(r"\s+", "", formula).strip()


class EngineeringValidationAgent:
    """AGENT 5: Runs 4 deterministic engineering checks on translated technical content."""

    agent_name = "validation_agent"

    async def validate(
        self,
        source_text: str,
        translation: TranslationResult,
        *,
        source_formulas: list[str] | None = None,
    ) -> ValidationReport:
        """Validate formula preservation, SI units, physical bounds, and terminology consistency."""
        issues: list[ValidationIssue] = []
        translated_text = translation.translated_text or ""

        # 1. Formula Preservation Check
        if source_formulas is not None:
            expected_formulas = [f.strip() for f in source_formulas if f.strip()]
        else:
            expected_formulas = [f.raw_text for f in extract_formulas_from_text(source_text)]

        if expected_formulas:
            norm_translated = _normalize_formula_for_compare(translated_text)
            matched = 0
            for formula in expected_formulas:
                if _normalize_formula_for_compare(formula) in norm_translated:
                    matched += 1
                else:
                    issues.append(
                        ValidationIssue(
                            code="formula_missing_or_corrupted",
                            severity="error",
                            message=f"Formula not preserved verbatim in translation: '{formula}'",
                        )
                    )
            formula_match_rate = round(matched / len(expected_formulas), 4)
        else:
            formula_match_rate = 1.0

        # 2. SI Unit Integrity Check
        src_units = detect_si_units(source_text)
        tgt_units = set(detect_si_units(translated_text))
        si_unit_integrity = True
        for unit in src_units:
            mapped = SI_UNIT_RU_TO_UZ.get(unit, unit)
            if unit not in tgt_units and mapped not in tgt_units:
                si_unit_integrity = False
                issues.append(
                    ValidationIssue(
                        code="si_unit_missing",
                        severity="error",
                        message=f"SI unit '{unit}' (expected '{mapped}') missing from translation",
                    )
                )

        # 3. Physical Bounds Check (η ≤ 100%, T ≥ 0 K, P ≥ 0 MPa)
        physical_bounds_ok = True
        combined_check_text = f"{source_text}\n{translated_text}"

        for match in _EFFICIENCY_OVER_100_RE.finditer(combined_check_text):
            val = float(match.group(1).replace(",", "."))
            if val > 100.0 or val < 0.0:
                physical_bounds_ok = False
                issues.append(
                    ValidationIssue(
                        code="physical_bound_efficiency",
                        severity="error",
                        message=f"Physically impossible efficiency value detected: {val}% (must be 0-100%)",
                    )
                )

        for match in _NEGATIVE_KELVIN_RE.finditer(combined_check_text):
            val = float(match.group(1).replace(",", "."))
            if val < 0.0:
                physical_bounds_ok = False
                issues.append(
                    ValidationIssue(
                        code="physical_bound_temperature",
                        severity="error",
                        message=f"Physically impossible absolute temperature detected: {val} K (< 0 K)",
                    )
                )

        for match in _NEGATIVE_PRESSURE_RE.finditer(combined_check_text):
            val = float(match.group(1).replace(",", "."))
            if val < 0.0:
                physical_bounds_ok = False
                issues.append(
                    ValidationIssue(
                        code="physical_bound_pressure",
                        severity="error",
                        message=f"Negative absolute pressure detected: {val} (< 0)",
                    )
                )

        # 4. Terminology Consistency Check
        terminology_consistent = True
        if translation.translation_status == "translated" and translation.source_lang == "ru":
            if translation.terminology_pairs:
                # Verify at least one bilingual pair is reflected in output
                any_present = any(
                    pair["uz"].split("—")[0].split("(")[0].strip().lower() in translated_text.lower()
                    for pair in translation.terminology_pairs
                )
                if not any_present:
                    terminology_consistent = False
                    issues.append(
                        ValidationIssue(
                            code="terminology_mismatch",
                            severity="warning",
                            message="Expected Uzbek glossary terms not found in translated text",
                        )
                    )

        # Composite score
        score = (
            0.40 * formula_match_rate
            + (0.25 if si_unit_integrity else 0.0)
            + (0.25 if physical_bounds_ok else 0.0)
            + (0.10 if terminology_consistent else 0.0)
        )
        score = round(score, 4)

        has_errors = any(i.severity == "error" for i in issues)
        passed = (not has_errors) and formula_match_rate == 1.0 and si_unit_integrity and physical_bounds_ok

        return ValidationReport(
            passed=passed,
            score=score,
            formula_match_rate=formula_match_rate,
            si_unit_integrity=si_unit_integrity,
            physical_bounds_ok=physical_bounds_ok,
            terminology_consistent=terminology_consistent,
            issues=issues,
        )
