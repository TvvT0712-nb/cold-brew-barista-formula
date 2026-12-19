# Cold Brew Barista Formula

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/TvvT0712-nb/cold-brew-barista-formula/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/TvvT0712-nb/cold-brew-barista-formula/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for the make.fun bounty
[The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f).

Estimated prize line (blind round): paid places 10; round 1 ranked
1520/5745 at win rate 0.559, so the top-10 threshold is estimated
at a win rate of roughly 0.70-0.75. Not submitted until local
evidence supports the line.

Seventieth revision (PROBLEM-GATE, med-roast specified +
two-sided sour/bitter taste gate; 150ppm water, 4-7d beans,
1.30% TDS endpoint, 20% bloom split quench, brim 7d storage,
salt per glass kept). `main.py` screens candidates and writes
the winner (178 characters) to `/output/entry.txt`:

> 100g med-roast coarse,sift;150ppm,4-7d:bloom 100g 95C 45s+200g cold+200g ice(1:5),stir.Seal 4C,stir@8h,18h;sour?+4h,bitter?-4h.Mesh>wet paper.Brim,7d;to 1.30%TDS;0.1g salt/250ml.

Local screen 420 vs restir variant 394, revision-69 control
381, vague 55. Not proven against the 0.70-0.75 estimate; not
submitted. No dependencies, no network.

Run it:

```sh
python3 main.py
python3 -m unittest -v
```

MIT licensed.
