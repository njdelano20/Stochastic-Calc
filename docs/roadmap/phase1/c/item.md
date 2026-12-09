---
title: Ch2 Loan Book Risk Engine
status: done
links: [phase1/d, phase1/f]
---
python/chapter02, built 2026-12-08: 12 stages (lessons 9-20), 22 stub functions, 30 grader tests (incl. a no-scipy check). Simulated 500-loan book (3 grades, PD 0.5/2/6%, EAD ~$1M lognormal, LGD 45%, one-factor rho 0.15) + SPY checks. 15/15 planted mistakes caught. Findings: real book P(>20 defaults) 15% vs binomial 0.4%; CLT 99% loss $9.0M vs simulated $24.7M; SPY monthly big-drop counts dispersion 2.7 (not Poisson); 5-sigma days 6,300x the normal rate; SPY annual mean 14.2% +/- 5.4%.
