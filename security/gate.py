"""Quality gate : bloque si une mesure dépasse la référence (security/baseline.json)."""
import json, os, sys
from pathlib import Path

def load(name):
    return json.loads(Path("reports", name).read_text(encoding="utf-8"))  # rapport absent = échec

counts = {
    "secrets": len(load("gitleaks.json")),
    "sast_error": sum(r["extra"]["severity"] in ("ERROR", "HIGH", "CRITICAL") for r in load("semgrep.json")["results"]),
    "cve_critical": sum(m["vulnerability"]["severity"] == "Critical" for m in load("grype.json")["matches"]),
    "cve_high": sum(m["vulnerability"]["severity"] == "High" for m in load("grype.json")["matches"]),
    "dast_high": sum(a["riskcode"] == "3" for s in load("zap.json")["site"] for a in s["alerts"]),
}
Path("reports/counts.json").write_text(json.dumps(counts, indent=2))
base_file = Path("security/baseline.json")
base = json.loads(base_file.read_text()) if base_file.exists() else None

lines = ["| Mesure | Actuel | Référence |", "|---|---|---|"]
lines += [f"| {k} | {v} | {base[k] if base else '-'} |" for k, v in counts.items()]
failed = [k for k, v in counts.items() if base and v > base[k]]
if base is None:
    lines.append("\nMode audit : pas de baseline, rien n'est bloqué.")
elif failed:
    lines.append("\nBLOQUÉ : " + ", ".join(failed))
else:
    lines.append("\nOK : aucune régression.")
report = "\n".join(lines)
print(report)
if os.getenv("GITHUB_STEP_SUMMARY"):
    Path(os.environ["GITHUB_STEP_SUMMARY"]).write_text(report, encoding="utf-8")
sys.exit(1 if failed else 0)
