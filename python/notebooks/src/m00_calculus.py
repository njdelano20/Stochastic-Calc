# %% [markdown]
# # Module 0 — The Calculus Toolkit, Checked by Computer
#
# **Read alongside:** your Calc 1 refresher. **Textbook link:** lessons 12, 16 and 18 use every idea here.
#
# **What this module is for.** Stochastic calculus is ordinary calculus plus one new rule. Before the new
# rule makes sense, the old ones have to feel solid. Here every rule is *computed by brute force first*
# and only then compared with the formula, so a formula is never something you take on trust.
#
# | Idea | Plain meaning | Where it comes back |
# |---|---|---|
# | derivative | slope of a curve at one point | Greeks (delta, gamma), Ito's formula |
# | product rule | how a product changes when both factors change | the stochastic product rule (Module 4) |
# | second derivative | how fast the slope itself changes (curvature) | the Ito correction term ½ f'' dt |
# | Taylor polynomial | a curve approximated by a polynomial near one point | *the* derivation of Ito's formula |
# | definite integral | area under a curve = limit of sums | expectations of densities, the Ito integral |
# | integration by parts | the product rule run backwards | E[X] for the exponential, Module 4 |
#
# Every `assert` below is a claim. If the notebook runs to the end, every claim held.

# %%
import numpy as np
import matplotlib.pyplot as plt

from stochcalc import calculus as calc

# %% [markdown]
# ## 1. The derivative is a limit of slopes
#
# The slope between two nearby points is rise over run: $\frac{f(x+h)-f(x-h)}{2h}$.
# As $h$ shrinks, that slope settles on one number, the **derivative** $f'(x)$.
#
# For $f(x) = x^3$ the power rule says $f'(x) = 3x^2$, so $f'(2) = 12$. Watch the
# brute-force slope close in on 12:

# %%
f = lambda x: x**3
for h in [1e-1, 1e-2, 1e-3]:
    print(f"h = {h:<6}  slope = {calc.derivative(f, 2.0, h):.8f}")

assert abs(calc.derivative(f, 2.0) - 12.0) < 1e-6           # power rule: d/dx x^3 = 3x^2
assert abs(calc.derivative(np.exp, 0.7) - np.exp(0.7)) < 1e-8  # e^x is its own derivative
assert abs(calc.derivative(np.log, 4.0) - 0.25) < 1e-8       # d/dx ln x = 1/x
assert abs(calc.derivative(np.sin, 1.0) - np.cos(1.0)) < 1e-8

# %% [markdown]
# **How fast does the error shrink?** For the central difference, halving $h$ cuts the
# error by about 4: the error is proportional to $h^2$. ("Order 2" — you will meet
# *orders of convergence* again in Module 8, where SDE schemes have order ½ or 1.)

# %%
errs = [abs(calc.derivative(np.exp, 1.0, h) - np.e) for h in [0.1, 0.05, 0.025]]
ratios = [errs[i] / errs[i + 1] for i in range(2)]
print("error ratios when h halves:", np.round(ratios, 3))
assert all(abs(q - 4.0) < 0.05 for q in ratios)             # error ~ h^2

# %% [markdown]
# ## 2. The product rule — the one your diagnostic flagged
#
# If $u(x)$ and $v(x)$ both change, their product changes by
# $$ (uv)' = u'v + uv'. $$
# **Why, in one picture:** think of $uv$ as the area of a rectangle with sides $u$ and $v$.
# Nudge $x$: the rectangle grows by a strip $\Delta u \cdot v$ on one side, a strip
# $u \cdot \Delta v$ on the other, and a tiny corner $\Delta u\,\Delta v$.
# Divide by $\Delta x$ and shrink: the strips give $u'v + uv'$ and the corner vanishes
# because it is *two* small things multiplied.
#
# Hold on to that corner. In Module 4 the corner $dW \cdot dW$ does **not** vanish —
# it equals $dt$ — and that is the entire difference between Ito calculus and this one.

# %%
u, du = np.sin, np.cos
v, dv = (lambda x: x**2), (lambda x: 2 * x)
uv = lambda x: u(x) * v(x)
for x0 in [0.3, 1.0, 2.5]:
    numeric = calc.derivative(uv, x0)
    rule = du(x0) * v(x0) + u(x0) * dv(x0)
    assert abs(numeric - rule) < 1e-7, (x0, numeric, rule)

# the corner term: (du)(dv) is order h^2, so divided by h it -> 0
for h in [1e-2, 1e-3, 1e-4]:
    corner = (u(1 + h) - u(1)) * (v(1 + h) - v(1)) / h
    print(f"h = {h:<6} corner / h = {corner:.2e}")
assert abs((u(1 + 1e-4) - u(1)) * (v(1 + 1e-4) - v(1)) / 1e-4) < 1e-3

# %% [markdown]
# **Chain rule** (needed for $e^{\sigma W}$ later): $\frac{d}{dx} g(h(x)) = g'(h(x))\,h'(x)$ —
# outside derivative, evaluated at the inside, times the inside derivative.

# %%
g = lambda x: np.exp(0.3 * x**2)
chain = lambda x: np.exp(0.3 * x**2) * 0.6 * x
for x0 in [-1.0, 0.5, 2.0]:
    assert abs(calc.derivative(g, x0) - chain(x0)) < 1e-6

# %% [markdown]
# ## 3. The second derivative and partial derivatives
#
# $f''(x)$ is the slope of the slope: **curvature**. For $f(x)=x^2$ it is 2 everywhere;
# for $e^x$ it is $e^x$. In Ito's formula, $\tfrac12 f''$ multiplies $dt$.
#
# A **partial derivative** changes one input and freezes the others. An option price
# $V(t, S)$ has $\partial V/\partial S$ (delta) and $\partial V/\partial t$ (theta).

# %%
assert abs(calc.second_derivative(lambda x: x**2, 3.0) - 2.0) < 1e-5
assert abs(calc.second_derivative(np.exp, 1.0) - np.e) < 1e-5

F = lambda t, s: np.exp(-0.05 * t) * s**2               # a toy V(t, S)
assert abs(calc.partial(F, (1.0, 10.0), 1) - np.exp(-0.05) * 20) < 1e-6   # dF/dS = e^{-0.05t} 2S
assert abs(calc.partial(F, (1.0, 10.0), 0) - (-0.05) * np.exp(-0.05) * 100) < 1e-6

# %% [markdown]
# ## 4. Taylor polynomials: a curve, locally, is a polynomial
#
# $$ f(x) \approx f(x_0) + f'(x_0)(x-x_0) + \tfrac12 f''(x_0)(x-x_0)^2 + \dots $$
# The first term is the level, the second the slope, the third the bend.
#
# This is *the* tool behind Ito's formula: write $f(W_{t+dt}) - f(W_t)$ as a Taylor
# expansion in $dW$ and keep every term that survives as $dt \to 0$. In ordinary calculus
# only the first-order term survives. With Brownian motion the second one survives too.

# %%
x0 = 0.0
xs = np.linspace(-2, 2, 201)
p1 = calc.taylor_poly([1, 1], x0, xs)              # e^x ≈ 1 + x
p2 = calc.taylor_poly([1, 1, 1], x0, xs)           # + x^2/2
p4 = calc.taylor_poly([1, 1, 1, 1, 1], x0, xs)     # ... + x^4/24

fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot(xs, np.exp(xs), "k", lw=2, label="$e^x$")
for p, lab in [(p1, "order 1"), (p2, "order 2"), (p4, "order 4")]:
    ax.plot(xs, p, "--", label=lab)
ax.set_ylim(-1, 7); ax.legend(); ax.set_title("Taylor polynomials of $e^x$ around 0")
plt.show()

# near x0, each extra term shrinks the error: for small dx, error of order-n ~ dx^(n+1)
dx = 0.01
e1 = abs(np.exp(dx) - calc.taylor_poly([1, 1], 0, dx))
e2 = abs(np.exp(dx) - calc.taylor_poly([1, 1, 1], 0, dx))
assert e1 < 1e-4 and e2 < 1e-6 and e2 < e1 / 50
assert np.max(np.abs(p4 - np.exp(xs))[np.abs(xs) <= 1]) < 0.01

# %% [markdown]
# ## 5. The definite integral is a limit of sums — the one your diagnostic flagged
#
# $\int_a^b f(x)\,dx$ is the area under $f$ between $a$ and $b$. Cut $[a,b]$ into $n$ slices,
# make a rectangle on each, add them up. Where you measure the rectangle's height —
# **left** end, **right** end or **middle** — changes each sum, but for an ordinary
# smooth function all three agree in the limit.
#
# The **fundamental theorem of calculus** links the two halves of calculus: if
# $F' = f$, then $\int_a^b f(x)\,dx = F(b) - F(a)$.
#
# Example: $\int_0^2 x^2 dx = \left[\tfrac{x^3}{3}\right]_0^2 = \tfrac83$.

# %%
exact = 8 / 3
for n in [10, 100, 1000]:
    L = calc.riemann_sum(lambda x: x**2, 0, 2, n, "left")
    R = calc.riemann_sum(lambda x: x**2, 0, 2, n, "right")
    M = calc.riemann_sum(lambda x: x**2, 0, 2, n, "mid")
    print(f"n={n:>5}  left={L:.6f}  right={R:.6f}  mid={M:.6f}   exact={exact:.6f}")

assert abs(calc.riemann_sum(lambda x: x**2, 0, 2, 100_000, "left") - exact) < 1e-4
assert abs(calc.riemann_sum(lambda x: x**2, 0, 2, 100_000, "right") - exact) < 1e-4
assert abs(calc.trapezoid(lambda x: x**2, 0, 2) - exact) < 1e-5
assert abs(calc.trapezoid(np.exp, 0, 1) - (np.e - 1)) < 1e-6         # F = e^x
assert abs(calc.trapezoid(lambda x: 1 / x, 1, np.e, 10_000) - 1.0) < 1e-6  # F = ln x

# %% [markdown]
# **Keep this in mind for Module 3.** For a Brownian path the left sum and the midpoint sum
# do **not** agree in the limit: $\sum W_{t_k}\,\Delta W_k$ and $\sum W_{\text{mid}}\,\Delta W_k$
# converge to different numbers. Stochastic calculus has to pick one, and finance picks the
# left end, because a trader must choose a position *before* seeing the next price move.

# %%
x = np.linspace(0, 2, 11)
fig, ax = plt.subplots(figsize=(6, 3))
xx = np.linspace(0, 2, 200)
ax.plot(xx, xx**2, "k")
ax.bar(x[:-1], x[:-1] ** 2, width=0.2, align="edge", alpha=0.35, edgecolor="C0", label="left sum")
ax.set_title("Left Riemann sum for $x^2$ on [0, 2], n = 10"); ax.legend()
plt.show()

# %% [markdown]
# ## 6. Integrals with probability: densities and expectations
#
# A **density** $f(x)$ has area 1 under it. Probabilities are areas:
# $P(a \le X \le b) = \int_a^b f(x)\,dx$, and the mean is $E[X] = \int x f(x)\,dx$.
# (This is textbook lesson 16.)
#
# Exponential density with rate $\lambda$: $f(x) = \lambda e^{-\lambda x}$ for $x \ge 0$ (lesson 12).

# %%
lam = 2.0
dens = lambda x: lam * np.exp(-lam * x)
upper = 40 / lam                                  # far enough that the leftover area is ~e^{-40}
assert abs(calc.trapezoid(dens, 0, upper, 200_000) - 1.0) < 1e-6           # total area 1
assert abs(calc.trapezoid(dens, 0, 1, 20_000) - (1 - np.exp(-lam))) < 1e-8  # P(X <= 1) = 1 - e^{-λ}
mean = calc.trapezoid(lambda x: x * dens(x), 0, upper, 200_000)
assert abs(mean - 1 / lam) < 1e-6                                          # E[X] = 1/λ

# %% [markdown]
# ## 7. Integration by parts: the product rule backwards
#
# Integrate both sides of $(uv)' = u'v + uv'$ from $a$ to $b$:
# $$ \int_a^b u\,v'\,dx = \big[uv\big]_a^b - \int_a^b u'\,v\,dx. $$
# **Use:** trade an integral you cannot do for one you can.
#
# Derivation of $E[X] = 1/\lambda$ for the exponential, step by step:
#
# (1) $E[X] = \int_0^\infty x\,\lambda e^{-\lambda x}\,dx$. Take $u = x$, $v' = \lambda e^{-\lambda x}$, so $u' = 1$, $v = -e^{-\lambda x}$.
#
# (2) $= \big[-x e^{-\lambda x}\big]_0^\infty + \int_0^\infty e^{-\lambda x}\,dx$.
#
# (3) The bracket is $0 - 0$ (the exponential beats $x$ at infinity; $x = 0$ at the bottom).
#
# (4) $= \left[-\tfrac1\lambda e^{-\lambda x}\right]_0^\infty = \tfrac1\lambda$.
#
# Check each piece numerically:

# %%
B = 40 / lam
lhs = calc.trapezoid(lambda x: x * lam * np.exp(-lam * x), 0, B, 200_000)
bracket = (-B * np.exp(-lam * B)) - (-0 * np.exp(0))
rest = calc.trapezoid(lambda x: np.exp(-lam * x), 0, B, 200_000)
assert abs(bracket) < 1e-15                 # step (3)
assert abs(lhs - (bracket + rest)) < 1e-8   # step (2): parts formula holds
assert abs(rest - 1 / lam) < 1e-6           # step (4)

# %% [markdown]
# ## 8. Preview: why $dW^2 = dt$ breaks the rules
#
# Take steps of a coin walk scaled to size $\sqrt{dt}$, so each squared step is exactly $dt$.
# Over $[0, 1]$ the squared steps add to 1, **no matter how fine the grid**. For a smooth
# function the squared increments add to roughly zero. That one difference is Module 3.

# %%
from stochcalc import rng as make_rng
g = make_rng(0)
for n in [10, 1000, 100_000]:
    dt = 1 / n
    steps = g.choice([-1, 1], size=n) * np.sqrt(dt)
    smooth = np.diff(np.sin(np.linspace(0, 1, n + 1)))
    print(f"n={n:>7}  sum(walk step^2) = {np.sum(steps**2):.4f}   sum(smooth step^2) = {np.sum(smooth**2):.2e}")
    assert abs(np.sum(steps**2) - 1.0) < 1e-9
assert np.sum(np.diff(np.sin(np.linspace(0, 1, 100_001))) ** 2) < 1e-4

# %% [markdown]
# ## Summary
#
# * A derivative is a limit of slopes; the product rule is "two strips, and the corner vanishes."
# * A Taylor polynomial is the derivative information packed into a local approximation.
# * An integral is a limit of sums; for smooth functions it doesn't matter where in each slice you sample.
# * Integration by parts is the product rule integrated.
# * For random walks, the "corner" $dW^2$ does not vanish. **Next:** `exercises/m00.py`, then Module 1.
