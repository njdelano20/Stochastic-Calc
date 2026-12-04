---
title: stochcalc library + test harness
status: done
links: []
---
stochcalc/{calculus,discrete,brownian,ito,sde,measure,pricing,montecarlo,canonical}.py; tools/build_notebooks.py; tests run each notebook source and grade exercises. Canonical call: BS 10.45058; tree N=4000 err -3.1e-5, CN PDE 3000x1500 err -1.6e-5, quadrature err 2e-15.
