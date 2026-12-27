import { type Request, type Response } from 'express'
// Faille volontaire pour la démonstration (fausse clé)
export const demoApiKey = 'q8Zr2LmX9vTs4KpW7nBy3HdJ6cFa1Ge5'
export function demoCalc (req: Request, res: Response) {
  res.send(String(eval(req.query.expr as string)))
}
