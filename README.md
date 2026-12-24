# Stochastic Processes: A Problem-Driven Textbook

A textbook built from Roman Paolucci's Free College Stochastic Processes course. One page per homework problem: each page teaches exactly the concepts that problem needs, then works a symbolic sample problem, then drills five distinct word problems. Part I is complete: sixteen chapters from probability foundations to Brownian motion and synthesis (300 lessons). Part II, stochastic calculus proper, is complete: Chapters 17--24, from the Itô integral through American options to Beyond Black--Scholes (460 lessons in all).

**The whole book:** [textbook.pdf](textbook.pdf)

## Chapter 1: Probability Foundations

### Lesson 1 — [The Event Space](chapter-01/page-01-event-space.pdf)
Random experiment, sample space, outcome, event, set operations (union, intersection, complement).
[Word problems](chapter-01/page-01-problems.pdf) · [Answers](chapter-01/page-01-answers.pdf)

### Lesson 2 — [The Measure](chapter-01/page-02-measure.pdf)
The three axioms, complement rule, addition rule, the four atoms, mutually exclusive.
[Word problems](chapter-01/page-02-measure-problems.pdf) · [Answers](chapter-01/page-02-measure-answers.pdf)

### Lesson 3 — [Counting Outcomes](chapter-01/page-03-counting.pdf)
Equally likely outcomes, the multiplication principle, counting by complement, counting by cases, count versus probability.
[Word problems](chapter-01/page-03-counting-problems.pdf) · [Answers](chapter-01/page-03-counting-answers.pdf)

### Lesson 4 — [Ordered versus Unordered](chapter-01/page-04-ordered.pdf)
Permutations, combinations, the swap test, choosing from subgroups, favourable over total.
[Word problems](chapter-01/page-04-ordered-problems.pdf) · [Answers](chapter-01/page-04-ordered-answers.pdf)

### Lesson 5 — [Sequential Sampling](chapter-01/page-05-sequential.pdf)
Conditional probability, the shrinking pool, the multiplication rule, sequential versus simultaneous draws, "given" versus "and".
[Word problems](chapter-01/page-05-sequential-problems.pdf) · [Answers](chapter-01/page-05-sequential-answers.pdf)

### Lesson 6 — [Partitions and Total Probability](chapter-01/page-06-partitions.pdf)
Partition, the law of total probability, weighted average, why the unweighted average is wrong, the partition as a choice.
[Word problems](chapter-01/page-06-partitions-problems.pdf) · [Answers](chapter-01/page-06-partitions-answers.pdf)

### Lesson 7 — [Bayes' Rule](chapter-01/page-07-bayes.pdf)
Bayes' rule, prior and posterior, the base rate, the two errors, flipping the conditional.
[Word problems](chapter-01/page-07-bayes-problems.pdf) · [Answers](chapter-01/page-07-bayes-answers.pdf)

### Lesson 8 — [Independence and Mutual Exclusivity](chapter-01/page-08-independence.pdf)
Independence, mutually exclusive, the product test, the zero-overlap test, the theorem that mutually exclusive events with positive probabilities cannot be independent.
[Word problems](chapter-01/page-08-independence-problems.pdf) · [Answers](chapter-01/page-08-independence-answers.pdf)

### [Chapter 1 Dictionary](chapter-01/dictionary-01.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 1 Quiz](chapter-01/quiz-01.pdf)
Eight fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 2: Random Variables, Expectation, and Synthesis

### Lesson 9 — [A Discrete Probability Law](chapter-02/page-09-pmf.pdf)
PMF, normalization, CDF for a discrete variable, survival function.
[Word problems](chapter-02/page-09-pmf-problems.pdf) · [Answers](chapter-02/page-09-pmf-answers.pdf)

### Lesson 10 — [The Binomial Distribution](chapter-02/page-10-binomial.pdf)
Bernoulli trial, binomial PMF, mean np, variance np(1 − p), tails via the survival function.
[Word problems](chapter-02/page-10-binomial-problems.pdf) · [Answers](chapter-02/page-10-binomial-answers.pdf)

### Lesson 11 — [The Poisson Distribution](chapter-02/page-11-poisson.pdf)
Poisson process and rate, Poisson PMF, mean equals variance, scaling the rate by time.
[Word problems](chapter-02/page-11-poisson-problems.pdf) · [Answers](chapter-02/page-11-poisson-answers.pdf)

### Lesson 12 — [The Exponential Distribution](chapter-02/page-12-exponential.pdf)
Waiting time, PDF and survival, mean 1/λ, memoryless property, Poisson pairing, units (hours vs minutes).
[Word problems](chapter-02/page-12-exponential-problems.pdf) · [Answers](chapter-02/page-12-exponential-answers.pdf)

### Lesson 13 — [Expectation and Variance](chapter-02/page-13-expectation.pdf)
Expectation, E[X²] and variance, linear transformation Y = aX + b.
[Word problems](chapter-02/page-13-expectation-problems.pdf) · [Answers](chapter-02/page-13-expectation-answers.pdf)

### Lesson 14 — [Covariance and Sums](chapter-02/page-14-covariance.pdf)
Covariance, variance of a sum, variance of a difference, independence and covariance.
[Word problems](chapter-02/page-14-covariance-problems.pdf) · [Answers](chapter-02/page-14-covariance-answers.pdf)

### Lesson 15 — [Joint Distributions](chapter-02/page-15-joint.pdf)
Joint PMF, marginals, E[XY] and covariance, independence of random variables.
[Word problems](chapter-02/page-15-joint-problems.pdf) · [Answers](chapter-02/page-15-joint-answers.pdf)

### Lesson 16 — [Continuous Densities](chapter-02/page-16-densities.pdf)
PDF, normalization by integration, CDF by integrating, expectation by integrating, a single point has no area.
[Word problems](chapter-02/page-16-densities-problems.pdf) · [Answers](chapter-02/page-16-densities-answers.pdf)

### Lesson 17 — [Pairwise versus Mutual Independence](chapter-02/page-17-pairwise.pdf)
Pairwise independence, mutual independence, the check.
[Word problems](chapter-02/page-17-pairwise-problems.pdf) · [Answers](chapter-02/page-17-pairwise-answers.pdf)

### Lesson 18 — [Two-Stage Models](chapter-02/page-18-two-stage.pdf)
Mixture, mixture density, mean by total expectation, posterior for the stage.
[Word problems](chapter-02/page-18-two-stage-problems.pdf) · [Answers](chapter-02/page-18-two-stage-answers.pdf)

### Lesson 19 — [Averages: LLN and CLT](chapter-02/page-19-averages.pdf)
Sample mean, its mean and variance, weak law of large numbers, central limit theorem, standardizing.
[Word problems](chapter-02/page-19-averages-problems.pdf) · [Answers](chapter-02/page-19-averages-answers.pdf)

### Lesson 20 — [Poisson Thinning and Synthesis](chapter-02/page-20-thinning.pdf)
Thinning, the thinned count is Poisson, law of total expectation, law of total variance, the exponential series.
[Word problems](chapter-02/page-20-thinning-problems.pdf) · [Answers](chapter-02/page-20-thinning-answers.pdf)

### [Chapter 2 Dictionary](chapter-02/dictionary-02.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 2 Quiz](chapter-02/quiz-02.pdf)
Twelve fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 3: First-Step Analysis and Markov Chains

### Lesson 21 — [Independent Rounds and Paths](chapter-03/page-21-independent-rounds.pdf)
Outcome path, probability tree, multiplying along a path.
[Word problems](chapter-03/page-21-independent-rounds-problems.pdf) · [Answers](chapter-03/page-21-independent-rounds-answers.pdf)

### Lesson 22 — [Dependent Rounds](chapter-03/page-22-dependent-rounds.pdf)
Branch probabilities, total probability over paths, flipping a conditional.
[Word problems](chapter-03/page-22-dependent-rounds-problems.pdf) · [Answers](chapter-03/page-22-dependent-rounds-answers.pdf)

### Lesson 23 — [Three-Round Paths](chapter-03/page-23-three-round-paths.pdf)
The Markov assumption, three-step path probability, splitting on the middle step.
[Word problems](chapter-03/page-23-three-round-paths-problems.pdf) · [Answers](chapter-03/page-23-three-round-paths-answers.pdf)

### Lesson 24 — [Expected Payoff Given the State](chapter-03/page-24-expected-payoff-state.pdf)
Conditional expectation, state-dependent reward, expected payoff.
[Word problems](chapter-03/page-24-expected-payoff-state-problems.pdf) · [Answers](chapter-03/page-24-expected-payoff-state-answers.pdf)

### Lesson 25 — [First-Step Analysis](chapter-03/page-25-first-step-analysis.pdf)
Waiting time, first-step analysis, the first-step equation.
[Word problems](chapter-03/page-25-first-step-analysis-problems.pdf) · [Answers](chapter-03/page-25-first-step-analysis-answers.pdf)

### Lesson 26 — [Waiting for Two Heads](chapter-03/page-26-waiting-two-heads.pdf)
Pattern state, expected remaining time, a system of first-step equations.
[Word problems](chapter-03/page-26-waiting-two-heads-problems.pdf) · [Answers](chapter-03/page-26-waiting-two-heads-answers.pdf)

### Lesson 27 — [Waiting for HT](chapter-03/page-27-waiting-ht.pdf)
Useful suffix, progress and fallback, comparing pattern waits.
[Word problems](chapter-03/page-27-waiting-ht-problems.pdf) · [Answers](chapter-03/page-27-waiting-ht-answers.pdf)

### Lesson 28 — [Waiting for HTH](chapter-03/page-28-waiting-hth.pdf)
Suffix states, absorbing state, a three-equation system.
[Word problems](chapter-03/page-28-waiting-hth-problems.pdf) · [Answers](chapter-03/page-28-waiting-hth-answers.pdf)

### Lesson 29 — [States and Transition Matrices](chapter-03/page-29-states-transitions.pdf)
Stochastic process, state space, transition probability, transition matrix.
[Word problems](chapter-03/page-29-states-transitions-problems.pdf) · [Answers](chapter-03/page-29-states-transitions-answers.pdf)

### Lesson 30 — [The Weather Chain](chapter-03/page-30-weather-chain.pdf)
Transition diagram, self-loop, path probability from the matrix.
[Word problems](chapter-03/page-30-weather-chain-problems.pdf) · [Answers](chapter-03/page-30-weather-chain-answers.pdf)

### Lesson 31 — [What Belongs in a State](chapter-03/page-31-state-information.pdf)
Markov property, enlarged state.
[Word problems](chapter-03/page-31-state-information-problems.pdf) · [Answers](chapter-03/page-31-state-information-answers.pdf)

### Lesson 32 — [Testing the Markov Assumption](chapter-03/page-32-markov-test.pdf)
History dependence, the required equality, enlarging the state.
[Word problems](chapter-03/page-32-markov-test-problems.pdf) · [Answers](chapter-03/page-32-markov-test-answers.pdf)

### Lesson 33 — [Two-Step Transitions](chapter-03/page-33-two-step-transitions.pdf)
Two-step transition probability, summing over the intermediate state, the matrix square.
[Word problems](chapter-03/page-33-two-step-transitions-problems.pdf) · [Answers](chapter-03/page-33-two-step-transitions-answers.pdf)

### Lesson 34 — [Propagating a Distribution](chapter-03/page-34-propagating-distribution.pdf)
Distribution vector, one-step propagation, the two-step distribution.
[Word problems](chapter-03/page-34-propagating-distribution-problems.pdf) · [Answers](chapter-03/page-34-propagating-distribution-answers.pdf)

### Lesson 35 — [Three-Step Transitions](chapter-03/page-35-three-step-transitions.pdf)
Matrix multiplication as path sums, time-homogeneous, three-step probabilities.
[Word problems](chapter-03/page-35-three-step-transitions-problems.pdf) · [Answers](chapter-03/page-35-three-step-transitions-answers.pdf)

### Lesson 36 — [Chapman–Kolmogorov](chapter-03/page-36-chapman-kolmogorov.pdf)
Chapman–Kolmogorov equation, valid transition matrix, three-state chains.
[Word problems](chapter-03/page-36-chapman-kolmogorov-problems.pdf) · [Answers](chapter-03/page-36-chapman-kolmogorov-answers.pdf)

### Lesson 37 — [Expected Payoffs from a State](chapter-03/page-37-expected-payoffs.pdf)
Expected reward, expected total over two days, linearity without independence.
[Word problems](chapter-03/page-37-expected-payoffs-problems.pdf) · [Answers](chapter-03/page-37-expected-payoffs-answers.pdf)

### Lesson 38 — [Revenue and Variance](chapter-03/page-38-revenue-variance.pdf)
Conditional variance, second moment, expected total revenue.
[Word problems](chapter-03/page-38-revenue-variance-problems.pdf) · [Answers](chapter-03/page-38-revenue-variance-answers.pdf)

### Lesson 39 — [Target Before Bankruptcy](chapter-03/page-39-target-bankruptcy.pdf)
Hitting probability, boundary conditions, expected time to absorption.
[Word problems](chapter-03/page-39-target-bankruptcy-problems.pdf) · [Answers](chapter-03/page-39-target-bankruptcy-answers.pdf)

### Lesson 40 — [Two-Day Forecast](chapter-03/page-40-two-day-forecast.pdf)
Total probability, conditioning on day 1, expected total payoff.
[Word problems](chapter-03/page-40-two-day-forecast-problems.pdf) · [Answers](chapter-03/page-40-two-day-forecast-answers.pdf)

### [Chapter 3 Dictionary](chapter-03/dictionary-03.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 3 Quiz](chapter-03/quiz-03.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 4: Stationary Distributions and Long-Run Behavior

### Lesson 41 — [Many Steps Later](chapter-04/page-41-many-steps.pdf)
Distribution after many steps, long-run distribution.
[Word problems](chapter-04/page-41-many-steps-problems.pdf) · [Answers](chapter-04/page-41-many-steps-answers.pdf)

### Lesson 42 — [Forgetting the Start](chapter-04/page-42-forgetting-start.pdf)
Row difference, initial-state dependence.
[Word problems](chapter-04/page-42-forgetting-start-problems.pdf) · [Answers](chapter-04/page-42-forgetting-start-answers.pdf)

### Lesson 43 — [When the Start Never Fades](chapter-04/page-43-start-never-fades.pdf)
Closed set, absorption split.
[Word problems](chapter-04/page-43-start-never-fades-problems.pdf) · [Answers](chapter-04/page-43-start-never-fades-answers.pdf)

### Lesson 44 — [Oscillation](chapter-04/page-44-oscillation.pdf)
Oscillation, time average.
[Word problems](chapter-04/page-44-oscillation-problems.pdf) · [Answers](chapter-04/page-44-oscillation-answers.pdf)

### Lesson 45 — [Reaching and Communicating](chapter-04/page-45-communicating.pdf)
Accessible, communicate, communicating class.
[Word problems](chapter-04/page-45-communicating-problems.pdf) · [Answers](chapter-04/page-45-communicating-answers.pdf)

### Lesson 46 — [Irreducible Chains](chapter-04/page-46-irreducible.pdf)
Irreducible, reducible.
[Word problems](chapter-04/page-46-irreducible-problems.pdf) · [Answers](chapter-04/page-46-irreducible-answers.pdf)

### Lesson 47 — [Recurrent and Transient](chapter-04/page-47-recurrent-transient.pdf)
Return probability, recurrent state, transient state.
[Word problems](chapter-04/page-47-recurrent-transient-problems.pdf) · [Answers](chapter-04/page-47-recurrent-transient-answers.pdf)

### Lesson 48 — [Period and Aperiodicity](chapter-04/page-48-period.pdf)
Period, aperiodic, periodic.
[Word problems](chapter-04/page-48-period-problems.pdf) · [Answers](chapter-04/page-48-period-answers.pdf)

### Lesson 49 — [The Balance Equations](chapter-04/page-49-balance-equations.pdf)
Stationary distribution, balance equations.
[Word problems](chapter-04/page-49-balance-equations-problems.pdf) · [Answers](chapter-04/page-49-balance-equations-answers.pdf)

### Lesson 50 — [Solving for the Stationary Distribution](chapter-04/page-50-solving-stationary.pdf)
Redundant equation, normalization closes the system.
[Word problems](chapter-04/page-50-solving-stationary-problems.pdf) · [Answers](chapter-04/page-50-solving-stationary-answers.pdf)

### Lesson 51 — [Existence and Uniqueness](chapter-04/page-51-existence-uniqueness.pdf)
Positive recurrent, null recurrent, several closed classes.
[Word problems](chapter-04/page-51-existence-uniqueness-problems.pdf) · [Answers](chapter-04/page-51-existence-uniqueness-answers.pdf)

### Lesson 52 — [Doubly Stochastic Chains](chapter-04/page-52-doubly-stochastic.pdf)
Doubly stochastic, uniform stationary distribution.
[Word problems](chapter-04/page-52-doubly-stochastic-problems.pdf) · [Answers](chapter-04/page-52-doubly-stochastic-answers.pdf)

### Lesson 53 — [The Long-Run Fraction of Time](chapter-04/page-53-long-run-fraction.pdf)
Long-run fraction of time, ergodic theorem, expected count in N steps.
[Word problems](chapter-04/page-53-long-run-fraction-problems.pdf) · [Answers](chapter-04/page-53-long-run-fraction-answers.pdf)

### Lesson 54 — [Mean Recurrence Time](chapter-04/page-54-mean-recurrence.pdf)
Mean recurrence time, the reciprocal rule, first-step check.
[Word problems](chapter-04/page-54-mean-recurrence-problems.pdf) · [Answers](chapter-04/page-54-mean-recurrence-answers.pdf)

### Lesson 55 — [Convergence to Stationarity](chapter-04/page-55-convergence.pdf)
Limiting distribution, convergence conditions, geometric error decay.
[Word problems](chapter-04/page-55-convergence-problems.pdf) · [Answers](chapter-04/page-55-convergence-answers.pdf)

### Lesson 56 — [When Stationary Is Not Limiting](chapter-04/page-56-periodic-counterexample.pdf)
Stationary without convergence, time averages, aperiodicity as the missing ingredient.
[Word problems](chapter-04/page-56-periodic-counterexample-problems.pdf) · [Answers](chapter-04/page-56-periodic-counterexample-answers.pdf)

### Lesson 57 — [Long-Run Average Reward](chapter-04/page-57-average-reward.pdf)
Reward per visit, long-run average reward, total reward over a horizon.
[Word problems](chapter-04/page-57-average-reward-problems.pdf) · [Answers](chapter-04/page-57-average-reward-answers.pdf)

### Lesson 58 — [Regime Fractions](chapter-04/page-58-regime-fractions.pdf)
Regime fractions, expected return in stationarity, sensitivity to stickiness.
[Word problems](chapter-04/page-58-regime-fractions-problems.pdf) · [Answers](chapter-04/page-58-regime-fractions-answers.pdf)

### Lesson 59 — [Long-Run Average Cost](chapter-04/page-59-long-run-costs.pdf)
Each policy as its own chain, stationary average cost, sticker price versus average cost.
[Word problems](chapter-04/page-59-long-run-costs-problems.pdf) · [Answers](chapter-04/page-59-long-run-costs-answers.pdf)

### Lesson 60 — [Synthesis: The Whole Long Run](chapter-04/page-60-synthesis-long-run.pdf)
Classification first, stationary distribution and recurrence, long-run payoff and convergence.
[Word problems](chapter-04/page-60-synthesis-long-run-problems.pdf) · [Answers](chapter-04/page-60-synthesis-long-run-answers.pdf)

### [Chapter 4 Dictionary](chapter-04/dictionary-04.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 4 Quiz](chapter-04/quiz-04.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 5: Random Walks and Absorption

### Lesson 61 — [The Simple Random Walk](chapter-05/page-61-random-walk.pdf)
Random walk, step, position as a sum of steps, mean and variance after n steps.
[Word problems](chapter-05/page-61-random-walk-problems.pdf) · [Answers](chapter-05/page-61-random-walk-answers.pdf)

### Lesson 62 — [Where the Walk Can Be](chapter-05/page-62-walk-distribution.pdf)
Parity, the distribution of position from the binomial, reachable positions.
[Word problems](chapter-05/page-62-walk-distribution-problems.pdf) · [Answers](chapter-05/page-62-walk-distribution-answers.pdf)

### Lesson 63 — [The Reflection Principle](chapter-05/page-63-reflection-principle.pdf)
Running maximum, reflection, the probability of ever reaching a level.
[Word problems](chapter-05/page-63-reflection-principle-problems.pdf) · [Answers](chapter-05/page-63-reflection-principle-answers.pdf)

### Lesson 64 — [How Far the Walk Wanders](chapter-05/page-64-walk-scaling.pdf)
Diffusive scaling, typical displacement, the central limit approximation.
[Word problems](chapter-05/page-64-walk-scaling-problems.pdf) · [Answers](chapter-05/page-64-walk-scaling-answers.pdf)

### Lesson 65 — [Gambler's Ruin: The Setup](chapter-05/page-65-ruin-setup.pdf)
Gambler's ruin, ruin probability, first-step equations with two barriers.
[Word problems](chapter-05/page-65-ruin-setup-problems.pdf) · [Answers](chapter-05/page-65-ruin-setup-answers.pdf)

### Lesson 66 — [The Fair Game](chapter-05/page-66-ruin-fair.pdf)
The fair ruin formula: success probability equals the fraction of the way to the target.
[Word problems](chapter-05/page-66-ruin-fair-problems.pdf) · [Answers](chapter-05/page-66-ruin-fair-answers.pdf)

### Lesson 67 — [The Biased Game](chapter-05/page-67-ruin-biased.pdf)
Step odds, the biased ruin formula, how an edge compounds.
[Word problems](chapter-05/page-67-ruin-biased-problems.pdf) · [Answers](chapter-05/page-67-ruin-biased-answers.pdf)

### Lesson 68 — [How Long the Game Lasts](chapter-05/page-68-ruin-duration.pdf)
Expected duration of the ruin game, fair and biased.
[Word problems](chapter-05/page-68-ruin-duration-problems.pdf) · [Answers](chapter-05/page-68-ruin-duration-answers.pdf)

### Lesson 69 — [Absorbing Chains in Canonical Form](chapter-05/page-69-canonical-form.pdf)
Canonical form, the transient block Q and the absorption block R.
[Word problems](chapter-05/page-69-canonical-form-problems.pdf) · [Answers](chapter-05/page-69-canonical-form-answers.pdf)

### Lesson 70 — [The Fundamental Matrix](chapter-05/page-70-fundamental-matrix.pdf)
Fundamental matrix, expected visits to transient states.
[Word problems](chapter-05/page-70-fundamental-matrix-problems.pdf) · [Answers](chapter-05/page-70-fundamental-matrix-answers.pdf)

### Lesson 71 — [Absorption Probabilities](chapter-05/page-71-absorption-probabilities.pdf)
Absorption probability, B = NR.
[Word problems](chapter-05/page-71-absorption-probabilities-problems.pdf) · [Answers](chapter-05/page-71-absorption-probabilities-answers.pdf)

### Lesson 72 — [Time to Absorption](chapter-05/page-72-time-to-absorption.pdf)
Time to absorption, expected steps before absorption.
[Word problems](chapter-05/page-72-time-to-absorption-problems.pdf) · [Answers](chapter-05/page-72-time-to-absorption-answers.pdf)

### Lesson 73 — [Birth--Death Chains](chapter-05/page-73-birth-death.pdf)
Birth--death chain, birth and death probabilities, product weights.
[Word problems](chapter-05/page-73-birth-death-problems.pdf) · [Answers](chapter-05/page-73-birth-death-answers.pdf)

### Lesson 74 — [Expected Hitting Times](chapter-05/page-74-hitting-times.pdf)
Hitting time, expected absorption times from first-step equations.
[Word problems](chapter-05/page-74-hitting-times-problems.pdf) · [Answers](chapter-05/page-74-hitting-times-answers.pdf)

### Lesson 75 — [Barriers and Overshoot](chapter-05/page-75-barriers-overshoot.pdf)
Barrier, overshoot, unequal step sizes.
[Word problems](chapter-05/page-75-barriers-overshoot-problems.pdf) · [Answers](chapter-05/page-75-barriers-overshoot-answers.pdf)

### Lesson 76 — [One Barrier, Infinite Bankroll](chapter-05/page-76-infinite-bankroll.pdf)
Ever-hit probability, ruin against an infinite bankroll.
[Word problems](chapter-05/page-76-infinite-bankroll-problems.pdf) · [Answers](chapter-05/page-76-infinite-bankroll-answers.pdf)

### Lesson 77 — [Bankroll and Risk of Ruin](chapter-05/page-77-bankroll-risk.pdf)
Bankroll, risk of ruin, stake size against survival.
[Word problems](chapter-05/page-77-bankroll-risk-problems.pdf) · [Answers](chapter-05/page-77-bankroll-risk-answers.pdf)

### Lesson 78 — [Target Before Stop](chapter-05/page-78-target-stop.pdf)
Price barrier, target before stop, expected time to either barrier.
[Word problems](chapter-05/page-78-target-stop-problems.pdf) · [Answers](chapter-05/page-78-target-stop-answers.pdf)

### Lesson 79 — [Time in Transient States](chapter-05/page-79-transient-time.pdf)
Expected total reward, rewards collected before absorption.
[Word problems](chapter-05/page-79-transient-time-problems.pdf) · [Answers](chapter-05/page-79-transient-time-answers.pdf)

### Lesson 80 — [Synthesis: Walks and Absorption](chapter-05/page-80-synthesis-absorption.pdf)
First-step equations, ruin formulas, and the fundamental matrix, chosen by structure.
[Word problems](chapter-05/page-80-synthesis-absorption-problems.pdf) · [Answers](chapter-05/page-80-synthesis-absorption-answers.pdf)

### [Chapter 5 Dictionary](chapter-05/dictionary-05.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 5 Quiz](chapter-05/quiz-05.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 6: Time Reversibility and Markov Chain Review

### Lesson 81 — [Running the Chain Backward](chapter-06/page-81-time-reversal.pdf)
Time reversal and the reversed chain.
[Word problems](chapter-06/page-81-time-reversal-problems.pdf) · [Answers](chapter-06/page-81-time-reversal-answers.pdf)

### Lesson 82 — [Reversed Transition Probabilities](chapter-06/page-82-reversed-transitions.pdf)
Reversed transition probabilities from the stationary distribution.
[Word problems](chapter-06/page-82-reversed-transitions-problems.pdf) · [Answers](chapter-06/page-82-reversed-transitions-answers.pdf)

### Lesson 83 — [The Same Stationary Distribution Backward](chapter-06/page-83-reversal-stationary.pdf)
Pair distribution; the reversed chain keeps $\pi$.
[Word problems](chapter-06/page-83-reversal-stationary-problems.pdf) · [Answers](chapter-06/page-83-reversal-stationary-answers.pdf)

### Lesson 84 — [When Backward Equals Forward](chapter-06/page-84-reversible-chain.pdf)
Reversible chains; every two-state chain is reversible.
[Word problems](chapter-06/page-84-reversible-chain-problems.pdf) · [Answers](chapter-06/page-84-reversible-chain-answers.pdf)

### Lesson 85 — [Detailed Balance](chapter-06/page-85-detailed-balance.pdf)
Detailed balance and probability flow.
[Word problems](chapter-06/page-85-detailed-balance-problems.pdf) · [Answers](chapter-06/page-85-detailed-balance-answers.pdf)

### Lesson 86 — [Checking Reversibility](chapter-06/page-86-checking-reversibility.pdf)
Pairwise checks and the cycle criterion.
[Word problems](chapter-06/page-86-checking-reversibility-problems.pdf) · [Answers](chapter-06/page-86-checking-reversibility-answers.pdf)

### Lesson 87 — [Building a Chain with a Target Distribution](chapter-06/page-87-constructing-chains.pdf)
Constructing reversible chains with a chosen stationary distribution.
[Word problems](chapter-06/page-87-constructing-chains-problems.pdf) · [Answers](chapter-06/page-87-constructing-chains-answers.pdf)

### Lesson 88 — [Birth--Death Chains Are Reversible](chapter-06/page-88-birth-death-reversible.pdf)
Reflecting boundaries; the stationary recursion from detailed balance.
[Word problems](chapter-06/page-88-birth-death-reversible-problems.pdf) · [Answers](chapter-06/page-88-birth-death-reversible-answers.pdf)

### Lesson 89 — [Metropolis--Hastings](chapter-06/page-89-metropolis-hastings.pdf)
Proposal, acceptance, and detailed balance by construction.
[Word problems](chapter-06/page-89-metropolis-hastings-problems.pdf) · [Answers](chapter-06/page-89-metropolis-hastings-answers.pdf)

### Lesson 90 — [The Acceptance Rule](chapter-06/page-90-acceptance-rule.pdf)
Acceptance probabilities and the Hastings correction.
[Word problems](chapter-06/page-90-acceptance-rule-problems.pdf) · [Answers](chapter-06/page-90-acceptance-rule-answers.pdf)

### Lesson 91 — [Sampling from a Target](chapter-06/page-91-sampling-target.pdf)
Markov chain Monte Carlo and burn-in.
[Word problems](chapter-06/page-91-sampling-target-problems.pdf) · [Answers](chapter-06/page-91-sampling-target-answers.pdf)

### Lesson 92 — [Sampling What You Cannot Normalize](chapter-06/page-92-unnormalized-target.pdf)
Unnormalized targets; the constant cancels.
[Word problems](chapter-06/page-92-unnormalized-target-problems.pdf) · [Answers](chapter-06/page-92-unnormalized-target-answers.pdf)

### Lesson 93 — [Choosing the Right Tool](chapter-06/page-93-choosing-tool.pdf)
Classify first, then choose: stationary, absorption, or time averages.
[Word problems](chapter-06/page-93-choosing-tool-problems.pdf) · [Answers](chapter-06/page-93-choosing-tool-answers.pdf)

### Lesson 94 — [Classification First, Again](chapter-06/page-94-classification-synthesis.pdf)
Classes, periods, and long-run fractions in mixed chains.
[Word problems](chapter-06/page-94-classification-synthesis-problems.pdf) · [Answers](chapter-06/page-94-classification-synthesis-answers.pdf)

### Lesson 95 — [Stationary Synthesis](chapter-06/page-95-stationary-synthesis.pdf)
Stationary distribution, mean recurrence, long-run rewards.
[Word problems](chapter-06/page-95-stationary-synthesis-problems.pdf) · [Answers](chapter-06/page-95-stationary-synthesis-answers.pdf)

### Lesson 96 — [Absorption Synthesis](chapter-06/page-96-absorption-synthesis.pdf)
Fundamental matrix versus first-step equations.
[Word problems](chapter-06/page-96-absorption-synthesis-problems.pdf) · [Answers](chapter-06/page-96-absorption-synthesis-answers.pdf)

### Lesson 97 — [Long-Run Rewards and Reversibility](chapter-06/page-97-rewards-reversibility.pdf)
Certifying $\pi$ by detailed balance, then averaging rewards.
[Word problems](chapter-06/page-97-rewards-reversibility-problems.pdf) · [Answers](chapter-06/page-97-rewards-reversibility-answers.pdf)

### Lesson 98 — [Ruin Meets the Long Run](chapter-06/page-98-ruin-and-stationary.pdf)
Absorbing versus reflecting boundaries on the same steps.
[Word problems](chapter-06/page-98-ruin-and-stationary-problems.pdf) · [Answers](chapter-06/page-98-ruin-and-stationary-answers.pdf)

### Lesson 99 — [Capstone: A Market Regime Chain](chapter-06/page-99-capstone-regimes.pdf)
Full analysis: classification, stationary, rewards, reversibility, hitting.
[Word problems](chapter-06/page-99-capstone-regimes-problems.pdf) · [Answers](chapter-06/page-99-capstone-regimes-answers.pdf)

### Lesson 100 — [Synthesis: Reversibility and Review](chapter-06/page-100-synthesis-reversibility.pdf)
The Markov chain arc, closed; Poisson processes ahead.
[Word problems](chapter-06/page-100-synthesis-reversibility-problems.pdf) · [Answers](chapter-06/page-100-synthesis-reversibility-answers.pdf)

### [Chapter 6 Dictionary](chapter-06/dictionary-06.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 6 Quiz](chapter-06/quiz-06.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 7: Midterm I and Exponential Distributions

### Lesson 101 — [The Exponential Clock](chapter-07/page-101-exponential-clock.pdf)
Exponential clock, rate parameter, coefficient of variation.
[Word problems](chapter-07/page-101-exponential-clock-problems.pdf) · [Answers](chapter-07/page-101-exponential-clock-answers.pdf)

### Lesson 102 — [Scaling the Clock](chapter-07/page-102-scaling-clock.pdf)
Exponential scaling, change of units, reciprocal mean.
[Word problems](chapter-07/page-102-scaling-clock-problems.pdf) · [Answers](chapter-07/page-102-scaling-clock-answers.pdf)

### Lesson 103 — [Memoryless, Proved](chapter-07/page-103-memoryless-proved.pdf)
Memoryless property proved; the memoryless characterization.
[Word problems](chapter-07/page-103-memoryless-proved-problems.pdf) · [Answers](chapter-07/page-103-memoryless-proved-answers.pdf)

### Lesson 104 — [The Geometric Twin](chapter-07/page-104-geometric-twin.pdf)
Geometric distribution, discrete memoryless, exponential limit.
[Word problems](chapter-07/page-104-geometric-twin-problems.pdf) · [Answers](chapter-07/page-104-geometric-twin-answers.pdf)

### Lesson 105 — [The Hazard Rate](chapter-07/page-105-hazard-rate.pdf)
Hazard rate, constant hazard, aging.
[Word problems](chapter-07/page-105-hazard-rate-problems.pdf) · [Answers](chapter-07/page-105-hazard-rate-answers.pdf)

### Lesson 106 — [Residual Life](chapter-07/page-106-residual-life.pdf)
Residual life and the fresh-start mean.
[Word problems](chapter-07/page-106-residual-life-problems.pdf) · [Answers](chapter-07/page-106-residual-life-answers.pdf)

### Lesson 107 — [Conditioning on a Window](chapter-07/page-107-conditioning-window.pdf)
Truncated exponential and conditional density.
[Word problems](chapter-07/page-107-conditioning-window-problems.pdf) · [Answers](chapter-07/page-107-conditioning-window-answers.pdf)

### Lesson 108 — [Median and Quantiles](chapter-07/page-108-median-quantiles.pdf)
Quantiles, median waiting time, half-life.
[Word problems](chapter-07/page-108-median-quantiles-problems.pdf) · [Answers](chapter-07/page-108-median-quantiles-answers.pdf)

### Lesson 109 — [The Minimum of Clocks](chapter-07/page-109-minimum-clocks.pdf)
Competing exponentials; the minimum has the summed rate.
[Word problems](chapter-07/page-109-minimum-clocks-problems.pdf) · [Answers](chapter-07/page-109-minimum-clocks-answers.pdf)

### Lesson 110 — [Which Clock Rings First](chapter-07/page-110-which-clock-first.pdf)
Race probabilities and the odds form.
[Word problems](chapter-07/page-110-which-clock-first-problems.pdf) · [Answers](chapter-07/page-110-which-clock-first-answers.pdf)

### Lesson 111 — [The Losers Forget](chapter-07/page-111-losers-forget.pdf)
Restart property; independence of minimum and winner.
[Word problems](chapter-07/page-111-losers-forget-problems.pdf) · [Answers](chapter-07/page-111-losers-forget-answers.pdf)

### Lesson 112 — [Races with Many Clocks](chapter-07/page-112-many-clocks.pdf)
Total rate, sequential races, finishing order.
[Word problems](chapter-07/page-112-many-clocks-problems.pdf) · [Answers](chapter-07/page-112-many-clocks-answers.pdf)

### Lesson 113 — [Two Stages in Series](chapter-07/page-113-two-stages.pdf)
Convolution; the two-stage Erlang distribution.
[Word problems](chapter-07/page-113-two-stages-problems.pdf) · [Answers](chapter-07/page-113-two-stages-answers.pdf)

### Lesson 114 — [The Erlang Distribution](chapter-07/page-114-erlang.pdf)
Shape parameter, stages, coefficient of variation $1/\sqrt{k}$.
[Word problems](chapter-07/page-114-erlang-problems.pdf) · [Answers](chapter-07/page-114-erlang-answers.pdf)

### Lesson 115 — [Different Rates in Series](chapter-07/page-115-different-rates.pdf)
Hypoexponential and phase-type distributions.
[Word problems](chapter-07/page-115-different-rates-problems.pdf) · [Answers](chapter-07/page-115-different-rates-answers.pdf)

### Lesson 116 — [Counts and Clocks](chapter-07/page-116-counts-and-clocks.pdf)
Arrival times and the count–waiting duality.
[Word problems](chapter-07/page-116-counts-and-clocks-problems.pdf) · [Answers](chapter-07/page-116-counts-and-clocks-answers.pdf)

### Lesson 117 — [Midterm: Conditioning Under Pressure](chapter-07/page-117-midterm-conditioning.pdf)
Mixture of clocks, posterior updating, decreasing hazard.
[Word problems](chapter-07/page-117-midterm-conditioning-problems.pdf) · [Answers](chapter-07/page-117-midterm-conditioning-answers.pdf)

### Lesson 118 — [Midterm: Chains Meet Clocks](chapter-07/page-118-midterm-chains-clocks.pdf)
Holding times; visit fraction vs time fraction.
[Word problems](chapter-07/page-118-midterm-chains-clocks-problems.pdf) · [Answers](chapter-07/page-118-midterm-chains-clocks-answers.pdf)

### Lesson 119 — [Midterm: Choosing the Tool](chapter-07/page-119-midterm-choosing-tool.pdf)
Tool selection, condition checking, exam traps.
[Word problems](chapter-07/page-119-midterm-choosing-tool-problems.pdf) · [Answers](chapter-07/page-119-midterm-choosing-tool-answers.pdf)

### Lesson 120 — [Synthesis: The Exponential Clock](chapter-07/page-120-synthesis-exponential.pdf)
Competing events, restart, and the long-run reading.
[Word problems](chapter-07/page-120-synthesis-exponential-problems.pdf) · [Answers](chapter-07/page-120-synthesis-exponential-answers.pdf)

### [Chapter 7 Dictionary](chapter-07/dictionary-07.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 7 Quiz](chapter-07/quiz-07.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 8: Poisson Process Fundamentals

### Lesson 121 — [Counting Events in Time](chapter-08/page-121-counting-events.pdf)
Counting process, increment, interval count.
[Word problems](chapter-08/page-121-counting-events-problems.pdf) · [Answers](chapter-08/page-121-counting-events-answers.pdf)

### Lesson 122 — [The Poisson Process Axioms](chapter-08/page-122-poisson-axioms.pdf)
Independent increments, stationary increments, orderliness.
[Word problems](chapter-08/page-122-poisson-axioms-problems.pdf) · [Answers](chapter-08/page-122-poisson-axioms-answers.pdf)

### Lesson 123 — [Counts in an Interval](chapter-08/page-123-counts-in-interval.pdf)
Poisson count, small-interval approximation, binomial limit.
[Word problems](chapter-08/page-123-counts-in-interval-problems.pdf) · [Answers](chapter-08/page-123-counts-in-interval-answers.pdf)

### Lesson 124 — [How Counts Vary](chapter-08/page-124-count-variation.pdf)
Mean of a count, variance of a count, covariance of counts.
[Word problems](chapter-08/page-124-count-variation-problems.pdf) · [Answers](chapter-08/page-124-count-variation-answers.pdf)

### Lesson 125 — [Interarrival Times](chapter-08/page-125-interarrival-times.pdf)
Interarrival time, exponential gap, mean gap.
[Word problems](chapter-08/page-125-interarrival-times-problems.pdf) · [Answers](chapter-08/page-125-interarrival-times-answers.pdf)

### Lesson 126 — [Arrival Times](chapter-08/page-126-arrival-times.pdf)
Arrival time, Erlang arrival, mean arrival time.
[Word problems](chapter-08/page-126-arrival-times-problems.pdf) · [Answers](chapter-08/page-126-arrival-times-answers.pdf)

### Lesson 127 — [Counts and Waits](chapter-08/page-127-count-waiting-duality.pdf)
Count--waiting duality, survival reading, CDF reading.
[Word problems](chapter-08/page-127-count-waiting-duality-problems.pdf) · [Answers](chapter-08/page-127-count-waiting-duality-answers.pdf)

### Lesson 128 — [The Wait From Now](chapter-08/page-128-wait-from-now.pdf)
Wait from a fixed time, memoryless restart, residual wait.
[Word problems](chapter-08/page-128-wait-from-now-problems.pdf) · [Answers](chapter-08/page-128-wait-from-now-answers.pdf)

### Lesson 129 — [One Arrival, Uniformly Placed](chapter-08/page-129-one-arrival.pdf)
Single arrival, uniform position, conditional density.
[Word problems](chapter-08/page-129-one-arrival-problems.pdf) · [Answers](chapter-08/page-129-one-arrival-answers.pdf)

### Lesson 130 — [Arrivals as Order Statistics](chapter-08/page-130-order-statistics.pdf)
Order statistics, joint density of arrivals, spacings.
[Word problems](chapter-08/page-130-order-statistics-problems.pdf) · [Answers](chapter-08/page-130-order-statistics-answers.pdf)

### Lesson 131 — [Expected Arrival Positions](chapter-08/page-131-expected-positions.pdf)
Expected arrival position, expected spacing, spread of positions.
[Word problems](chapter-08/page-131-expected-positions-problems.pdf) · [Answers](chapter-08/page-131-expected-positions-answers.pdf)

### Lesson 132 — [The Inspection Paradox](chapter-08/page-132-inspection-paradox.pdf)
Backward recurrence time, forward recurrence time, inspection paradox.
[Word problems](chapter-08/page-132-inspection-paradox-problems.pdf) · [Answers](chapter-08/page-132-inspection-paradox-answers.pdf)

### Lesson 133 — [Splitting a Poisson Process](chapter-08/page-133-splitting-process.pdf)
Splitting, kept process, discarded process.
[Word problems](chapter-08/page-133-splitting-process-problems.pdf) · [Answers](chapter-08/page-133-splitting-process-answers.pdf)

### Lesson 134 — [Merging Poisson Processes](chapter-08/page-134-merging-processes.pdf)
Superposition, merged rate, first event source.
[Word problems](chapter-08/page-134-merging-processes-problems.pdf) · [Answers](chapter-08/page-134-merging-processes-answers.pdf)

### Lesson 135 — [Marking Events by Type](chapter-08/page-135-marking-events.pdf)
Marking, typed processes, independence of types.
[Word problems](chapter-08/page-135-marking-events-problems.pdf) · [Answers](chapter-08/page-135-marking-events-answers.pdf)

### Lesson 136 — [Racing Processes](chapter-08/page-136-racing-processes.pdf)
Process race, next-event type, events given the total.
[Word problems](chapter-08/page-136-racing-processes-problems.pdf) · [Answers](chapter-08/page-136-racing-processes-answers.pdf)

### Lesson 137 — [Event Risk Over a Horizon](chapter-08/page-137-horizon-risk.pdf)
No-event survival, horizon risk, median wait.
[Word problems](chapter-08/page-137-horizon-risk-problems.pdf) · [Answers](chapter-08/page-137-horizon-risk-answers.pdf)

### Lesson 138 — [Counts Given Counts](chapter-08/page-138-conditional-counts.pdf)
Conditional count, binomial splitting, conditional expectation.
[Word problems](chapter-08/page-138-conditional-counts-problems.pdf) · [Answers](chapter-08/page-138-conditional-counts-answers.pdf)

### Lesson 139 — [Random Sums and Wald's Equation](chapter-08/page-139-random-sums.pdf)
Random sum, Wald's equation, compound total.
[Word problems](chapter-08/page-139-random-sums-problems.pdf) · [Answers](chapter-08/page-139-random-sums-answers.pdf)

### Lesson 140 — [Synthesis: The Poisson Process](chapter-08/page-140-synthesis-poisson-process.pdf)
Counts, conditioning, splitting.
[Word problems](chapter-08/page-140-synthesis-poisson-process-problems.pdf) · [Answers](chapter-08/page-140-synthesis-poisson-process-answers.pdf)

### [Chapter 8 Dictionary](chapter-08/dictionary-08.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 8 Quiz](chapter-08/quiz-08.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 9: Advanced Poisson Processes

### Lesson 141 — [A Rate That Changes With Time](chapter-09/page-141-nonhomogeneous-rate.pdf)
Nonhomogeneous Poisson process, rate function, intensity.
[Word problems](chapter-09/page-141-nonhomogeneous-rate-problems.pdf) · [Answers](chapter-09/page-141-nonhomogeneous-rate-answers.pdf)

### Lesson 142 — [The Mean Function](chapter-09/page-142-mean-function.pdf)
Mean function, cumulative intensity, expected count.
[Word problems](chapter-09/page-142-mean-function-problems.pdf) · [Answers](chapter-09/page-142-mean-function-answers.pdf)

### Lesson 143 — [Where Arrivals Land](chapter-09/page-143-conditional-arrival-density.pdf)
Conditional arrival density, normalized rate, arrival-time density.
[Word problems](chapter-09/page-143-conditional-arrival-density-problems.pdf) · [Answers](chapter-09/page-143-conditional-arrival-density-answers.pdf)

### Lesson 144 — [Stretching the Clock](chapter-09/page-144-time-change.pdf)
Time change, operational time, stretched clock.
[Word problems](chapter-09/page-144-time-change-problems.pdf) · [Answers](chapter-09/page-144-time-change-answers.pdf)

### Lesson 145 — [Thinning With a Changing Keep Chance](chapter-09/page-145-thinning-varying.pdf)
Time-dependent thinning, keep probability, thinned rate.
[Word problems](chapter-09/page-145-thinning-varying-problems.pdf) · [Answers](chapter-09/page-145-thinning-varying-answers.pdf)

### Lesson 146 — [Marks on Events](chapter-09/page-146-marked-process.pdf)
Marked Poisson process, typed marks, independent marked processes.
[Word problems](chapter-09/page-146-marked-process-problems.pdf) · [Answers](chapter-09/page-146-marked-process-answers.pdf)

### Lesson 147 — [Random Sizes on Arrivals](chapter-09/page-147-random-marks.pdf)
Mark distribution, independent marks, marked total.
[Word problems](chapter-09/page-147-random-marks-problems.pdf) · [Answers](chapter-09/page-147-random-marks-answers.pdf)

### Lesson 148 — [Events That Move](chapter-09/page-148-displacement.pdf)
Displacement theorem, random shift, displaced process.
[Word problems](chapter-09/page-148-displacement-problems.pdf) · [Answers](chapter-09/page-148-displacement-answers.pdf)

### Lesson 149 — [Counts in Pieces Given the Total](chapter-09/page-149-counts-subintervals.pdf)
Multinomial splitting, subinterval counts, conditional joint distribution.
[Word problems](chapter-09/page-149-counts-subintervals-problems.pdf) · [Answers](chapter-09/page-149-counts-subintervals-answers.pdf)

### Lesson 150 — [Overlapping Windows](chapter-09/page-150-overlapping-counts.pdf)
Overlapping intervals, shared count, covariance from overlap.
[Word problems](chapter-09/page-150-overlapping-counts-problems.pdf) · [Answers](chapter-09/page-150-overlapping-counts-answers.pdf)

### Lesson 151 — [Expected Count Given a Later Count](chapter-09/page-151-conditional-expectation-counts.pdf)
Conditional expectation of a count, proportional expectation, conditional variance.
[Word problems](chapter-09/page-151-conditional-expectation-counts-problems.pdf) · [Answers](chapter-09/page-151-conditional-expectation-counts-answers.pdf)

### Lesson 152 — [Joint Counts](chapter-09/page-152-joint-counts.pdf)
Joint distribution of counts, independent pieces, joint probability.
[Word problems](chapter-09/page-152-joint-counts-problems.pdf) · [Answers](chapter-09/page-152-joint-counts-answers.pdf)

### Lesson 153 — [Spacings Between Arrivals](chapter-09/page-153-spacings.pdf)
Spacing, spacing distribution, spacing survival.
[Word problems](chapter-09/page-153-spacings-problems.pdf) · [Answers](chapter-09/page-153-spacings-answers.pdf)

### Lesson 154 — [The Largest Gap](chapter-09/page-154-largest-gap.pdf)
Largest gap, maximum spacing, expected largest gap.
[Word problems](chapter-09/page-154-largest-gap-problems.pdf) · [Answers](chapter-09/page-154-largest-gap-answers.pdf)

### Lesson 155 — [Covering the Line](chapter-09/page-155-covering.pdf)
Covering problem, coverage probability, uncovered fraction.
[Word problems](chapter-09/page-155-covering-problems.pdf) · [Answers](chapter-09/page-155-covering-answers.pdf)

### Lesson 156 — [Records and Patterns in a Stream](chapter-09/page-156-records-patterns.pdf)
Record, record probability, pattern wait.
[Word problems](chapter-09/page-156-records-patterns-problems.pdf) · [Answers](chapter-09/page-156-records-patterns-answers.pdf)

### Lesson 157 — [Seasonal Rates](chapter-09/page-157-seasonal-rates.pdf)
Seasonal rate, periodic intensity, annual mean count.
[Word problems](chapter-09/page-157-seasonal-rates-problems.pdf) · [Answers](chapter-09/page-157-seasonal-rates-answers.pdf)

### Lesson 158 — [Intraday Intensity](chapter-09/page-158-intraday-intensity.pdf)
Intraday intensity, U-shaped rate, volume share.
[Word problems](chapter-09/page-158-intraday-intensity-problems.pdf) · [Answers](chapter-09/page-158-intraday-intensity-answers.pdf)

### Lesson 159 — [Estimating the Rate From Data](chapter-09/page-159-estimating-rate.pdf)
Maximum likelihood estimate, likelihood, standard error.
[Word problems](chapter-09/page-159-estimating-rate-problems.pdf) · [Answers](chapter-09/page-159-estimating-rate-answers.pdf)

### Lesson 160 — [Synthesis: Advanced Poisson Processes](chapter-09/page-160-synthesis-advanced-poisson.pdf)
Nonhomogeneous counts, thinning, conditioning.
[Word problems](chapter-09/page-160-synthesis-advanced-poisson-problems.pdf) · [Answers](chapter-09/page-160-synthesis-advanced-poisson-answers.pdf)

### [Chapter 9 Dictionary](chapter-09/dictionary-09.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 9 Quiz](chapter-09/quiz-09.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 10: Compound Poisson Processes and Continuous-Time Markov Chains

### Lesson 161 — [Jumps at Poisson Times](chapter-10/page-161-compound-process.pdf)
Compound Poisson process, jump size, jump rate.
[Word problems](chapter-10/page-161-compound-process-problems.pdf) · [Answers](chapter-10/page-161-compound-process-answers.pdf)

### Lesson 162 — [The Mean Aggregate](chapter-10/page-162-mean-aggregate.pdf)
Aggregate loss, conditioning on the count, Wald mean.
[Word problems](chapter-10/page-162-mean-aggregate-problems.pdf) · [Answers](chapter-10/page-162-mean-aggregate-answers.pdf)

### Lesson 163 — [Variance of a Compound Sum](chapter-10/page-163-variance-aggregate.pdf)
Variance decomposition, mean square jump, independent increments.
[Word problems](chapter-10/page-163-variance-aggregate-problems.pdf) · [Answers](chapter-10/page-163-variance-aggregate-answers.pdf)

### Lesson 164 — [What the Jump Sizes Look Like](chapter-10/page-164-jump-distributions.pdf)
Jump-size distribution, discrete jumps, distribution by conditioning.
[Word problems](chapter-10/page-164-jump-distributions-problems.pdf) · [Answers](chapter-10/page-164-jump-distributions-answers.pdf)

### Lesson 165 — [Aggregate Claims and Premiums](chapter-10/page-165-aggregate-claims.pdf)
Expected value principle, safety loading, premium rate.
[Word problems](chapter-10/page-165-aggregate-claims-problems.pdf) · [Answers](chapter-10/page-165-aggregate-claims-answers.pdf)

### Lesson 166 — [Surplus, Premium Income, and Ruin](chapter-10/page-166-ruin-preview.pdf)
Surplus process, net profit condition, drift of surplus.
[Word problems](chapter-10/page-166-ruin-preview-problems.pdf) · [Answers](chapter-10/page-166-ruin-preview-answers.pdf)

### Lesson 167 — [Jumps in a Log Price](chapter-10/page-167-jump-price-model.pdf)
Log-price process, jump component, multiplicative jump.
[Word problems](chapter-10/page-167-jump-price-model-problems.pdf) · [Answers](chapter-10/page-167-jump-price-model-answers.pdf)

### Lesson 168 — [The Moment Generating Function](chapter-10/page-168-moment-generating.pdf)
Moment generating function, exponential moment, compound mgf.
[Word problems](chapter-10/page-168-moment-generating-problems.pdf) · [Answers](chapter-10/page-168-moment-generating-answers.pdf)

### Lesson 169 — [A Chain That Moves in Continuous Time](chapter-10/page-169-continuous-time-chain.pdf)
Continuous-time Markov chain, holding time, exponential clock in a state.
[Word problems](chapter-10/page-169-continuous-time-chain-problems.pdf) · [Answers](chapter-10/page-169-continuous-time-chain-answers.pdf)

### Lesson 170 — [Rates, Not Probabilities](chapter-10/page-170-transition-rates.pdf)
Transition rate, total exit rate, small-interval probabilities.
[Word problems](chapter-10/page-170-transition-rates-problems.pdf) · [Answers](chapter-10/page-170-transition-rates-answers.pdf)

### Lesson 171 — [The Embedded Chain](chapter-10/page-171-embedded-chain.pdf)
Embedded chain, embedded transition probability, mean holding time.
[Word problems](chapter-10/page-171-embedded-chain-problems.pdf) · [Answers](chapter-10/page-171-embedded-chain-answers.pdf)

### Lesson 172 — [The Two-State Chain, Solved](chapter-10/page-172-two-state-chain.pdf)
Two-state chain, relaxation rate, long-run fraction.
[Word problems](chapter-10/page-172-two-state-chain-problems.pdf) · [Answers](chapter-10/page-172-two-state-chain-answers.pdf)

### Lesson 173 — [The Generator Matrix](chapter-10/page-173-generator-matrix.pdf)
Generator matrix, diagonal entries, row sums.
[Word problems](chapter-10/page-173-generator-matrix-problems.pdf) · [Answers](chapter-10/page-173-generator-matrix-answers.pdf)

### Lesson 174 — [Transition Probabilities Over Time](chapter-10/page-174-transition-functions.pdf)
Transition probability function, semigroup property, Chapman--Kolmogorov in continuous time.
[Word problems](chapter-10/page-174-transition-functions-problems.pdf) · [Answers](chapter-10/page-174-transition-functions-answers.pdf)

### Lesson 175 — [The Matrix Exponential](chapter-10/page-175-matrix-exponential.pdf)
Matrix exponential, series definition, derivative of P(t).
[Word problems](chapter-10/page-175-matrix-exponential-problems.pdf) · [Answers](chapter-10/page-175-matrix-exponential-answers.pdf)

### Lesson 176 — [Computing P(t) for Two States](chapter-10/page-176-computing-transition.pdf)
Explicit transition matrix, checking the limits, row sums over time.
[Word problems](chapter-10/page-176-computing-transition-problems.pdf) · [Answers](chapter-10/page-176-computing-transition-answers.pdf)

### Lesson 177 — [Which State First?](chapter-10/page-177-hitting-probabilities-ct.pdf)
Hitting probability, rate ratios, first-step equations in rates.
[Word problems](chapter-10/page-177-hitting-probabilities-ct-problems.pdf) · [Answers](chapter-10/page-177-hitting-probabilities-ct-answers.pdf)

### Lesson 178 — [How Long to Get There](chapter-10/page-178-expected-hitting-times.pdf)
Mean hitting time, holding-time cost, first-step time equations.
[Word problems](chapter-10/page-178-expected-hitting-times-problems.pdf) · [Answers](chapter-10/page-178-expected-hitting-times-answers.pdf)

### Lesson 179 — [Absorption in Continuous Time](chapter-10/page-179-absorbing-ctmc.pdf)
Absorbing states in continuous time, absorption probability, expected absorption time.
[Word problems](chapter-10/page-179-absorbing-ctmc-problems.pdf) · [Answers](chapter-10/page-179-absorbing-ctmc-answers.pdf)

### Lesson 180 — [Synthesis: Jumps and Chains in Continuous Time](chapter-10/page-180-synthesis-compound-ctmc.pdf)
Compound totals, rates and holding times, first steps.
[Word problems](chapter-10/page-180-synthesis-compound-ctmc-problems.pdf) · [Answers](chapter-10/page-180-synthesis-compound-ctmc-answers.pdf)

### [Chapter 10 Dictionary](chapter-10/dictionary-10.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 10 Quiz](chapter-10/quiz-10.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 11: Birth–Death Processes and Kolmogorov Equations

### Lesson 181 — [Births, Deaths, and One Step at a Time](chapter-11/page-181-birth-death-process.pdf)
Birth--death process, birth rate, death rate.
[Word problems](chapter-11/page-181-birth-death-process-problems.pdf) · [Answers](chapter-11/page-181-birth-death-process-answers.pdf)

### Lesson 182 — [The Birth--Death Generator](chapter-11/page-182-birth-death-generator.pdf)
Birth--death generator, neighboring jumps, embedded step probabilities.
[Word problems](chapter-11/page-182-birth-death-generator-problems.pdf) · [Answers](chapter-11/page-182-birth-death-generator-answers.pdf)

### Lesson 183 — [The Pure Birth Process](chapter-11/page-183-pure-birth.pdf)
Pure birth process, Yule process, explosion.
[Word problems](chapter-11/page-183-pure-birth-problems.pdf) · [Answers](chapter-11/page-183-pure-birth-answers.pdf)

### Lesson 184 — [Linear Birth and Death](chapter-11/page-184-linear-birth-death.pdf)
Linear birth--death process, mean population, extinction probability.
[Word problems](chapter-11/page-184-linear-birth-death-problems.pdf) · [Answers](chapter-11/page-184-linear-birth-death-answers.pdf)

### Lesson 185 — [The Kolmogorov Forward Equations](chapter-11/page-185-forward-equations.pdf)
Kolmogorov forward equations, probability flow, rate of change.
[Word problems](chapter-11/page-185-forward-equations-problems.pdf) · [Answers](chapter-11/page-185-forward-equations-answers.pdf)

### Lesson 186 — [Solving the Forward Equations](chapter-11/page-186-solving-forward.pdf)
Integrating factor, relaxation to balance, initial condition.
[Word problems](chapter-11/page-186-solving-forward-problems.pdf) · [Answers](chapter-11/page-186-solving-forward-answers.pdf)

### Lesson 187 — [Probability Is Conserved](chapter-11/page-187-conservation-probability.pdf)
Conservation of probability, row sums at work, inflow and outflow.
[Word problems](chapter-11/page-187-conservation-probability-problems.pdf) · [Answers](chapter-11/page-187-conservation-probability-answers.pdf)

### Lesson 188 — [Forward Equations for Birth and Death](chapter-11/page-188-forward-birth-death.pdf)
Level probabilities, boundary at zero, small-time behavior.
[Word problems](chapter-11/page-188-forward-birth-death-problems.pdf) · [Answers](chapter-11/page-188-forward-birth-death-answers.pdf)

### Lesson 189 — [The Kolmogorov Backward Equations](chapter-11/page-189-backward-equations.pdf)
Kolmogorov backward equations, first jump, conditioning on the first interval.
[Word problems](chapter-11/page-189-backward-equations-problems.pdf) · [Answers](chapter-11/page-189-backward-equations-answers.pdf)

### Lesson 190 — [Hitting Probabilities from the Backward Equations](chapter-11/page-190-backward-hitting.pdf)
Hitting probability equations, boundary conditions, rate-weighted average.
[Word problems](chapter-11/page-190-backward-hitting-problems.pdf) · [Answers](chapter-11/page-190-backward-hitting-answers.pdf)

### Lesson 191 — [Expected Times from the Backward Equations](chapter-11/page-191-backward-times.pdf)
Mean hitting time equations, holding-time term, solving the system.
[Word problems](chapter-11/page-191-backward-times-problems.pdf) · [Answers](chapter-11/page-191-backward-times-answers.pdf)

### Lesson 192 — [Forward or Backward?](chapter-11/page-192-forward-or-backward.pdf)
Choosing the equation, initial versus final condition, many starts one target.
[Word problems](chapter-11/page-192-forward-or-backward-problems.pdf) · [Answers](chapter-11/page-192-forward-or-backward-answers.pdf)

### Lesson 193 — [Immigration and Death](chapter-11/page-193-immigration-death.pdf)
Immigration--death process, immigration rate, mean equation.
[Word problems](chapter-11/page-193-immigration-death-problems.pdf) · [Answers](chapter-11/page-193-immigration-death-answers.pdf)

### Lesson 194 — [The Ehrenfest Urn](chapter-11/page-194-ehrenfest-urn.pdf)
Ehrenfest urn, mean reversion, binomial balance.
[Word problems](chapter-11/page-194-ehrenfest-urn-problems.pdf) · [Answers](chapter-11/page-194-ehrenfest-urn-answers.pdf)

### Lesson 195 — [Logistic Population Growth](chapter-11/page-195-logistic-population.pdf)
Logistic model, carrying capacity, density dependence.
[Word problems](chapter-11/page-195-logistic-population-problems.pdf) · [Answers](chapter-11/page-195-logistic-population-answers.pdf)

### Lesson 196 — [Finite Capacity and Blocking](chapter-11/page-196-finite-capacity.pdf)
Finite capacity, blocking, loss probability.
[Word problems](chapter-11/page-196-finite-capacity-problems.pdf) · [Answers](chapter-11/page-196-finite-capacity-answers.pdf)

### Lesson 197 — [A Queue in Rates](chapter-11/page-197-queue-in-rates.pdf)
M/M/1 queue, traffic intensity, stability condition.
[Word problems](chapter-11/page-197-queue-in-rates-problems.pdf) · [Answers](chapter-11/page-197-queue-in-rates-answers.pdf)

### Lesson 198 — [Extinction](chapter-11/page-198-extinction.pdf)
Extinction time, subcritical, supercritical.
[Word problems](chapter-11/page-198-extinction-problems.pdf) · [Answers](chapter-11/page-198-extinction-answers.pdf)

### Lesson 199 — [Rating Migration](chapter-11/page-199-rating-migration.pdf)
Credit-rating migration, neighboring ratings, default as absorption.
[Word problems](chapter-11/page-199-rating-migration-problems.pdf) · [Answers](chapter-11/page-199-rating-migration-answers.pdf)

### Lesson 200 — [Synthesis: Birth, Death, and the Two Equation Systems](chapter-11/page-200-synthesis-birth-death.pdf)
Rates to equations, forward and backward together, choosing the tool.
[Word problems](chapter-11/page-200-synthesis-birth-death-problems.pdf) · [Answers](chapter-11/page-200-synthesis-birth-death-answers.pdf)

### [Chapter 11 Dictionary](chapter-11/dictionary-11.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 11 Quiz](chapter-11/quiz-11.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 12: Continuous-Time Markov Chains — Long-Run Behavior

### Lesson 201 — [When the Flows Balance](chapter-12/page-201-balance-of-rates.pdf)
Global balance, rate out equals rate in, stationary distribution revisited.
[Word problems](chapter-12/page-201-balance-of-rates-problems.pdf) · [Answers](chapter-12/page-201-balance-of-rates-answers.pdf)

### Lesson 202 — [Solving the Stationary Equations](chapter-12/page-202-solving-pi-q.pdf)
Stationary equations, redundant equation, normalization.
[Word problems](chapter-12/page-202-solving-pi-q-problems.pdf) · [Answers](chapter-12/page-202-solving-pi-q-answers.pdf)

### Lesson 203 — [Limiting Probabilities](chapter-12/page-203-limiting-probabilities.pdf)
Limiting probability, irreducibility, dependence on the start.
[Word problems](chapter-12/page-203-limiting-probabilities-problems.pdf) · [Answers](chapter-12/page-203-limiting-probabilities-answers.pdf)

### Lesson 204 — [The Two-State Chain in the Long Run](chapter-12/page-204-two-state-long-run.pdf)
Two-state stationary distribution, relaxation to balance, forgetting the start.
[Word problems](chapter-12/page-204-two-state-long-run-problems.pdf) · [Answers](chapter-12/page-204-two-state-long-run-answers.pdf)

### Lesson 205 — [Cut Balance and Product Form](chapter-12/page-205-cut-balance.pdf)
Cut balance, product form, neighboring levels.
[Word problems](chapter-12/page-205-cut-balance-problems.pdf) · [Answers](chapter-12/page-205-cut-balance-answers.pdf)

### Lesson 206 — [The Normalizing Constant](chapter-12/page-206-normalizing-constant.pdf)
Normalizing constant, geometric weights, stability.
[Word problems](chapter-12/page-206-normalizing-constant-problems.pdf) · [Answers](chapter-12/page-206-normalizing-constant-answers.pdf)

### Lesson 207 — [Immigration and Death in the Long Run](chapter-12/page-207-immigration-death-stationary.pdf)
Offered load, Poisson stationary law, mean population.
[Word problems](chapter-12/page-207-immigration-death-stationary-problems.pdf) · [Answers](chapter-12/page-207-immigration-death-stationary-answers.pdf)

### Lesson 208 — [Finite Capacity in the Long Run](chapter-12/page-208-finite-capacity-stationary.pdf)
Truncated distribution, loss probability, blocking fraction.
[Word problems](chapter-12/page-208-finite-capacity-stationary-problems.pdf) · [Answers](chapter-12/page-208-finite-capacity-stationary-answers.pdf)

### Lesson 209 — [Visit Fractions of the Jump Chain](chapter-12/page-209-visit-fractions.pdf)
Visit fraction, embedded chain stationary distribution, jumps versus time.
[Word problems](chapter-12/page-209-visit-fractions-problems.pdf) · [Answers](chapter-12/page-209-visit-fractions-answers.pdf)

### Lesson 210 — [Holding-Time Weighting](chapter-12/page-210-holding-time-weighting.pdf)
Holding-time weighting, time fractions, slow states count more.
[Word problems](chapter-12/page-210-holding-time-weighting-problems.pdf) · [Answers](chapter-12/page-210-holding-time-weighting-answers.pdf)

### Lesson 211 — [Mean Return Time](chapter-12/page-211-mean-return-time.pdf)
Mean return time, entry rate, cycles.
[Word problems](chapter-12/page-211-mean-return-time-problems.pdf) · [Answers](chapter-12/page-211-mean-return-time-answers.pdf)

### Lesson 212 — [Occupation Time and Time Averages](chapter-12/page-212-occupation-time.pdf)
Occupation time, time average, ergodic theorem in continuous time.
[Word problems](chapter-12/page-212-occupation-time-problems.pdf) · [Answers](chapter-12/page-212-occupation-time-answers.pdf)

### Lesson 213 — [Reversibility in Continuous Time](chapter-12/page-213-ctmc-reversibility.pdf)
Detailed balance for rates, reversed generator, birth--death reversibility.
[Word problems](chapter-12/page-213-ctmc-reversibility-problems.pdf) · [Answers](chapter-12/page-213-ctmc-reversibility-answers.pdf)

### Lesson 214 — [Long-Run Reward and Cost Rates](chapter-12/page-214-reward-rates.pdf)
Reward rate, cost rate, average per unit time.
[Word problems](chapter-12/page-214-reward-rates-problems.pdf) · [Answers](chapter-12/page-214-reward-rates-answers.pdf)

### Lesson 215 — [Uniformization](chapter-12/page-215-uniformization.pdf)
Uniformization, uniformized chain, Poisson clock.
[Word problems](chapter-12/page-215-uniformization-problems.pdf) · [Answers](chapter-12/page-215-uniformization-answers.pdf)

### Lesson 216 — [Lumping States Together](chapter-12/page-216-lumpability.pdf)
Lumpability, aggregated chain, exact aggregation.
[Word problems](chapter-12/page-216-lumpability-problems.pdf) · [Answers](chapter-12/page-216-lumpability-answers.pdf)

### Lesson 217 — [The Machine Repair Model](chapter-12/page-217-machine-repair.pdf)
Machine repair model, finite-source queue, repair crew sizing.
[Word problems](chapter-12/page-217-machine-repair-problems.pdf) · [Answers](chapter-12/page-217-machine-repair-answers.pdf)

### Lesson 218 — [Regime Occupation Fractions](chapter-12/page-218-regime-occupation.pdf)
Occupation fraction, regime switching, long-run portfolio mix.
[Word problems](chapter-12/page-218-regime-occupation-problems.pdf) · [Answers](chapter-12/page-218-regime-occupation-answers.pdf)

### Lesson 219 — [The M/M/1 Queue in Steady State](chapter-12/page-219-queue-steady-state.pdf)
Geometric stationary law, Little's law, mean sojourn time.
[Word problems](chapter-12/page-219-queue-steady-state-problems.pdf) · [Answers](chapter-12/page-219-queue-steady-state-answers.pdf)

### Lesson 220 — [Synthesis: Long-Run Behavior in Continuous Time](chapter-12/page-220-synthesis-long-run-ct.pdf)
Balance equations together, choosing the tool, rates to fractions.
[Word problems](chapter-12/page-220-synthesis-long-run-ct-problems.pdf) · [Answers](chapter-12/page-220-synthesis-long-run-ct-answers.pdf)

### [Chapter 12 Dictionary](chapter-12/dictionary-12.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 12 Quiz](chapter-12/quiz-12.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 13: Midterm II and Renewal Processes

### Lesson 221 — [Renewals: Starting Over](chapter-13/page-221-renewal-process.pdf)
Renewal process, renewal epochs, interarrival distribution.
[Word problems](chapter-13/page-221-renewal-process-problems.pdf) · [Answers](chapter-13/page-221-renewal-process-answers.pdf)

### Lesson 222 — [Counting Renewals](chapter-13/page-222-counting-renewals.pdf)
Renewal counting process, count--waiting duality, distribution of the count.
[Word problems](chapter-13/page-222-counting-renewals-problems.pdf) · [Answers](chapter-13/page-222-counting-renewals-answers.pdf)

### Lesson 223 — [The Renewal Function](chapter-13/page-223-renewal-function.pdf)
Renewal function, expected number of renewals, growth of m(t).
[Word problems](chapter-13/page-223-renewal-function-problems.pdf) · [Answers](chapter-13/page-223-renewal-function-answers.pdf)

### Lesson 224 — [Poisson as a Renewal Process](chapter-13/page-224-poisson-renewal.pdf)
Memoryless renewals, m(t) = λt, what memorylessness buys.
[Word problems](chapter-13/page-224-poisson-renewal-problems.pdf) · [Answers](chapter-13/page-224-poisson-renewal-answers.pdf)

### Lesson 225 — [The Renewal Equation](chapter-13/page-225-renewal-equation.pdf)
Renewal equation, conditioning on the first arrival, convolution.
[Word problems](chapter-13/page-225-renewal-equation-problems.pdf) · [Answers](chapter-13/page-225-renewal-equation-answers.pdf)

### Lesson 226 — [Solving the Renewal Equation](chapter-13/page-226-solving-renewal-equation.pdf)
Recursion for discrete gaps, uniform interarrivals, checking a candidate.
[Word problems](chapter-13/page-226-solving-renewal-equation-problems.pdf) · [Answers](chapter-13/page-226-solving-renewal-equation-answers.pdf)

### Lesson 227 — [The Renewal Density](chapter-13/page-227-renewal-density.pdf)
Renewal density, instantaneous renewal rate, derivative of m(t).
[Word problems](chapter-13/page-227-renewal-density-problems.pdf) · [Answers](chapter-13/page-227-renewal-density-answers.pdf)

### Lesson 228 — [Delayed Renewals](chapter-13/page-228-delayed-renewal.pdf)
Delayed renewal process, first-arrival conditioning, equilibrium delay preview.
[Word problems](chapter-13/page-228-delayed-renewal-problems.pdf) · [Answers](chapter-13/page-228-delayed-renewal-answers.pdf)

### Lesson 229 — [The Elementary Renewal Theorem](chapter-13/page-229-elementary-renewal-theorem.pdf)
Elementary renewal theorem, renewal rate, long-run average.
[Word problems](chapter-13/page-229-elementary-renewal-theorem-problems.pdf) · [Answers](chapter-13/page-229-elementary-renewal-theorem-answers.pdf)

### Lesson 230 — [The Strong Law for Renewals](chapter-13/page-230-strong-law-renewals.pdf)
Strong law for renewals, almost sure convergence, long-run frequency.
[Word problems](chapter-13/page-230-strong-law-renewals-problems.pdf) · [Answers](chapter-13/page-230-strong-law-renewals-answers.pdf)

### Lesson 231 — [A Central Limit Theorem for Renewals](chapter-13/page-231-renewal-clt.pdf)
Normal approximation for N(t), variance of the count, inverting S_n.
[Word problems](chapter-13/page-231-renewal-clt-problems.pdf) · [Answers](chapter-13/page-231-renewal-clt-answers.pdf)

### Lesson 232 — [Wald's Equation and the Overshoot](chapter-13/page-232-wald-overshoot.pdf)
Wald's equation revisited, overshoot, bounding m(t).
[Word problems](chapter-13/page-232-wald-overshoot-problems.pdf) · [Answers](chapter-13/page-232-wald-overshoot-answers.pdf)

### Lesson 233 — [Age and Residual Life](chapter-13/page-233-age-residual.pdf)
Age, residual life, the containing interval.
[Word problems](chapter-13/page-233-age-residual-problems.pdf) · [Answers](chapter-13/page-233-age-residual-answers.pdf)

### Lesson 234 — [The Inspection Paradox in General](chapter-13/page-234-inspection-paradox-general.pdf)
Length-biased interval, second moment, variable versus deterministic gaps.
[Word problems](chapter-13/page-234-inspection-paradox-general-problems.pdf) · [Answers](chapter-13/page-234-inspection-paradox-general-answers.pdf)

### Lesson 235 — [The Equilibrium Excess Distribution](chapter-13/page-235-equilibrium-excess.pdf)
Equilibrium excess distribution, stationary residual life, survival over mean.
[Word problems](chapter-13/page-235-equilibrium-excess-problems.pdf) · [Answers](chapter-13/page-235-equilibrium-excess-answers.pdf)

### Lesson 236 — [Length-Biased Sampling](chapter-13/page-236-length-biased-sampling.pdf)
Length-biased sampling, size biasing, waiting-time applications.
[Word problems](chapter-13/page-236-length-biased-sampling-problems.pdf) · [Answers](chapter-13/page-236-length-biased-sampling-answers.pdf)

### Lesson 237 — [Midterm II: Clocks and Counts](chapter-13/page-237-midterm-clocks-counts.pdf)
Competing exponentials revisited, Poisson counts, conditioning on the total.
[Word problems](chapter-13/page-237-midterm-clocks-counts-problems.pdf) · [Answers](chapter-13/page-237-midterm-clocks-counts-answers.pdf)

### Lesson 238 — [Midterm II: Chains in Continuous Time](chapter-13/page-238-midterm-chains-ct.pdf)
Stationary distribution revisited, holding times, balance equations.
[Word problems](chapter-13/page-238-midterm-chains-ct-problems.pdf) · [Answers](chapter-13/page-238-midterm-chains-ct-answers.pdf)

### Lesson 239 — [Midterm II: Choosing the Tool](chapter-13/page-239-midterm-tool-choice.pdf)
Renewal versus Poisson versus chain, exact versus asymptotic, reading the setup.
[Word problems](chapter-13/page-239-midterm-tool-choice-problems.pdf) · [Answers](chapter-13/page-239-midterm-tool-choice-answers.pdf)

### Lesson 240 — [Synthesis: Renewal Processes](chapter-13/page-240-synthesis-renewal.pdf)
Renewal equation to limit theorems, age and residual together, rates and fractions.
[Word problems](chapter-13/page-240-synthesis-renewal-problems.pdf) · [Answers](chapter-13/page-240-synthesis-renewal-answers.pdf)

### [Chapter 13 Dictionary](chapter-13/dictionary-13.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 13 Quiz](chapter-13/quiz-13.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 14: Renewal Theorems and Renewal Rewards

### Lesson 241 — [The Key Renewal Theorem](chapter-14/page-241-key-renewal-theorem.pdf)
Key renewal theorem, renewal equation limit, directly Riemann integrable.
[Word problems](chapter-14/page-241-key-renewal-theorem-problems.pdf) · [Answers](chapter-14/page-241-key-renewal-theorem-answers.pdf)

### Lesson 242 — [Arithmetic and Nonarithmetic Gaps](chapter-14/page-242-arithmetic-gaps.pdf)
Arithmetic distribution, span, nonarithmetic distribution.
[Word problems](chapter-14/page-242-arithmetic-gaps-problems.pdf) · [Answers](chapter-14/page-242-arithmetic-gaps-answers.pdf)

### Lesson 243 — [Blackwell's Theorem](chapter-14/page-243-blackwell-theorem.pdf)
Blackwell's theorem, window count, expected renewals in a late window.
[Word problems](chapter-14/page-243-blackwell-theorem-problems.pdf) · [Answers](chapter-14/page-243-blackwell-theorem-answers.pdf)

### Lesson 244 — [When the Renewal Density Settles](chapter-14/page-244-renewal-density-convergence.pdf)
Convergence of the renewal density, lattice oscillation, smoothing by variability.
[Word problems](chapter-14/page-244-renewal-density-convergence-problems.pdf) · [Answers](chapter-14/page-244-renewal-density-convergence-answers.pdf)

### Lesson 245 — [Rewards Earned per Cycle](chapter-14/page-245-cycle-rewards.pdf)
Cycle reward, reward and length together, expected reward per cycle.
[Word problems](chapter-14/page-245-cycle-rewards-problems.pdf) · [Answers](chapter-14/page-245-cycle-rewards-answers.pdf)

### Lesson 246 — [The Renewal Reward Theorem](chapter-14/page-246-renewal-reward-theorem.pdf)
Renewal reward theorem, long-run reward rate, cost per unit time.
[Word problems](chapter-14/page-246-renewal-reward-theorem-problems.pdf) · [Answers](chapter-14/page-246-renewal-reward-theorem-answers.pdf)

### Lesson 247 — [Time Averages versus Cycle Averages](chapter-14/page-247-time-versus-cycle-average.pdf)
Time average, cycle average, length bias in rewards.
[Word problems](chapter-14/page-247-time-versus-cycle-average-problems.pdf) · [Answers](chapter-14/page-247-time-versus-cycle-average-answers.pdf)

### Lesson 248 — [Replacement Policies and Cost Rates](chapter-14/page-248-replacement-policies.pdf)
Age replacement policy, block replacement policy, minimizing the cost rate.
[Word problems](chapter-14/page-248-replacement-policies-problems.pdf) · [Answers](chapter-14/page-248-replacement-policies-answers.pdf)

### Lesson 249 — [Regenerative Processes](chapter-14/page-249-regenerative-process.pdf)
Regenerative process, regeneration epoch, iid cycles.
[Word problems](chapter-14/page-249-regenerative-process-problems.pdf) · [Answers](chapter-14/page-249-regenerative-process-answers.pdf)

### Lesson 250 — [Long-Run Fractions from Cycles](chapter-14/page-250-long-run-fraction-regenerative.pdf)
Expected time in a set per cycle, long-run fraction, cycle accounting.
[Word problems](chapter-14/page-250-long-run-fraction-regenerative-problems.pdf) · [Answers](chapter-14/page-250-long-run-fraction-regenerative-answers.pdf)

### Lesson 251 — [Stationary Distributions from Regeneration](chapter-14/page-251-stationary-from-regeneration.pdf)
Return cycles, stationary probability as a cycle fraction, mean recurrence revisited.
[Word problems](chapter-14/page-251-stationary-from-regeneration-problems.pdf) · [Answers](chapter-14/page-251-stationary-from-regeneration-answers.pdf)

### Lesson 252 — [Semi-Markov Processes](chapter-14/page-252-semi-markov.pdf)
Semi-Markov process, embedded chain revisited, holding-time distributions.
[Word problems](chapter-14/page-252-semi-markov-problems.pdf) · [Answers](chapter-14/page-252-semi-markov-answers.pdf)

### Lesson 253 — [Alternating Renewal Processes](chapter-14/page-253-alternating-renewal.pdf)
Alternating renewal process, up time, down time.
[Word problems](chapter-14/page-253-alternating-renewal-problems.pdf) · [Answers](chapter-14/page-253-alternating-renewal-answers.pdf)

### Lesson 254 — [Availability](chapter-14/page-254-availability.pdf)
Availability, long-run fraction up, downtime per year.
[Word problems](chapter-14/page-254-availability-problems.pdf) · [Answers](chapter-14/page-254-availability-answers.pdf)

### Lesson 255 — [Inspecting an On/Off System](chapter-14/page-255-random-inspection-availability.pdf)
Inspection at a random time, residual up time, age in state.
[Word problems](chapter-14/page-255-random-inspection-availability-problems.pdf) · [Answers](chapter-14/page-255-random-inspection-availability-answers.pdf)

### Lesson 256 — [A Machine That Fails and Is Repaired](chapter-14/page-256-machine-repair-cycles.pdf)
Failure and repair cycles, profit rate, availability with costs.
[Word problems](chapter-14/page-256-machine-repair-cycles-problems.pdf) · [Answers](chapter-14/page-256-machine-repair-cycles-answers.pdf)

### Lesson 257 — [Inventory Cycles](chapter-14/page-257-inventory-cycles.pdf)
Order-up-to policy, reorder cycle, holding and ordering costs.
[Word problems](chapter-14/page-257-inventory-cycles-problems.pdf) · [Answers](chapter-14/page-257-inventory-cycles-answers.pdf)

### Lesson 258 — [Insurance Surplus Cycles](chapter-14/page-258-insurance-surplus-cycles.pdf)
Premium income rate, claim cost rate, profit per cycle.
[Word problems](chapter-14/page-258-insurance-surplus-cycles-problems.pdf) · [Answers](chapter-14/page-258-insurance-surplus-cycles-answers.pdf)

### Lesson 259 — [Portfolio Rebalancing Cycles](chapter-14/page-259-rebalancing-cycles.pdf)
Rebalancing cycle, transaction cost rate, drift between rebalances.
[Word problems](chapter-14/page-259-rebalancing-cycles-problems.pdf) · [Answers](chapter-14/page-259-rebalancing-cycles-answers.pdf)

### Lesson 260 — [Synthesis: Renewal Theorems and Rewards](chapter-14/page-260-synthesis-renewal-rewards.pdf)
Key theorem to reward rate, cycles and fractions, choosing the cycle.
[Word problems](chapter-14/page-260-synthesis-renewal-rewards-problems.pdf) · [Answers](chapter-14/page-260-synthesis-renewal-rewards-answers.pdf)

### [Chapter 14 Dictionary](chapter-14/dictionary-14.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 14 Quiz](chapter-14/quiz-14.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 15: Queueing Theory

### Lesson 261 — [Naming a Queue](chapter-15/page-261-queue-notation.pdf)
Kendall notation, service discipline, work-conserving.
[Word problems](chapter-15/page-261-queue-notation-problems.pdf) · [Answers](chapter-15/page-261-queue-notation-answers.pdf)

### Lesson 262 — [Traffic Intensity and Stability](chapter-15/page-262-traffic-and-stability.pdf)
Utilization, offered load, stability condition.
[Word problems](chapter-15/page-262-traffic-and-stability-problems.pdf) · [Answers](chapter-15/page-262-traffic-and-stability-answers.pdf)

### Lesson 263 — [Little's Law](chapter-15/page-263-little-law.pdf)
Little's law, mean number in system, mean number in queue.
[Word problems](chapter-15/page-263-little-law-problems.pdf) · [Answers](chapter-15/page-263-little-law-answers.pdf)

### Lesson 264 — [Throughput, Queue Length, and Waiting](chapter-15/page-264-queue-performance.pdf)
Throughput, queue length, mean queue wait.
[Word problems](chapter-15/page-264-queue-performance-problems.pdf) · [Answers](chapter-15/page-264-queue-performance-answers.pdf)

### Lesson 265 — [The M/M/1 Stationary Distribution](chapter-15/page-265-mm1-stationary.pdf)
Geometric stationary distribution, empty-system probability, tail probability.
[Word problems](chapter-15/page-265-mm1-stationary-problems.pdf) · [Answers](chapter-15/page-265-mm1-stationary-answers.pdf)

### Lesson 266 — [M/M/1 Mean Numbers and Times](chapter-15/page-266-mm1-means.pdf)
Mean number in system, mean queue length, sensitivity near saturation.
[Word problems](chapter-15/page-266-mm1-means-problems.pdf) · [Answers](chapter-15/page-266-mm1-means-answers.pdf)

### Lesson 267 — [M/M/1 Waiting and Sojourn Times](chapter-15/page-267-mm1-waiting.pdf)
Sojourn-time distribution, queue-wait distribution, waiting-time tail.
[Word problems](chapter-15/page-267-mm1-waiting-problems.pdf) · [Answers](chapter-15/page-267-mm1-waiting-answers.pdf)

### Lesson 268 — [Busy Periods and Idle Periods](chapter-15/page-268-busy-period.pdf)
Busy period, idle period, customers per busy period.
[Word problems](chapter-15/page-268-busy-period-problems.pdf) · [Answers](chapter-15/page-268-busy-period-answers.pdf)

### Lesson 269 — [Many Servers: The M/M/c Queue](chapter-15/page-269-mmc-queue.pdf)
Multi-server queue, Erlang C formula, delay probability.
[Word problems](chapter-15/page-269-mmc-queue-problems.pdf) · [Answers](chapter-15/page-269-mmc-queue-answers.pdf)

### Lesson 270 — [Loss Systems and Erlang B](chapter-15/page-270-erlang-b-loss.pdf)
Loss system, Erlang B formula, carried load.
[Word problems](chapter-15/page-270-erlang-b-loss-problems.pdf) · [Answers](chapter-15/page-270-erlang-b-loss-answers.pdf)

### Lesson 271 — [Finite Capacity and Blocking](chapter-15/page-271-finite-capacity.pdf)
Finite-capacity queue, effective arrival rate, admitted-job waiting.
[Word problems](chapter-15/page-271-finite-capacity-problems.pdf) · [Answers](chapter-15/page-271-finite-capacity-answers.pdf)

### Lesson 272 — [Staffing to a Service Level](chapter-15/page-272-staffing-servers.pdf)
Service level, staffing level, square-root staffing.
[Word problems](chapter-15/page-272-staffing-servers-problems.pdf) · [Answers](chapter-15/page-272-staffing-servers-answers.pdf)

### Lesson 273 — [General Service: Pollaczek--Khinchine](chapter-15/page-273-mg1-pk.pdf)
Pollaczek--Khinchine formula, residual service time, mean residual life.
[Word problems](chapter-15/page-273-mg1-pk-problems.pdf) · [Answers](chapter-15/page-273-mg1-pk-answers.pdf)

### Lesson 274 — [The Variability Penalty](chapter-15/page-274-variability-penalty.pdf)
Squared coefficient of variation, variability penalty, deterministic service.
[Word problems](chapter-15/page-274-variability-penalty-problems.pdf) · [Answers](chapter-15/page-274-variability-penalty-answers.pdf)

### Lesson 275 — [Kingman's Approximation for G/G/1](chapter-15/page-275-kingman-approximation.pdf)
Kingman approximation, arrival variability, service variability.
[Word problems](chapter-15/page-275-kingman-approximation-problems.pdf) · [Answers](chapter-15/page-275-kingman-approximation-answers.pdf)

### Lesson 276 — [PASTA: Arrivals See Time Averages](chapter-15/page-276-pasta.pdf)
PASTA property, arrival-point distribution, time-average distribution.
[Word problems](chapter-15/page-276-pasta-problems.pdf) · [Answers](chapter-15/page-276-pasta-answers.pdf)

### Lesson 277 — [Jackson Networks and Traffic Equations](chapter-15/page-277-jackson-network.pdf)
Jackson network, traffic equations, routing probability.
[Word problems](chapter-15/page-277-jackson-network-problems.pdf) · [Answers](chapter-15/page-277-jackson-network-answers.pdf)

### Lesson 278 — [Product Form in Networks](chapter-15/page-278-product-form-network.pdf)
Product-form distribution, node-by-node means, network sojourn time.
[Word problems](chapter-15/page-278-product-form-network-problems.pdf) · [Answers](chapter-15/page-278-product-form-network-answers.pdf)

### Lesson 279 — [Priority Queues](chapter-15/page-279-priority-queues.pdf)
Priority queue, nonpreemptive priority, preemptive priority.
[Word problems](chapter-15/page-279-priority-queues-problems.pdf) · [Answers](chapter-15/page-279-priority-queues-answers.pdf)

### Lesson 280 — [Synthesis: Queueing Theory](chapter-15/page-280-synthesis-queueing.pdf)
Pooling, variability, stability.
[Word problems](chapter-15/page-280-synthesis-queueing-problems.pdf) · [Answers](chapter-15/page-280-synthesis-queueing-answers.pdf)

### [Chapter 15 Dictionary](chapter-15/dictionary-15.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 15 Quiz](chapter-15/quiz-15.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 16: Brownian Motion and Synthesis

### Lesson 281 — [Shrinking the Steps: The Scaled Random Walk](chapter-16/page-281-scaled-random-walk.pdf)
Scaled random walk, scaling limit, square-root-of-time rule.
[Word problems](chapter-16/page-281-scaled-random-walk-problems.pdf) · [Answers](chapter-16/page-281-scaled-random-walk-answers.pdf)

### Lesson 282 — [Brownian Motion, Defined](chapter-16/page-282-brownian-motion.pdf)
Brownian motion, sample path, Gaussian increment.
[Word problems](chapter-16/page-282-brownian-motion-problems.pdf) · [Answers](chapter-16/page-282-brownian-motion-answers.pdf)

### Lesson 283 — [Drift and Volatility](chapter-16/page-283-drift-and-volatility.pdf)
Drift, volatility, Brownian motion with drift.
[Word problems](chapter-16/page-283-drift-and-volatility-problems.pdf) · [Answers](chapter-16/page-283-drift-and-volatility-answers.pdf)

### Lesson 284 — [Self-Similarity and Symmetry](chapter-16/page-284-self-similarity.pdf)
Self-similarity, sign symmetry, time reversal.
[Word problems](chapter-16/page-284-self-similarity-problems.pdf) · [Answers](chapter-16/page-284-self-similarity-answers.pdf)

### Lesson 285 — [Covariance: The Shared Past](chapter-16/page-285-covariance-min.pdf)
Covariance function, position correlation, shared increment.
[Word problems](chapter-16/page-285-covariance-min-problems.pdf) · [Answers](chapter-16/page-285-covariance-min-answers.pdf)

### Lesson 286 — [The Martingale Property](chapter-16/page-286-martingale-property.pdf)
Martingale, fair game, Markov property.
[Word problems](chapter-16/page-286-martingale-property-problems.pdf) · [Answers](chapter-16/page-286-martingale-property-answers.pdf)

### Lesson 287 — [Quadratic Variation: Roughness Measured](chapter-16/page-287-quadratic-variation.pdf)
Quadratic variation, realized variance, nowhere differentiable.
[Word problems](chapter-16/page-287-quadratic-variation-problems.pdf) · [Answers](chapter-16/page-287-quadratic-variation-answers.pdf)

### Lesson 288 — [The Brownian Bridge](chapter-16/page-288-brownian-bridge.pdf)
Brownian bridge, pinned process, bridge variance.
[Word problems](chapter-16/page-288-brownian-bridge-problems.pdf) · [Answers](chapter-16/page-288-brownian-bridge-answers.pdf)

### Lesson 289 — [The Running Maximum and Reflection](chapter-16/page-289-running-maximum.pdf)
Maximum process, barrier probability, reflection principle.
[Word problems](chapter-16/page-289-running-maximum-problems.pdf) · [Answers](chapter-16/page-289-running-maximum-answers.pdf)

### Lesson 290 — [First Passage Times](chapter-16/page-290-first-passage.pdf)
First passage time, inverse Gaussian distribution, median hitting time.
[Word problems](chapter-16/page-290-first-passage-problems.pdf) · [Answers](chapter-16/page-290-first-passage-answers.pdf)

### Lesson 291 — [Exit Probabilities with Drift](chapter-16/page-291-exit-with-drift.pdf)
Scale function, two-sided exit probability, ever-hit probability.
[Word problems](chapter-16/page-291-exit-with-drift-problems.pdf) · [Answers](chapter-16/page-291-exit-with-drift-answers.pdf)

### Lesson 292 — [Drawdowns, Range, and the Arcsine Law](chapter-16/page-292-drawdown-arcsine.pdf)
Maximum drawdown, path range, arcsine law.
[Word problems](chapter-16/page-292-drawdown-arcsine-problems.pdf) · [Answers](chapter-16/page-292-drawdown-arcsine-answers.pdf)

### Lesson 293 — [Geometric Brownian Motion](chapter-16/page-293-geometric-brownian-motion.pdf)
Geometric Brownian motion, log return, lognormal distribution.
[Word problems](chapter-16/page-293-geometric-brownian-motion-problems.pdf) · [Answers](chapter-16/page-293-geometric-brownian-motion-answers.pdf)

### Lesson 294 — [Volatility Drag: Mean versus Median](chapter-16/page-294-volatility-drag.pdf)
Volatility drag, typical growth rate, mean--median gap.
[Word problems](chapter-16/page-294-volatility-drag-problems.pdf) · [Answers](chapter-16/page-294-volatility-drag-answers.pdf)

### Lesson 295 — [Call Options and Black--Scholes](chapter-16/page-295-call-options.pdf)
Call option, discounted payoff, Black--Scholes formula.
[Word problems](chapter-16/page-295-call-options-problems.pdf) · [Answers](chapter-16/page-295-call-options-answers.pdf)

### Lesson 296 — [Implied Volatility and Delta Hedging](chapter-16/page-296-implied-volatility.pdf)
Implied volatility, volatility smile, delta hedging.
[Word problems](chapter-16/page-296-implied-volatility-problems.pdf) · [Answers](chapter-16/page-296-implied-volatility-answers.pdf)

### Lesson 297 — [Diffusion Limits and Heavy Traffic](chapter-16/page-297-diffusion-limits.pdf)
Diffusion limit, heavy traffic, reflected Brownian motion.
[Word problems](chapter-16/page-297-diffusion-limits-problems.pdf) · [Answers](chapter-16/page-297-diffusion-limits-answers.pdf)

### Lesson 298 — [One Process, Many Lenses](chapter-16/page-298-many-lenses.pdf)
Counting lens, chain lens, diffusion lens.
[Word problems](chapter-16/page-298-many-lenses-problems.pdf) · [Answers](chapter-16/page-298-many-lenses-answers.pdf)

### Lesson 299 — [Capstone: A Portfolio Through the Course](chapter-16/page-299-capstone-portfolio.pdf)
Regime occupation, barrier risk, long-run growth.
[Word problems](chapter-16/page-299-capstone-portfolio-problems.pdf) · [Answers](chapter-16/page-299-capstone-portfolio-answers.pdf)

### Lesson 300 — [Where Stochastic Calculus Goes Next](chapter-16/page-300-ito-calculus.pdf)
Stochastic differential equation, Itô integral, Itô's lemma.
[Word problems](chapter-16/page-300-ito-calculus-problems.pdf) · [Answers](chapter-16/page-300-ito-calculus-answers.pdf)

### [Chapter 16 Dictionary](chapter-16/dictionary-16.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 16 Quiz](chapter-16/quiz-16.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Part II: Stochastic Calculus

Beyond Paolucci's course: the Itô integral, Itô's lemma and SDEs, martingales, Girsanov, Black--Scholes, and beyond, built the same way.

## Chapter 17: The Itô Integral

### Lesson 301 — [The Integral That Isn't](chapter-17/page-301-integral-that-isnt.pdf)
Evaluation point, left-endpoint sum, right-endpoint sum.
[Word problems](chapter-17/page-301-integral-that-isnt-problems.pdf) · [Answers](chapter-17/page-301-integral-that-isnt-answers.pdf)

### Lesson 302 — [Infinite Variation: Why Pathwise Sums Fail](chapter-17/page-302-infinite-variation.pdf)
Time partition, total variation, infinite variation.
[Word problems](chapter-17/page-302-infinite-variation-problems.pdf) · [Answers](chapter-17/page-302-infinite-variation-answers.pdf)

### Lesson 303 — [Information and Timing](chapter-17/page-303-information-timing.pdf)
Filtration, adapted process, non-anticipating.
[Word problems](chapter-17/page-303-information-timing-problems.pdf) · [Answers](chapter-17/page-303-information-timing-answers.pdf)

### Lesson 304 — [The Left-Endpoint Choice](chapter-17/page-304-left-endpoint-choice.pdf)
Integrand, Itô sum, stochastic integral.
[Word problems](chapter-17/page-304-left-endpoint-choice-problems.pdf) · [Answers](chapter-17/page-304-left-endpoint-choice-answers.pdf)

### Lesson 305 — [Simple Processes: Positions Held Between Trades](chapter-17/page-305-simple-processes.pdf)
Simple process, piecewise-constant integrand, holding interval.
[Word problems](chapter-17/page-305-simple-processes-problems.pdf) · [Answers](chapter-17/page-305-simple-processes-answers.pdf)

### Lesson 306 — [Integrating a Simple Process](chapter-17/page-306-simple-integral.pdf)
Elementary integral, constant integrand, telescoping increments.
[Word problems](chapter-17/page-306-simple-integral-problems.pdf) · [Answers](chapter-17/page-306-simple-integral-answers.pdf)

### Lesson 307 — [Why the Mean Is Zero](chapter-17/page-307-mean-zero.pdf)
Martingale difference, conditional expectation, independent increment.
[Word problems](chapter-17/page-307-mean-zero-problems.pdf) · [Answers](chapter-17/page-307-mean-zero-answers.pdf)

### Lesson 308 — [Variance of a Simple Integral](chapter-17/page-308-simple-variance.pdf)
Diagonal term, cross term, variance decomposition.
[Word problems](chapter-17/page-308-simple-variance-problems.pdf) · [Answers](chapter-17/page-308-simple-variance-answers.pdf)

### Lesson 309 — [Approximating the Integrand](chapter-17/page-309-approximating-integrand.pdf)
Square-integrable process, mean-square approximation, simple-process approximation.
[Word problems](chapter-17/page-309-approximating-integrand-problems.pdf) · [Answers](chapter-17/page-309-approximating-integrand-answers.pdf)

### Lesson 310 — [The Itô Isometry](chapter-17/page-310-ito-isometry.pdf)
Itô isometry, integrand energy, variance identity.
[Word problems](chapter-17/page-310-ito-isometry-problems.pdf) · [Answers](chapter-17/page-310-ito-isometry-answers.pdf)

### Lesson 311 — [Linearity and Splitting Intervals](chapter-17/page-311-linearity-intervals.pdf)
Linearity, interval additivity, reversing the integrand sign.
[Word problems](chapter-17/page-311-linearity-intervals-problems.pdf) · [Answers](chapter-17/page-311-linearity-intervals-answers.pdf)

### Lesson 312 — [The Integral as a Martingale](chapter-17/page-312-integral-martingale.pdf)
Integral process, martingale property, conditional variance.
[Word problems](chapter-17/page-312-integral-martingale-problems.pdf) · [Answers](chapter-17/page-312-integral-martingale-answers.pdf)

### Lesson 313 — [Integrating B Against Itself](chapter-17/page-313-integrating-b.pdf)
Quadratic variation, left-endpoint sum, the $B_t^2$ identity.
[Word problems](chapter-17/page-313-integrating-b-problems.pdf) · [Answers](chapter-17/page-313-integrating-b-answers.pdf)

### Lesson 314 — [Deterministic Integrands and Gaussian Integrals](chapter-17/page-314-deterministic-integrands.pdf)
Deterministic integrand, Wiener integral, Gaussian integral process.
[Word problems](chapter-17/page-314-deterministic-integrands-problems.pdf) · [Answers](chapter-17/page-314-deterministic-integrands-answers.pdf)

### Lesson 315 — [Computing More Integrals](chapter-17/page-315-computing-integrals.pdf)
Time-weighted integral, power integrand, combining identities.
[Word problems](chapter-17/page-315-computing-integrals-problems.pdf) · [Answers](chapter-17/page-315-computing-integrals-answers.pdf)

### Lesson 316 — [Covariance of Two Integrals](chapter-17/page-316-covariance-integrals.pdf)
Covariation, angle bracket, correlation of integrals.
[Word problems](chapter-17/page-316-covariance-integrals-problems.pdf) · [Answers](chapter-17/page-316-covariance-integrals-answers.pdf)

### Lesson 317 — [Gains from Trading](chapter-17/page-317-gains-from-trading.pdf)
Trading strategy, gains process, holdings process.
[Word problems](chapter-17/page-317-gains-from-trading-problems.pdf) · [Answers](chapter-17/page-317-gains-from-trading-answers.pdf)

### Lesson 318 — [Self-Financing, Previewed](chapter-17/page-318-self-financing.pdf)
Self-financing strategy, wealth process, cash position.
[Word problems](chapter-17/page-318-self-financing-problems.pdf) · [Answers](chapter-17/page-318-self-financing-answers.pdf)

### Lesson 319 — [No Foresight, No Free Lunch](chapter-17/page-319-no-foresight.pdf)
Anticipating integrand, look-ahead strategy, Stratonovich integral.
[Word problems](chapter-17/page-319-no-foresight-problems.pdf) · [Answers](chapter-17/page-319-no-foresight-answers.pdf)

### Lesson 320 — [Synthesis: The Integral, Built](chapter-17/page-320-integral-built.pdf)
Itô isometry, integral process, gains process.
[Word problems](chapter-17/page-320-integral-built-problems.pdf) · [Answers](chapter-17/page-320-integral-built-answers.pdf)

### [Chapter 17 Dictionary](chapter-17/dictionary-17.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 17 Quiz](chapter-17/quiz-17.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 18: Itô's Lemma and Stochastic Differential Equations

### Lesson 321 — [Taylor Expansion on a Rough Path](chapter-18/page-321-ito-taylor-expansion.pdf)
Taylor expansion, squared-increment rule, Itô correction.
[Word problems](chapter-18/page-321-ito-taylor-expansion-problems.pdf) · [Answers](chapter-18/page-321-ito-taylor-expansion-answers.pdf)

### Lesson 322 — [Itô's Lemma](chapter-18/page-322-ito-lemma.pdf)
Local drift, second-order term, time-derivative term.
[Word problems](chapter-18/page-322-ito-lemma-problems.pdf) · [Answers](chapter-18/page-322-ito-lemma-answers.pdf)

### Lesson 323 — [Itô's Lemma at Work](chapter-18/page-323-ito-lemma-examples.pdf)
Exponential transform, logarithmic transform, power transform.
[Word problems](chapter-18/page-323-ito-lemma-examples-problems.pdf) · [Answers](chapter-18/page-323-ito-lemma-examples-answers.pdf)

### Lesson 324 — [Itô Processes](chapter-18/page-324-ito-processes.pdf)
Itô process, drift coefficient, diffusion coefficient.
[Word problems](chapter-18/page-324-ito-processes-problems.pdf) · [Answers](chapter-18/page-324-ito-processes-answers.pdf)

### Lesson 325 — [Writing an SDE](chapter-18/page-325-writing-an-sde.pdf)
Stochastic differential, integral form, initial condition.
[Word problems](chapter-18/page-325-writing-an-sde-problems.pdf) · [Answers](chapter-18/page-325-writing-an-sde-answers.pdf)

### Lesson 326 — [What a Solution Means](chapter-18/page-326-what-a-solution-means.pdf)
Strong solution, weak solution, pathwise uniqueness.
[Word problems](chapter-18/page-326-what-a-solution-means-problems.pdf) · [Answers](chapter-18/page-326-what-a-solution-means-answers.pdf)

### Lesson 327 — [When Solutions Exist](chapter-18/page-327-existence-uniqueness.pdf)
Lipschitz condition, linear-growth condition, non-explosion condition.
[Word problems](chapter-18/page-327-existence-uniqueness-problems.pdf) · [Answers](chapter-18/page-327-existence-uniqueness-answers.pdf)

### Lesson 328 — [Constant Coefficients First](chapter-18/page-328-constant-coefficients.pdf)
Arithmetic Brownian motion, transition density, CDF and survival.
[Word problems](chapter-18/page-328-constant-coefficients-problems.pdf) · [Answers](chapter-18/page-328-constant-coefficients-answers.pdf)

### Lesson 329 — [Deriving Geometric Brownian Motion](chapter-18/page-329-deriving-gbm.pdf)
Multiplicative noise, percentage volatility, logarithmic transform.
[Word problems](chapter-18/page-329-deriving-gbm-problems.pdf) · [Answers](chapter-18/page-329-deriving-gbm-answers.pdf)

### Lesson 330 — [GBM Mean, Median, and Risk](chapter-18/page-330-gbm-moments.pdf)
Expected price, median price, log-return variance.
[Word problems](chapter-18/page-330-gbm-moments-problems.pdf) · [Answers](chapter-18/page-330-gbm-moments-answers.pdf)

### Lesson 331 — [The Ornstein--Uhlenbeck Process](chapter-18/page-331-ornstein-uhlenbeck.pdf)
Mean-reversion speed, long-run level, stationary variance.
[Word problems](chapter-18/page-331-ornstein-uhlenbeck-problems.pdf) · [Answers](chapter-18/page-331-ornstein-uhlenbeck-answers.pdf)

### Lesson 332 — [Vasicek Interest Rates](chapter-18/page-332-vasicek-rates.pdf)
Short rate, rate volatility, negative-rate probability.
[Word problems](chapter-18/page-332-vasicek-rates-problems.pdf) · [Answers](chapter-18/page-332-vasicek-rates-answers.pdf)

### Lesson 333 — [OU Moments and Forecasts](chapter-18/page-333-ou-forecasts.pdf)
Forecast variance, correlation time, autocorrelation decay.
[Word problems](chapter-18/page-333-ou-forecasts-problems.pdf) · [Answers](chapter-18/page-333-ou-forecasts-answers.pdf)

### Lesson 334 — [The Itô Product Rule](chapter-18/page-334-ito-product-rule.pdf)
Product rule, quadratic covariation, covariation correction.
[Word problems](chapter-18/page-334-ito-product-rule-problems.pdf) · [Answers](chapter-18/page-334-ito-product-rule-answers.pdf)

### Lesson 335 — [Quotients and Ratios](chapter-18/page-335-quotients-and-ratios.pdf)
Ratio process, relative price, inverse process.
[Word problems](chapter-18/page-335-quotients-and-ratios-problems.pdf) · [Answers](chapter-18/page-335-quotients-and-ratios-answers.pdf)

### Lesson 336 — [Changing Variables](chapter-18/page-336-changing-variables.pdf)
Lamperti transform, variance-stabilizing transform, scale transform.
[Word problems](chapter-18/page-336-changing-variables-problems.pdf) · [Answers](chapter-18/page-336-changing-variables-answers.pdf)

### Lesson 337 — [Itô's Lemma in Several Variables](chapter-18/page-337-multidimensional-ito.pdf)
Correlated Brownian motions, cross-partial term, covariance matrix.
[Word problems](chapter-18/page-337-multidimensional-ito-problems.pdf) · [Answers](chapter-18/page-337-multidimensional-ito-answers.pdf)

### Lesson 338 — [Portfolio Wealth as an SDE](chapter-18/page-338-portfolio-wealth.pdf)
Allocation fraction, portfolio drift, portfolio volatility.
[Word problems](chapter-18/page-338-portfolio-wealth-problems.pdf) · [Answers](chapter-18/page-338-portfolio-wealth-answers.pdf)

### Lesson 339 — [Mean-Reverting Spreads](chapter-18/page-339-mean-reverting-spreads.pdf)
Spread process, hedge ratio, entry threshold.
[Word problems](chapter-18/page-339-mean-reverting-spreads-problems.pdf) · [Answers](chapter-18/page-339-mean-reverting-spreads-answers.pdf)

### Lesson 340 — [Synthesis: From Noise to Dynamics](chapter-18/page-340-synthesis-dynamics.pdf)
Itô process, product rule, stationary variance.
[Word problems](chapter-18/page-340-synthesis-dynamics-problems.pdf) · [Answers](chapter-18/page-340-synthesis-dynamics-answers.pdf)

### [Chapter 18 Dictionary](chapter-18/dictionary-18.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 18 Quiz](chapter-18/quiz-18.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 19: Martingales and Stopping

### Lesson 341 — [Fair Games: The Martingale Condition](chapter-19/page-341-fair-games.pdf)
Martingale, integrable process, martingale condition.
[Word problems](chapter-19/page-341-fair-games-problems.pdf) · [Answers](chapter-19/page-341-fair-games-answers.pdf)

### Lesson 342 — [Three Martingales to Know](chapter-19/page-342-three-martingales.pdf)
Brownian motion, compensated square, variance clock.
[Word problems](chapter-19/page-342-three-martingales-problems.pdf) · [Answers](chapter-19/page-342-three-martingales-answers.pdf)

### Lesson 343 — [Submartingales and Supermartingales](chapter-19/page-343-sub-supermartingales.pdf)
Submartingale, supermartingale, Doob decomposition.
[Word problems](chapter-19/page-343-sub-supermartingales-problems.pdf) · [Answers](chapter-19/page-343-sub-supermartingales-answers.pdf)

### Lesson 344 — [Betting on a Fair Game](chapter-19/page-344-betting-fair-game.pdf)
Martingale transform, predictable stake, fair game.
[Word problems](chapter-19/page-344-betting-fair-game-problems.pdf) · [Answers](chapter-19/page-344-betting-fair-game-answers.pdf)

### Lesson 345 — [Stopping Times](chapter-19/page-345-stopping-times.pdf)
Stopping time, hitting time, decidable stopping rule.
[Word problems](chapter-19/page-345-stopping-times-problems.pdf) · [Answers](chapter-19/page-345-stopping-times-answers.pdf)

### Lesson 346 — [Optional Stopping](chapter-19/page-346-optional-stopping.pdf)
Optional stopping theorem, bounded stopping time, uniform integrability.
[Word problems](chapter-19/page-346-optional-stopping-problems.pdf) · [Answers](chapter-19/page-346-optional-stopping-answers.pdf)

### Lesson 347 — [Stopped Martingales and Wald](chapter-19/page-347-stopped-wald.pdf)
Stopped process, stopped martingale, Wald's second identity.
[Word problems](chapter-19/page-347-stopped-wald-problems.pdf) · [Answers](chapter-19/page-347-stopped-wald-answers.pdf)

### Lesson 348 — [Ruin by Martingales](chapter-19/page-348-ruin-by-martingales.pdf)
Two-sided exit probability, expected exit time, optional stopping theorem.
[Word problems](chapter-19/page-348-ruin-by-martingales-problems.pdf) · [Answers](chapter-19/page-348-ruin-by-martingales-answers.pdf)

### Lesson 349 — [The Exponential Martingale](chapter-19/page-349-exponential-martingale.pdf)
Exponential martingale, likelihood ratio, normalizing factor.
[Word problems](chapter-19/page-349-exponential-martingale-problems.pdf) · [Answers](chapter-19/page-349-exponential-martingale-answers.pdf)

### Lesson 350 — [Likelihood Ratios and Tilted Worlds](chapter-19/page-350-likelihood-ratios.pdf)
Likelihood ratio, tilted probability, drift shift.
[Word problems](chapter-19/page-350-likelihood-ratios-problems.pdf) · [Answers](chapter-19/page-350-likelihood-ratios-answers.pdf)

### Lesson 351 — [First Passage by Optional Stopping](chapter-19/page-351-first-passage-optional-stopping.pdf)
Exponential martingale, drifted hitting probability, first passage time.
[Word problems](chapter-19/page-351-first-passage-optional-stopping-problems.pdf) · [Answers](chapter-19/page-351-first-passage-optional-stopping-answers.pdf)

### Lesson 352 — [Detecting Drift Sequentially](chapter-19/page-352-detecting-drift.pdf)
Sequential test, log-likelihood ratio, error probability.
[Word problems](chapter-19/page-352-detecting-drift-problems.pdf) · [Answers](chapter-19/page-352-detecting-drift-answers.pdf)

### Lesson 353 — [Martingale Representation](chapter-19/page-353-martingale-representation.pdf)
Martingale representation theorem, representing integrand, Brownian filtration.
[Word problems](chapter-19/page-353-martingale-representation-problems.pdf) · [Answers](chapter-19/page-353-martingale-representation-answers.pdf)

### Lesson 354 — [Replicating a Payoff](chapter-19/page-354-replicating-payoff.pdf)
Replicating portfolio, terminal payoff, value process.
[Word problems](chapter-19/page-354-replicating-payoff-problems.pdf) · [Answers](chapter-19/page-354-replicating-payoff-answers.pdf)

### Lesson 355 — [Complete and Incomplete Markets](chapter-19/page-355-complete-markets.pdf)
Complete market, incomplete market, attainable payoff.
[Word problems](chapter-19/page-355-complete-markets-problems.pdf) · [Answers](chapter-19/page-355-complete-markets-answers.pdf)

### Lesson 356 — [The Payoff Martingale](chapter-19/page-356-payoff-martingale.pdf)
Value process, payoff martingale, hedge integrand.
[Word problems](chapter-19/page-356-payoff-martingale-problems.pdf) · [Answers](chapter-19/page-356-payoff-martingale-answers.pdf)

### Lesson 357 — [Discounted Prices and Fair Pricing](chapter-19/page-357-discounted-prices.pdf)
Discounted price process, risk-neutral probability, numéraire.
[Word problems](chapter-19/page-357-discounted-prices-problems.pdf) · [Answers](chapter-19/page-357-discounted-prices-answers.pdf)

### Lesson 358 — [The Doubling Strategy](chapter-19/page-358-doubling-strategy.pdf)
Doubling strategy, unbounded stake, optional stopping theorem.
[Word problems](chapter-19/page-358-doubling-strategy-problems.pdf) · [Answers](chapter-19/page-358-doubling-strategy-answers.pdf)

### Lesson 359 — [When Optional Stopping Fails](chapter-19/page-359-optional-stopping-fails.pdf)
Uniform integrability, escaping mass, doubling strategy.
[Word problems](chapter-19/page-359-optional-stopping-fails-problems.pdf) · [Answers](chapter-19/page-359-optional-stopping-fails-answers.pdf)

### Lesson 360 — [Synthesis: Fairness as a Tool](chapter-19/page-360-synthesis-fairness.pdf)
Martingale, optional stopping theorem, exponential martingale.
[Word problems](chapter-19/page-360-synthesis-fairness-problems.pdf) · [Answers](chapter-19/page-360-synthesis-fairness-answers.pdf)

### [Chapter 19 Dictionary](chapter-19/dictionary-19.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 19 Quiz](chapter-19/quiz-19.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 20: Girsanov and Change of Measure

### Lesson 361 — [Two Probabilities, One World](chapter-20/page-361-two-probabilities.pdf)
Equivalent measures, null event, absolute continuity.
[Word problems](chapter-20/page-361-two-probabilities-problems.pdf) · [Answers](chapter-20/page-361-two-probabilities-answers.pdf)

### Lesson 362 — [The Radon--Nikodym Derivative](chapter-20/page-362-radon-nikodym.pdf)
Radon--Nikodym derivative, density process, reweighting identity.
[Word problems](chapter-20/page-362-radon-nikodym-problems.pdf) · [Answers](chapter-20/page-362-radon-nikodym-answers.pdf)

### Lesson 363 — [Tilting a Coin](chapter-20/page-363-tilting-a-coin.pdf)
Exponential tilting, log-odds shift, odds multiplier.
[Word problems](chapter-20/page-363-tilting-a-coin-problems.pdf) · [Answers](chapter-20/page-363-tilting-a-coin-answers.pdf)

### Lesson 364 — [Updating Path Probabilities](chapter-20/page-364-updating-paths.pdf)
Path probability, posterior odds, evidence accumulation.
[Word problems](chapter-20/page-364-updating-paths-problems.pdf) · [Answers](chapter-20/page-364-updating-paths-answers.pdf)

### Lesson 365 — [The Density Martingale](chapter-20/page-365-density-martingale.pdf)
Density martingale, horizon dependence, consistent reweighting.
[Word problems](chapter-20/page-365-density-martingale-problems.pdf) · [Answers](chapter-20/page-365-density-martingale-answers.pdf)

### Lesson 366 — [Girsanov's Theorem](chapter-20/page-366-girsanov-theorem.pdf)
Girsanov theorem, shifted Brownian motion, drift removal.
[Word problems](chapter-20/page-366-girsanov-theorem-problems.pdf) · [Answers](chapter-20/page-366-girsanov-theorem-answers.pdf)

### Lesson 367 — [Constant Drift, Derived](chapter-20/page-367-constant-drift-derived.pdf)
Cameron--Martin density, mean-shift identity, noise invariance.
[Word problems](chapter-20/page-367-constant-drift-derived-problems.pdf) · [Answers](chapter-20/page-367-constant-drift-derived-answers.pdf)

### Lesson 368 — [When the Density Fails](chapter-20/page-368-when-density-fails.pdf)
Novikov condition, local martingale, strict local martingale.
[Word problems](chapter-20/page-368-when-density-fails-problems.pdf) · [Answers](chapter-20/page-368-when-density-fails-answers.pdf)

### Lesson 369 — [The Market Price of Risk](chapter-20/page-369-market-price-of-risk.pdf)
Market price of risk, Sharpe ratio, excess return.
[Word problems](chapter-20/page-369-market-price-of-risk-problems.pdf) · [Answers](chapter-20/page-369-market-price-of-risk-answers.pdf)

### Lesson 370 — [The Discounted Price under Q](chapter-20/page-370-discounted-price-q.pdf)
Risk-neutral dynamics, Q-martingale, discounted gains.
[Word problems](chapter-20/page-370-discounted-price-q-problems.pdf) · [Answers](chapter-20/page-370-discounted-price-q-answers.pdf)

### Lesson 371 — [Why the Drift Disappears](chapter-20/page-371-why-mu-disappears.pdf)
Physical measure, pricing measure, volatility invariance.
[Word problems](chapter-20/page-371-why-mu-disappears-problems.pdf) · [Answers](chapter-20/page-371-why-mu-disappears-answers.pdf)

### Lesson 372 — [Two Assets, One Brownian Motion](chapter-20/page-372-two-assets-one-brownian.pdf)
Common market price of risk, no-arbitrage drift restriction, relative pricing.
[Word problems](chapter-20/page-372-two-assets-one-brownian-problems.pdf) · [Answers](chapter-20/page-372-two-assets-one-brownian-answers.pdf)

### Lesson 373 — [The Risk-Neutral Pricing Formula](chapter-20/page-373-pricing-formula.pdf)
Risk-neutral pricing formula, discounted expectation, pricing function.
[Word problems](chapter-20/page-373-pricing-formula-problems.pdf) · [Answers](chapter-20/page-373-pricing-formula-answers.pdf)

### Lesson 374 — [Forward Prices](chapter-20/page-374-forward-prices.pdf)
Forward contract, forward price, cost of carry.
[Word problems](chapter-20/page-374-forward-prices-problems.pdf) · [Answers](chapter-20/page-374-forward-prices-answers.pdf)

### Lesson 375 — [Put--Call Parity](chapter-20/page-375-put-call-parity.pdf)
Put--call parity, synthetic forward, static replication.
[Word problems](chapter-20/page-375-put-call-parity-problems.pdf) · [Answers](chapter-20/page-375-put-call-parity-answers.pdf)

### Lesson 376 — [Pricing in Shares](chapter-20/page-376-pricing-in-shares.pdf)
Share measure, cash measure, relative-price martingale.
[Word problems](chapter-20/page-376-pricing-in-shares-problems.pdf) · [Answers](chapter-20/page-376-pricing-in-shares-answers.pdf)

### Lesson 377 — [Changing Numéraires](chapter-20/page-377-changing-numeraires.pdf)
Change of numéraire, numéraire density, exchange option.
[Word problems](chapter-20/page-377-changing-numeraires-problems.pdf) · [Answers](chapter-20/page-377-changing-numeraires-answers.pdf)

### Lesson 378 — [Importance Sampling](chapter-20/page-378-importance-sampling.pdf)
Importance sampling, rare-event simulation, variance reduction.
[Word problems](chapter-20/page-378-importance-sampling-problems.pdf) · [Answers](chapter-20/page-378-importance-sampling-answers.pdf)

### Lesson 379 — [Model Risk under Equivalent Measures](chapter-20/page-379-model-risk.pdf)
Model risk, tail reweighting, unhedgeable risk.
[Word problems](chapter-20/page-379-model-risk-problems.pdf) · [Answers](chapter-20/page-379-model-risk-answers.pdf)

### Lesson 380 — [Synthesis: Pricing by Reweighting](chapter-20/page-380-synthesis-reweighting.pdf)
Girsanov theorem, market price of risk, risk-neutral pricing formula.
[Word problems](chapter-20/page-380-synthesis-reweighting-problems.pdf) · [Answers](chapter-20/page-380-synthesis-reweighting-answers.pdf)

### [Chapter 20 Dictionary](chapter-20/dictionary-20.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 20 Quiz](chapter-20/quiz-20.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 21: Black--Scholes

### Lesson 381 — [European Options and Moneyness](chapter-21/page-381-european-options.pdf)
European option, put option, moneyness.
[Word problems](chapter-21/page-381-european-options-problems.pdf) · [Answers](chapter-21/page-381-european-options-answers.pdf)

### Lesson 382 — [The Lognormal Terminal Price](chapter-21/page-382-lognormal-terminal-price.pdf)
Standardized log return, exercise event, median terminal price.
[Word problems](chapter-21/page-382-lognormal-terminal-price-problems.pdf) · [Answers](chapter-21/page-382-lognormal-terminal-price-answers.pdf)

### Lesson 383 — [The Call Price as an Expectation](chapter-21/page-383-call-price-expectation.pdf)
Share leg, strike leg, exercise probability.
[Word problems](chapter-21/page-383-call-price-expectation-problems.pdf) · [Answers](chapter-21/page-383-call-price-expectation-answers.pdf)

### Lesson 384 — [Completing the Square](chapter-21/page-384-completing-the-square.pdf)
Completing the square, $d_2$, $d_1$.
[Word problems](chapter-21/page-384-completing-the-square-problems.pdf) · [Answers](chapter-21/page-384-completing-the-square-answers.pdf)

### Lesson 385 — [The Black--Scholes Call Formula](chapter-21/page-385-black-scholes-call.pdf)
Intrinsic value, time value, no-arbitrage bounds.
[Word problems](chapter-21/page-385-black-scholes-call-problems.pdf) · [Answers](chapter-21/page-385-black-scholes-call-answers.pdf)

### Lesson 386 — [The Put Formula and Parity](chapter-21/page-386-put-formula-parity.pdf)
Put price, parity check, protective put.
[Word problems](chapter-21/page-386-put-formula-parity-problems.pdf) · [Answers](chapter-21/page-386-put-formula-parity-answers.pdf)

### Lesson 387 — [Limits of the Formula](chapter-21/page-387-limits-of-formula.pdf)
Zero-volatility limit, expiry limit, deep moneyness.
[Word problems](chapter-21/page-387-limits-of-formula-problems.pdf) · [Answers](chapter-21/page-387-limits-of-formula-answers.pdf)

### Lesson 388 — [Dividend Yield](chapter-21/page-388-dividend-yield.pdf)
Dividend yield, dividend-adjusted spot, carry adjustment.
[Word problems](chapter-21/page-388-dividend-yield-problems.pdf) · [Answers](chapter-21/page-388-dividend-yield-answers.pdf)

### Lesson 389 — [Delta](chapter-21/page-389-delta.pdf)
Delta, call delta, put delta.
[Word problems](chapter-21/page-389-delta-problems.pdf) · [Answers](chapter-21/page-389-delta-answers.pdf)

### Lesson 390 — [The Replicating Portfolio](chapter-21/page-390-replicating-portfolio.pdf)
Hedge portfolio, cash leg, delta replication.
[Word problems](chapter-21/page-390-replicating-portfolio-problems.pdf) · [Answers](chapter-21/page-390-replicating-portfolio-answers.pdf)

### Lesson 391 — [Gamma](chapter-21/page-391-gamma.pdf)
Gamma, option convexity, delta slope.
[Word problems](chapter-21/page-391-gamma-problems.pdf) · [Answers](chapter-21/page-391-gamma-answers.pdf)

### Lesson 392 — [Discrete Hedging Error](chapter-21/page-392-hedging-error.pdf)
Hedging error, discrete rebalancing, gamma profit and loss.
[Word problems](chapter-21/page-392-hedging-error-problems.pdf) · [Answers](chapter-21/page-392-hedging-error-answers.pdf)

### Lesson 393 — [Why the Drift Never Appears](chapter-21/page-393-why-mu-never-appears.pdf)
Drift independence, physical drift, pricing drift.
[Word problems](chapter-21/page-393-why-mu-never-appears-problems.pdf) · [Answers](chapter-21/page-393-why-mu-never-appears-answers.pdf)

### Lesson 394 — [The Greeks](chapter-21/page-394-greeks.pdf)
Greeks, option sensitivity, finite-difference Greek.
[Word problems](chapter-21/page-394-greeks-problems.pdf) · [Answers](chapter-21/page-394-greeks-answers.pdf)

### Lesson 395 — [Vega and Rho](chapter-21/page-395-vega-rho.pdf)
Vega, rho, volatility point.
[Word problems](chapter-21/page-395-vega-rho-problems.pdf) · [Answers](chapter-21/page-395-vega-rho-answers.pdf)

### Lesson 396 — [Theta and Time Decay](chapter-21/page-396-theta-time-decay.pdf)
Theta, time decay, theta--gamma relation.
[Word problems](chapter-21/page-396-theta-time-decay-problems.pdf) · [Answers](chapter-21/page-396-theta-time-decay-answers.pdf)

### Lesson 397 — [Hedging a Book](chapter-21/page-397-hedging-a-book.pdf)
Delta-neutral, net delta, net gamma.
[Word problems](chapter-21/page-397-hedging-a-book-problems.pdf) · [Answers](chapter-21/page-397-hedging-a-book-answers.pdf)

### Lesson 398 — [Inverting for Implied Volatility](chapter-21/page-398-implied-volatility-inversion.pdf)
Implied-volatility inversion, Newton iteration, starting guess.
[Word problems](chapter-21/page-398-implied-volatility-inversion-problems.pdf) · [Answers](chapter-21/page-398-implied-volatility-inversion-answers.pdf)

### Lesson 399 — [The Binomial Tree Limit](chapter-21/page-399-binomial-tree-limit.pdf)
Binomial tree, risk-neutral up probability, tree limit.
[Word problems](chapter-21/page-399-binomial-tree-limit-problems.pdf) · [Answers](chapter-21/page-399-binomial-tree-limit-answers.pdf)

### Lesson 400 — [Synthesis: The Formula and Its Hedge](chapter-21/page-400-synthesis-black-scholes.pdf)
Black--Scholes formula, delta hedging, implied volatility.
[Word problems](chapter-21/page-400-synthesis-black-scholes-problems.pdf) · [Answers](chapter-21/page-400-synthesis-black-scholes-answers.pdf)

### [Chapter 21 Dictionary](chapter-21/dictionary-21.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 21 Quiz](chapter-21/quiz-21.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 22: Feynman--Kac and Pricing PDEs

### Lesson 401 — [The Pricing Function and Its Equation](chapter-22/page-401-pricing-function-equation.pdf)
Terminal condition, payoff function, backward-in-time problem.
[Word problems](chapter-22/page-401-pricing-function-equation-problems.pdf) · [Answers](chapter-22/page-401-pricing-function-equation-answers.pdf)

### Lesson 402 — [The Discounted Value Is a Martingale](chapter-22/page-402-discounted-value-martingale.pdf)
Discounted value process, zero-drift condition, It\^o expansion.
[Word problems](chapter-22/page-402-discounted-value-martingale-problems.pdf) · [Answers](chapter-22/page-402-discounted-value-martingale-answers.pdf)

### Lesson 403 — [The Black--Scholes PDE](chapter-22/page-403-black-scholes-pde.pdf)
Black--Scholes PDE, drift term, convexity term.
[Word problems](chapter-22/page-403-black-scholes-pde-problems.pdf) · [Answers](chapter-22/page-403-black-scholes-pde-answers.pdf)

### Lesson 404 — [The Theta--Gamma Budget](chapter-22/page-404-theta-gamma-budget.pdf)
Theta, gamma, theta--gamma relation.
[Word problems](chapter-22/page-404-theta-gamma-budget-problems.pdf) · [Answers](chapter-22/page-404-theta-gamma-budget-answers.pdf)

### Lesson 405 — [The Diffusion Generator](chapter-22/page-405-diffusion-generator.pdf)
Diffusion generator, infinitesimal mean, infinitesimal variance.
[Word problems](chapter-22/page-405-diffusion-generator-problems.pdf) · [Answers](chapter-22/page-405-diffusion-generator-answers.pdf)

### Lesson 406 — [The Feynman--Kac Formula](chapter-22/page-406-feynman-kac-formula.pdf)
Feynman--Kac formula, running reward, killing rate.
[Word problems](chapter-22/page-406-feynman-kac-formula-problems.pdf) · [Answers](chapter-22/page-406-feynman-kac-formula-answers.pdf)

### Lesson 407 — [The Verification Direction](chapter-22/page-407-verification-direction.pdf)
Verification argument, true martingale condition, classical solution.
[Word problems](chapter-22/page-407-verification-direction-problems.pdf) · [Answers](chapter-22/page-407-verification-direction-answers.pdf)

### Lesson 408 — [Kolmogorov Backward, Revisited](chapter-22/page-408-kolmogorov-backward-revisited.pdf)
Probabilistic solution, expectation representation, PDE--expectation duality.
[Word problems](chapter-22/page-408-kolmogorov-backward-revisited-problems.pdf) · [Answers](chapter-22/page-408-kolmogorov-backward-revisited-answers.pdf)

### Lesson 409 — [Barrier Options](chapter-22/page-409-barrier-options.pdf)
Barrier option, knock-out option, knock-in option, barrier level.
[Word problems](chapter-22/page-409-barrier-options-problems.pdf) · [Answers](chapter-22/page-409-barrier-options-answers.pdf)

### Lesson 410 — [The Method of Images](chapter-22/page-410-method-of-images.pdf)
Method of images, image term, reflection formula.
[Word problems](chapter-22/page-410-method-of-images-problems.pdf) · [Answers](chapter-22/page-410-method-of-images-answers.pdf)

### Lesson 411 — [Digital Options](chapter-22/page-411-digital-options.pdf)
Digital option, cash-or-nothing option, asset-or-nothing option.
[Word problems](chapter-22/page-411-digital-options-problems.pdf) · [Answers](chapter-22/page-411-digital-options-answers.pdf)

### Lesson 412 — [Boundary Behavior and Smoothing](chapter-22/page-412-boundary-behavior.pdf)
Asymptotic boundary condition, payoff smoothing, growth restriction.
[Word problems](chapter-22/page-412-boundary-behavior-problems.pdf) · [Answers](chapter-22/page-412-boundary-behavior-answers.pdf)

### Lesson 413 — [Finite Differences on a Grid](chapter-22/page-413-finite-differences.pdf)
Finite-difference scheme, spatial grid, grid spacing.
[Word problems](chapter-22/page-413-finite-differences-problems.pdf) · [Answers](chapter-22/page-413-finite-differences-answers.pdf)

### Lesson 414 — [The Explicit Scheme and Stability](chapter-22/page-414-explicit-scheme-stability.pdf)
Explicit scheme, stability restriction, implicit scheme.
[Word problems](chapter-22/page-414-explicit-scheme-stability-problems.pdf) · [Answers](chapter-22/page-414-explicit-scheme-stability-answers.pdf)

### Lesson 415 — [The Tree as a Discretization](chapter-22/page-415-tree-as-discretization.pdf)
Log-price grid, trinomial scheme.
[Word problems](chapter-22/page-415-tree-as-discretization-problems.pdf) · [Answers](chapter-22/page-415-tree-as-discretization-answers.pdf)

### Lesson 416 — [Monte Carlo versus the PDE](chapter-22/page-416-monte-carlo-versus-pde.pdf)
Curse of dimensionality, grid method.
[Word problems](chapter-22/page-416-monte-carlo-versus-pde-problems.pdf) · [Answers](chapter-22/page-416-monte-carlo-versus-pde-answers.pdf)

### Lesson 417 — [The Bond Pricing PDE](chapter-22/page-417-bond-pricing-pde.pdf)
Zero-coupon bond, affine term structure, bond price function.
[Word problems](chapter-22/page-417-bond-pricing-pde-problems.pdf) · [Answers](chapter-22/page-417-bond-pricing-pde-answers.pdf)

### Lesson 418 — [The Vasicek Yield Curve](chapter-22/page-418-vasicek-yield-curve.pdf)
Term structure, yield curve, short-rate model.
[Word problems](chapter-22/page-418-vasicek-yield-curve-problems.pdf) · [Answers](chapter-22/page-418-vasicek-yield-curve-answers.pdf)

### Lesson 419 — [American Options: A Preview](chapter-22/page-419-american-preview.pdf)
American option, variational inequality, free boundary, early-exercise premium.
[Word problems](chapter-22/page-419-american-preview-problems.pdf) · [Answers](chapter-22/page-419-american-preview-answers.pdf)

### Lesson 420 — [Synthesis: Expectation and PDE](chapter-22/page-420-synthesis-feynman-kac.pdf)
Feynman--Kac formula, Black--Scholes PDE, barrier option.
[Word problems](chapter-22/page-420-synthesis-feynman-kac-problems.pdf) · [Answers](chapter-22/page-420-synthesis-feynman-kac-answers.pdf)

### [Chapter 22 Dictionary](chapter-22/dictionary-22.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 22 Quiz](chapter-22/quiz-22.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 23: American Options and Optimal Stopping

### Lesson 421 — [Exercise and Continuation Regions](chapter-23/page-421-exercise-regions.pdf)
Exercise region, continuation region, immediate-exercise value.
[Word problems](chapter-23/page-421-exercise-regions-problems.pdf) · [Answers](chapter-23/page-421-exercise-regions-answers.pdf)

### Lesson 422 — [Why the Dividend-Free Call Waits](chapter-23/page-422-call-never-early.pdf)
Dividend-free call, dominance bound, strike-payment cost.
[Word problems](chapter-23/page-422-call-never-early-problems.pdf) · [Answers](chapter-23/page-422-call-never-early-answers.pdf)

### Lesson 423 — [Why the Put Exercises Early](chapter-23/page-423-put-early-exercise.pdf)
Interest on the strike, insurance value, exercise incentive.
[Word problems](chapter-23/page-423-put-early-exercise-problems.pdf) · [Answers](chapter-23/page-423-put-early-exercise-answers.pdf)

### Lesson 424 — [The Early-Exercise Premium, Decomposed](chapter-23/page-424-premium-decomposition.pdf)
Intrinsic-value floor, European-value floor, premium decomposition.
[Word problems](chapter-23/page-424-premium-decomposition-problems.pdf) · [Answers](chapter-23/page-424-premium-decomposition-answers.pdf)

### Lesson 425 — [Optimal Stopping: The Value of Choosing When](chapter-23/page-425-optimal-stopping-value.pdf)
Optimal stopping problem, admissible stopping time, optimal exercise time.
[Word problems](chapter-23/page-425-optimal-stopping-value-problems.pdf) · [Answers](chapter-23/page-425-optimal-stopping-value-answers.pdf)

### Lesson 426 — [The Snell Envelope](chapter-23/page-426-snell-envelope.pdf)
Snell envelope, obstacle process, smallest supermartingale.
[Word problems](chapter-23/page-426-snell-envelope-problems.pdf) · [Answers](chapter-23/page-426-snell-envelope-answers.pdf)

### Lesson 427 — [Dynamic Programming on a Tree](chapter-23/page-427-dynamic-programming.pdf)
Dynamic programming principle, continuation value, backward induction.
[Word problems](chapter-23/page-427-dynamic-programming-problems.pdf) · [Answers](chapter-23/page-427-dynamic-programming-answers.pdf)

### Lesson 428 — [Reading the Boundary off a Tree](chapter-23/page-428-tree-exercise-boundary.pdf)
Exercise node, continuation node, boundary estimate.
[Word problems](chapter-23/page-428-tree-exercise-boundary-problems.pdf) · [Answers](chapter-23/page-428-tree-exercise-boundary-answers.pdf)

### Lesson 429 — [The Obstacle Problem](chapter-23/page-429-obstacle-problem.pdf)
Obstacle problem, complementarity condition, PDE residual.
[Word problems](chapter-23/page-429-obstacle-problem-problems.pdf) · [Answers](chapter-23/page-429-obstacle-problem-answers.pdf)

### Lesson 430 — [Value Matching and Smooth Pasting](chapter-23/page-430-smooth-pasting.pdf)
Value matching, smooth pasting, delta continuity.
[Word problems](chapter-23/page-430-smooth-pasting-problems.pdf) · [Answers](chapter-23/page-430-smooth-pasting-answers.pdf)

### Lesson 431 — [The Perpetual American Put](chapter-23/page-431-perpetual-american-put.pdf)
Perpetual American put, critical exercise price, power solution.
[Word problems](chapter-23/page-431-perpetual-american-put-problems.pdf) · [Answers](chapter-23/page-431-perpetual-american-put-answers.pdf)

### Lesson 432 — [The Finite-Maturity Boundary](chapter-23/page-432-finite-maturity-boundary.pdf)
Time-dependent exercise boundary, near-expiry boundary, perpetual limit.
[Word problems](chapter-23/page-432-finite-maturity-boundary-problems.pdf) · [Answers](chapter-23/page-432-finite-maturity-boundary-answers.pdf)

### Lesson 433 — [American Pricing on a Binomial Tree](chapter-23/page-433-american-binomial-tree.pdf)
American tree recursion, nodewise maximum, early-exercise check.
[Word problems](chapter-23/page-433-american-binomial-tree-problems.pdf) · [Answers](chapter-23/page-433-american-binomial-tree-answers.pdf)

### Lesson 434 — [Finite Differences with a Constraint](chapter-23/page-434-constrained-finite-differences.pdf)
Constraint projection, penalty method, projected sweep.
[Word problems](chapter-23/page-434-constrained-finite-differences-problems.pdf) · [Answers](chapter-23/page-434-constrained-finite-differences-answers.pdf)

### Lesson 435 — [Longstaff--Schwartz Monte Carlo](chapter-23/page-435-longstaff-schwartz.pdf)
Longstaff--Schwartz method, regression continuation estimate, in-sample exercise bias.
[Word problems](chapter-23/page-435-longstaff-schwartz-problems.pdf) · [Answers](chapter-23/page-435-longstaff-schwartz-answers.pdf)

### Lesson 436 — [Bermudan Options](chapter-23/page-436-bermudan-options.pdf)
Bermudan option, exercise dates, Bermudan premium.
[Word problems](chapter-23/page-436-bermudan-options-problems.pdf) · [Answers](chapter-23/page-436-bermudan-options-answers.pdf)

### Lesson 437 — [Dividends and Early Exercise](chapter-23/page-437-dividends-early-exercise.pdf)
Ex-dividend date, dividend capture, critical dividend.
[Word problems](chapter-23/page-437-dividends-early-exercise-problems.pdf) · [Answers](chapter-23/page-437-dividends-early-exercise-answers.pdf)

### Lesson 438 — [Real Options: The Option to Wait](chapter-23/page-438-real-options.pdf)
Real option, investment threshold, option to wait.
[Word problems](chapter-23/page-438-real-options-problems.pdf) · [Answers](chapter-23/page-438-real-options-answers.pdf)

### Lesson 439 — [Callable Bonds](chapter-23/page-439-callable-bonds.pdf)
Callable bond, call schedule, call protection.
[Word problems](chapter-23/page-439-callable-bonds-problems.pdf) · [Answers](chapter-23/page-439-callable-bonds-answers.pdf)

### Lesson 440 — [Synthesis: Choosing When](chapter-23/page-440-synthesis-american-options.pdf)
Optimal stopping problem, free boundary, early-exercise premium.
[Word problems](chapter-23/page-440-synthesis-american-options-problems.pdf) · [Answers](chapter-23/page-440-synthesis-american-options-answers.pdf)

### [Chapter 23 Dictionary](chapter-23/dictionary-23.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 23 Quiz](chapter-23/quiz-23.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

## Chapter 24: Beyond Black--Scholes

### Lesson 441 — [The Volatility Surface](chapter-24/page-441-volatility-surface.pdf)
Implied-volatility surface, at-the-money volatility, volatility skew.
[Word problems](chapter-24/page-441-volatility-surface-problems.pdf) · [Answers](chapter-24/page-441-volatility-surface-answers.pdf)

### Lesson 442 — [What the Smile Says About Tails](chapter-24/page-442-smile-and-tails.pdf)
Fat tails, excess kurtosis, return skewness.
[Word problems](chapter-24/page-442-smile-and-tails-problems.pdf) · [Answers](chapter-24/page-442-smile-and-tails-answers.pdf)

### Lesson 443 — [Breeden--Litzenberger: Density from Call Prices](chapter-24/page-443-breeden-litzenberger.pdf)
Risk-neutral density, butterfly spread, Breeden--Litzenberger identity.
[Word problems](chapter-24/page-443-breeden-litzenberger-problems.pdf) · [Answers](chapter-24/page-443-breeden-litzenberger-answers.pdf)

### Lesson 444 — [The Variance Risk Premium](chapter-24/page-444-variance-risk-premium.pdf)
Variance risk premium, crash insurance, tail hedge.
[Word problems](chapter-24/page-444-variance-risk-premium-problems.pdf) · [Answers](chapter-24/page-444-variance-risk-premium-answers.pdf)

### Lesson 445 — [Local Volatility](chapter-24/page-445-local-volatility.pdf)
Local volatility, instantaneous variance, volatility function.
[Word problems](chapter-24/page-445-local-volatility-problems.pdf) · [Answers](chapter-24/page-445-local-volatility-answers.pdf)

### Lesson 446 — [The Dupire Formula](chapter-24/page-446-dupire-formula.pdf)
Dupire formula, call-price surface, no-arbitrage constraints.
[Word problems](chapter-24/page-446-dupire-formula-problems.pdf) · [Answers](chapter-24/page-446-dupire-formula-answers.pdf)

### Lesson 447 — [Calibrating Local Volatility](chapter-24/page-447-calibrating-local-volatility.pdf)
Calibration, vanilla option, calibration error.
[Word problems](chapter-24/page-447-calibrating-local-volatility-problems.pdf) · [Answers](chapter-24/page-447-calibrating-local-volatility-answers.pdf)

### Lesson 448 — [The Forward Smile Problem](chapter-24/page-448-forward-smile.pdf)
Forward smile, sticky strike, sticky delta.
[Word problems](chapter-24/page-448-forward-smile-problems.pdf) · [Answers](chapter-24/page-448-forward-smile-answers.pdf)

### Lesson 449 — [The Heston Model](chapter-24/page-449-heston-model.pdf)
Stochastic volatility, Heston model, variance process.
[Word problems](chapter-24/page-449-heston-model-problems.pdf) · [Answers](chapter-24/page-449-heston-model-answers.pdf)

### Lesson 450 — [Leverage: Spot and Volatility Together](chapter-24/page-450-leverage-effect.pdf)
Leverage effect, spot--volatility correlation, vol-of-vol.
[Word problems](chapter-24/page-450-leverage-effect-problems.pdf) · [Answers](chapter-24/page-450-leverage-effect-answers.pdf)

### Lesson 451 — [Pricing with Stochastic Volatility](chapter-24/page-451-heston-pricing.pdf)
Characteristic function, affine model, Fourier inversion.
[Word problems](chapter-24/page-451-heston-pricing-problems.pdf) · [Answers](chapter-24/page-451-heston-pricing-answers.pdf)

### Lesson 452 — [Variance Swaps and Volatility Hedging](chapter-24/page-452-variance-swaps.pdf)
Variance swap, variance strike, volatility hedging.
[Word problems](chapter-24/page-452-variance-swaps-problems.pdf) · [Answers](chapter-24/page-452-variance-swaps-answers.pdf)

### Lesson 453 — [Merton Jump-Diffusion](chapter-24/page-453-merton-jump-diffusion.pdf)
Jump-diffusion, Merton model, log-jump distribution.
[Word problems](chapter-24/page-453-merton-jump-diffusion-problems.pdf) · [Answers](chapter-24/page-453-merton-jump-diffusion-answers.pdf)

### Lesson 454 — [Pricing Jumps: The Merton Series](chapter-24/page-454-merton-series.pdf)
Merton series, jump compensator, jump risk premium.
[Word problems](chapter-24/page-454-merton-series-problems.pdf) · [Answers](chapter-24/page-454-merton-series-answers.pdf)

### Lesson 455 — [Hedging When Prices Jump](chapter-24/page-455-hedging-with-jumps.pdf)
Gap risk, hedge slippage, residual hedge error.
[Word problems](chapter-24/page-455-hedging-with-jumps-problems.pdf) · [Answers](chapter-24/page-455-hedging-with-jumps-answers.pdf)

### Lesson 456 — [The Crash Premium](chapter-24/page-456-crash-premium.pdf)
Crash premium, disaster state, insurance drag.
[Word problems](chapter-24/page-456-crash-premium-problems.pdf) · [Answers](chapter-24/page-456-crash-premium-answers.pdf)

### Lesson 457 — [One Market, Every Lens](chapter-24/page-457-many-lenses.pdf)
Counting process, stationary distribution, renewal reward theorem, M/M/1 queue, Brownian motion, Girsanov theorem, Black--Scholes formula, volatility smile.
[Word problems](chapter-24/page-457-many-lenses-problems.pdf) · [Answers](chapter-24/page-457-many-lenses-answers.pdf)

### Lesson 458 — [Model Risk](chapter-24/page-458-model-risk.pdf)
Calibration risk, extrapolation risk, hedge-model mismatch.
[Word problems](chapter-24/page-458-model-risk-problems.pdf) · [Answers](chapter-24/page-458-model-risk-answers.pdf)

### Lesson 459 — [Rough Volatility and Signatures](chapter-24/page-459-rough-volatility.pdf)
Rough volatility, Hurst exponent, signature method.
[Word problems](chapter-24/page-459-rough-volatility-problems.pdf) · [Answers](chapter-24/page-459-rough-volatility-answers.pdf)

### Lesson 460 — [Synthesis: The Whole Book in One Market](chapter-24/page-460-closing-synthesis.pdf)
Risk-neutral pricing formula, delta hedging, model risk.
[Word problems](chapter-24/page-460-closing-synthesis-problems.pdf) · [Answers](chapter-24/page-460-closing-synthesis-answers.pdf)

### [Chapter 24 Dictionary](chapter-24/dictionary-24.pdf)
Every term in this chapter, in the order it first appears, one line each.

### [Chapter 24 Quiz](chapter-24/quiz-24.pdf)
Twenty fresh problems, one for each lesson. The answers are not in this repo — take it alone and send your work for grading.

### [Glossary](glossary.pdf)
Every term in the book, alphabetical, one line each.

## How it works

- The homework problem itself never appears in a lesson. It stays in the weekly homework.
- Each lesson holds one intricate sample problem (a real scenario, the page's formula restated in each part, the work shown in real time) and five intricate word problems, each in a different setting.
- Every definition and formula is explained in plain language alongside the formal version: what it means, so the symbols never stand alone.
- Every formula that is introduced is derived, step by step, in numbered steps (1), (2), … with the terms that factor out or cancel crossed out, so you can see each move.
- Terms are bolded where they are first introduced. Each chapter ends with a dictionary page collecting its terms, and the book ends with a full glossary.
- Answers live apart from the questions, in the appendix. The chapter quizzes are the exception: their answers are held for grading and are not in this repo.
- One LaTeX format for the whole book. Every page uses it and nothing else.
- [preamble.pdf](preamble.pdf) — the format, rendered: packages, macros, environments, labels, links, and how to build.

## Finding things

- Every PDF is fully text-searchable: Ctrl+F (or Cmd+F) finds any word in it.
- The Index at the back of the book lists every concept with the page it is taught on; its page numbers are links.
- The PDF outline (bookmarks in your reader) lists every chapter and lesson; the table of contents links to them too.
- Inside the book, page mentions are links: the lesson links to the word problems, the word problems link to their answers in the appendix, and the answers link back to the lesson. In a standalone piece, those links point at the other piece's PDF instead.
- The repo itself is searchable: searching the repo for a term finds the lesson that teaches it.

## About the source

This repo is the published book — PDFs only. The LaTeX source the PDFs are built from is held with Muse and is not in the repo's current files, but it remains in the repo's git history and can be put back any time. New pages are built from the source and pushed here as PDFs.
