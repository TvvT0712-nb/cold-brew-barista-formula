# cold-brew rev77 — notes

Prize line first: paid 10, estimated win rate 0.70–0.75 (blind;
r1 1520/5745 at 0.559, now ~4271/6538). Not proven; parent
decides submission. User approved handling 2026-12-20.

## Winner (179 chars, unchanged)

> 100g Ag55 900um,sift300;150ppm/40alk,4-7d:bloom 100g 95C 45s+200g4C+200g ice(1:5).Seal 4C,stir@8h,18h;sour?+4h,bitter?-4h.150>20um.Brim4C,7d;1.30%TDS on coffee ice;salt .1g/250ml.

## Why rev77

Rev76 pinned filter pores and storage temp but left the quench
water ("+200g") temperatureless. The hot bloom only works if
the quench stops the heat at once: 100g at 95C + 200g at 4C vs
20–25C tap water is 43.1 vs 56.5–60.7 kJ of heat load, melting
129 vs 169–182g of the 200g ice (latent 334J/g, local cp calc).
A warm quench keeps the slurry hot, bitter extraction continues
at hot-bloom pace, and the 18h gate no longer matches. Fix:
"+200g" → "+200g4C" (+2 chars), paid by "coffee cubes" →
"coffee ice" (−2). Net 179/180 chars.

Earlier steps in the chain: one stir at 8h redistributes settled
grounds without repeated-agitation muddiness; salt is dosed
(.1g/250ml) instead of a variable pinch; coffee ice holds
1.30% TDS against melt dilution.

## Sources (2026-12-20)

- coffeebumper.com/how-hot-should-the-water-be-for-cold-brew —
  hot bloom 90–96C 30–45s, then 0–4C ice water; steep 2–5C, 18–24h.
- drinktrade.com/blogs/education/hot-bloom-cold-brew-hack —
  45s bloom, then cold water + ice to cool fast.
- coffeebumper.com/can-water-be-too-hot-for-cold-brew —
  Barista Hustle: 90–95C bloom on 10–20% of the water, rest ice-cold.

## Local check

Scorer is a screen, not a judge: rev77 beats every control
(rev76 quench-temp gap, rev75 vague filter, …, vague control);
over-limit text scores −1. `score_breakdown()` shows where the
points come from. Tradeoffs: needs fridge-cold water ready;
"coffee ice" is slightly less explicit than "cubes".
