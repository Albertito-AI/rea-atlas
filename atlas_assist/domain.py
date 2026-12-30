"""Editorial aid for the evidence section of .github/pull_request_template.md."""

from collections import Counter

DESCRIPTION = (
    "Check a draft PR's validation claims against supplied evidence labels and "
    "revision IDs. Give each check a unique ID. Use opaque references only, "
    "excluding logs, credentials and private paths."
)
ID = {"type": "string", "minLength": 1, "maxLength": 80}
CHECK = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "id": ID, "revision": ID, "evidence_ref": ID,
        "basis": {"type": "string", "enum": ["real_run", "simulation", "source", "proposed"]},
        "reported": {"type": "string", "enum": ["passed", "failed", "unverified"]},
        "claims_real_coverage": {"type": "boolean"},
    },
    "required": ["id", "basis", "reported", "claims_real_coverage"],
}
SCHEMA = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "review_revision": ID,
        "checks": {"type": "array", "items": CHECK, "minItems": 1, "maxItems": 48},
    },
    "required": ["review_revision", "checks"],
}
EXAMPLE = {
    "review_revision": "revision-B",
    "checks": [
        {"id": "layout", "revision": "revision-A", "evidence_ref": "note-7",
         "basis": "simulation", "reported": "passed", "claims_real_coverage": True},
        {"id": "translations", "basis": "proposed", "reported": "unverified",
         "claims_real_coverage": False},
    ],
}


def analyse(data: dict) -> dict:
    rows = data["checks"]
    counts = Counter(row["id"] for row in rows)
    revision = data["review_revision"]
    issues = []
    gaps = []
    for index, row in enumerate(rows, 1):
        basis = row["basis"]
        reported = row["reported"]
        reasons = []
        if not row["id"].strip() or counts[row["id"]] > 1:
            reasons.append("Use a unique nonblank check ID.")
        if basis in {"proposed", "source"} and reported != "unverified":
            reasons.append("Separate source findings and proposals from executed results.")
        if row["claims_real_coverage"] and (basis != "real_run" or reported == "unverified"):
            reasons.append("Remove the claim of observed real coverage or supply real results.")
        if basis != "proposed":
            if not revision.strip() or row.get("revision") != revision:
                reasons.append("Identify the reviewed revision or mark the evidence as earlier work.")
            if not row.get("evidence_ref", "").strip():
                reasons.append("Supply a traceable evidence reference.")
        if reasons:
            issues.append({"check_number": index, "review": reasons})
        if reported != "passed" or reasons or basis != "real_run":
            gaps.append(index)
    return {
        "issues": issues,
        "without_consistent_real_pass_record": gaps,
        "scope": "One-based check positions. Labels only. Simulation results keep their "
                 "own scope. Evidence contents and human readiness remain unverified.",
    }
