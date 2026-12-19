# cold-brew rev77 PROBLEM-GATE (2026-12-20)

Prize line first: paid 10, estimated win rate 0.70-0.75 (blind;
r1 1520/5745 at 0.559, now ~4271/6538). Not proven, not
submitted, not bundled. User approved handling 2026-12-20.

Phenomenon -> mechanism -> root cause: rev76 quantified filter
pores/storage temp, but quench water "+200g" had no temperature
(dropped in rev73 for chars). Hot-bloom method only works if
quench stops heat immediately: 100g 95C bloom + 200g water at
4C vs 20-25C tap changes heat load 43.1 vs 56.5-60.7 kJ, melting
129 vs 169-182g of the 200g ice (latent 334J/g, cp calc run
locally). Warm quench leaves slurry warm longer, extraction
keeps hot-bloom pace, bitter compounds keep pulling; 18h gate
calibrated for cold steep no longer matches. Root cause: last
thermal variable was a wordless gap.

Research (2026-12-20 web):
- https://coffeebumper.com/how-hot-should-the-water-be-for-cold-brew/
  hot bloom 90-96C 30-45s, then ice water 0-4C poured in to stop
  heat; refrigerated steep 2-5C 18-24h (matches Seal 4C,18h).
- https://www.drinktrade.com/blogs/education/hot-bloom-cold-brew-hack
  bloom 45s then cold water + ice to cool quickly, slow extraction.
- https://coffeebumper.com/can-water-be-too-hot-for-cold-brew/
  Barista Hustle: 90-95C bloom 10-20% water, rest ice-cold.

Real tool: local screen + thermal calc above. rev77 179 chars
score 585 > rev76 565 > rev75 527 > vague 55; over-limit -1.
Screen is not a judge.

Change of method: "+200g" -> "+200g4C" (+2 chars), paid by
"coffee cubes" -> "coffee ice" (-2). Net 179 chars.

179 chars:
> 100g Ag55 900um,sift300;150ppm/40alk,4-7d:bloom 100g 95C 45s+200g4C+200g ice(1:5).Seal 4C,stir@8h,18h;sour?+4h,bitter?-4h.150>20um.Brim4C,7d;1.30%TDS on coffee ice;salt .1g/250ml.

Bidirectional reverse: rivals say "add cold water and ice" or
nothing; tap-water variance sets slurry temp and melt fraction,
none specify quench temp. Own tradeoffs: needs fridge-cold
water ready; "coffee ice" slightly less explicit than cubes;
179/180 chars.

unittest 9/9, py_compile ok, entry 179 chars.
Honest boundary: no local judge; 0.70-0.75 not proven.
Do not submit as proven; parent decides.
