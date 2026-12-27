#!/usr/bin/env bash
# Démonstration : bash demo.sh casser   puis   bash demo.sh corriger
set -euo pipefail
F=routes/demoVuln.ts
case "${1:-}" in
  casser)
    cat > "$F" <<'TS'
import { type Request, type Response } from 'express'
// Faille volontaire pour la démonstration (fausse clé)
export const demoApiKey = 'q8Zr2LmX9vTs4KpW7nBy3HdJ6cFa1Ge5'
export function demoCalc (req: Request, res: Response) {
  res.send(String(eval(req.query.expr as string)))
}
TS
    git add "$F"; git commit -m "demo: code vulnérable"; git push ;;
  corriger)
    git rm -q "$F"; git commit -m "demo: correction"; git push ;;
  *) echo "Usage : bash demo.sh casser|corriger"; exit 1 ;;
esac
