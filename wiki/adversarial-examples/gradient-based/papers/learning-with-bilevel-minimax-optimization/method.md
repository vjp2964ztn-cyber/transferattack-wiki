---
type: Gradient-based
title: Method
description: 方法：双层极小极大表述（式 3-4）、SWM 单步联合更新扰动与代理 soft weights（式 5）、IGA 用共轭梯度近似超梯度（式 6-7）、Fast/Full 两阶段与理论界。

status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-21T07:23:46+00:00'
paper_title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
section: method
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2608.11815v1
  title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
3 Methodology
3.1 Preliminary
Webeginbyformalizingthestandardtransferattackparadigm.Let Di = (ui, vi)
denote the i-th data pair from dataset D = {(ui, vi)}M i=1, and Sω represent the
surrogate model parameterized by ω ∈ Ω. The surrogate loss on Di is written
as Ls(Sω (ui), vi). In Vanilla Transfer Attack (VTA) [36], the objective is to
maximize the surrogate loss under perturbation constraints:
max
ϕ∈C
{
Ls(ϕ; Sω , Di) := Ls(Sω (ui + ϕ), vi)
}
, (1)
where the perturbation ϕ is constrained within an ϵ-bounded ℓq norm ball C =
{ϕ | ∥ϕ∥q ≤ ϵ},andistypicallygeneratedvia K-stepprojectedgradientupdates:
ϕk+1 ← ΠC (ϕk + α ·sgn(∇ϕLs(ϕk ; Sω , Di))) , (2)
for k = 0, 1, · · · , K − 1, where α is the step size, ΠC denotes projection onto C,
and sgn(·) is the sign operation. We denote IP by δ (i.e., ϕ0 = δ), which serves as
the seed of the perturbation trajectory. Such single-level optimization neglects
the interplay among different variables, limiting its generalization capability.
3.2 Bilevel-Minimax Adversarial Transfer
As shown in Fig. 2, BMAT departs from the VTA paradigm by explicitly modeling
a ternary coupling among these variables under a bilevel-minimax hierarchy. We
next formalize this formulation and derive the bottom-up solver.
Bilevel with Minimax Formulation We cast transfer attacks into a bilevel
optimization problem whose inner subproblem adopts a minimax structure.
Inner Minimax Modeling. During attack iterations, perturbations that
exploit universal gradient features of robust surrogates tend to exhibit enhanced
transferability across victim models [62]. Motivated by this, BMAT first introduces
an inner minimax objective, i.e., f over ϕ and ω to capture their interaction:
min
ϕ∈C
max
ω∈Ω
{
f (ϕ, ω) := −Ls(ϕ, Sω ; Di) − τ R(Sω ; Di)
}
, (3)
where R(Sω ; Di) := Ls(Sω (ui), vi) serves as a natural-accuracy regularizer with
respect to ω, and τ > 0 is the coefficient to balance robustness and natural
accuracy. Unlike VTA, which optimizes ϕ against a fixed pretrained surrogate,
6 Y. Liu et al.
this formulation jointly adapts both surrogate and perturbation to cultivate
universal gradient features for cross-architecture transferability.
Bilevel Modeling. IP critically shapes the attack trajectory and the even-
tual transferability of ϕ. VTA only evaluates transferability implicitly through
the surrogate loss, which can cause AEs to overfit surrogate-specific artifacts.
Instead of choosing δ heuristically, BMAT optimizes IP using feedback from a
pseudo-surrogate model P. In practice, P is instantiated by reusing the avail-
able white-box surrogate (or its Bayesian version [37]), without introducing any
extra victim access, thus keeping the threat model identical to VTA. Let Lp de-
note the loss w.r.t. P. We then formulate the following bilevel–minimax problem:
min
δ∈C
{
F (δ, ϕ∗(δ)) := − Lp ( ϕ∗(δ); P, Di )} ,
where ϕ∗(δ) := arg min
ϕ∈C
max
ω∈Ω
f (ϕ, ω),s.t., ϕ0 = δ. (4)
Here ϕ∗(δ) denotes the finite-step inner response induced by Eq. (3) when the
attack trajectory is seeded at ϕ0 = δ, rather than an exact global minimizer.
Thus, the outer objective evaluates this local trajectory response on P and up-
dates δ accordingly. This view provides a principled mechanism for learning IP
that consistently leads to stronger transfer attacks, with (i) the inner level per-
forming robustness-aware adaptation of (ϕ, ω) and (ii) the outer level optimizing
δ for trajectory seeding and improved transferability.
Algorithm 1: BMAT.
Input: Outer step T , inner step ˜K, attack step
K, surrogate Sω , pseudo-surrogate P
1 // I: Learning IP
2 Initialize: IP δ0 , pretrained weights ω0
3 for t = 0 to T − 1 do
4 ϕ0 ← δt // Trajectory Seeding
5 // Soft Weight Modulator
6 for k = 0 to ˜K − 1 do
7 Compute ∇ϕ fk , ∇ω fk
8 Update ϕk , ωk via Eq. (5)
9 // Implicit Gradient Approximator
10 h ← IGA
(
∇ϕ F (ϕ ˜K ), ∇2 ϕ f (ϕ ˜K ) )
11 δt+1 ←
ΠC
(
δt − α · sgn((∇2 δϕ f (ϕ ˜K ))⊤ h) )
12 // II: Fast Transfer w/ Learned IP
13 ϕ0 ← δT // Warm-Start
14 for k = 0 to K − 1 do
15 ϕk+1 ←
ΠC
(
ϕk + α · sgn
(
∇ϕ Ls (ϕk ; Sω , Di )
))
16 return Final attack ϕK
Bottom-up Solver for BMAT
We design a bottom-up solver
comprisingSWMandIGA,aligned
with the hierarchical problem
structure.
SoftWeightModulator.To
efficiently solve Eq. (3), we in-
troduce SWM to jointly update
ϕ and ω with a single backward
pass. Each outer iteration begins
with ϕ0 = δt, seeding the pertur-
bation trajectory with the current
initialization estimate. SWM then
performs ˜K inner steps to jointly
optimize (ϕk, ωk) at low cost:
{
ωk+1
ϕk+1
}
←
{
ωk + γ∇ω fk
ϕk − β∇ϕfk
}
(5)
where fk := f (ϕk, ωk). Here the pretrained surrogate ω0 serves as hard weights,
and ωk are soft, adapted weights used within the inner loop. At the begin-
ning of outer iteration (each batch), we restore ω0 from the clean surrogate,
so that SWM performs only local, attack-specific adaptation without accumu-
lating cross-batch drift away from the original model. This design strengthens
Bilevel-Minimax Adversarial Transfer 7
the perturbation using robustness-aware surrogate responses without incurring
extra backward passes compared to VTA.
Algorithm 2: IGA for Computing h.
1 Function IGA(∇ϕ F , ∇2 ϕ f ):
Input: h0 = 0, tolerance ζ, max
iterations N
2 r0 ← ∇ϕ F , p0 ← r0
3 for ν = 0, 1, . . . , N do
4 ην ←
r⊤ ν rν
p⊤ν (∇2 ϕ f ·pν )
5 hν+1 ← hν + ην pν ,
rν+1 ← rν − ην (∇2 ϕ f · pν )
6 if ∥∇2 ϕ f · hν+1 − ∇ϕ F ∥2 ≤ ζ then
7 return hν+1
8 // Fletcher-Reeves Conjugation
9 λν ←
r⊤ ν+1 rν+1
r⊤ν rν ,
pν+1 ← rν+1 + λν pν
10 return hN
ImplicitGradientApprox-
imator. Central to the outer-
level IP optimization is the
hypergradient calculation, i.e.,
∇δ F (δ, ϕ∗(δ)) [20, 44, 49, 86].
Whereas, unrolling the full in-
ner minimax trajectory and back-
propagatingthrough {ϕk, ωk} ˜K k=1
incurs prohibitive computational
and memory costs [19,22,45]. In-
stead, BMAT employs an implicit-
gradient approximation to com-
pute the hypergradient w.r.t. δ.
By the implicit function theo-
rem[45],attheapproximateinner
optimum ϕ∗(δ), we have
∇δ F (δ, ϕ∗(δ)) = ( ∇2 δϕf )⊤( ∇2 ϕϕf )−1 ∇ϕF, (6)
which can be equivalently rewritten as
∇δ F (δ, ϕ∗(δ)) ≈ ( ∇2 δϕf )⊤ h, where ∇2 ϕϕf h = ∇ϕF. (7)
Here h is the solution of a linear system defined by ∇2 ϕϕf and ∇ϕF. We denote
the solver as IGA(∇ϕF, ∇2 ϕf ), which returns h for approximating ∇δ F (ϕ ˜K (δ)),
with details provided in Alg. 2. IGA introduces a Fletcher-Reeves conjugate gra-
dient [59],which avoids explicit Hessians and high-order backpropagation while
respecting our bilevel-minimax coupling. h is then substituted into Eq. (7) to
update δ. Note that Eq. (6) presents the idealized expression. In practice, we
adoptadampedvariant (∇2 ϕϕf +ρI)−1 toensurelocalinvertibilityandnumerical
stability.
Fast Transfer with IP. To attack unknown victim models, BMAT performs
a standard iterative attack initialized at ϕ0 = δT . The learned IP accelerates
convergence and consistently yields stronger black-box transfer than VTA. The
complete procedure is summarized in Alg. 1.
Algorithm Analysis The optimization dynamics of such bilevel-minimax for-
mulations remain less understood in transfer-based attacks. Inspired by recent
progress on bilevel optimization [30,45,82], we provide a stability-oriented analy-
sisoftheregularized BMATunderthestandardformulation: min
δ∈C
F
(
δ, ϕ∗(δ), ω∗(δ) ) ,
where the inner response is defined by (ϕ∗(δ), ω∗(δ)) = arg min
ϕ∈C
max
ω∈Ω
f (ϕ, ω).
8 Y. Liu et al.
Lemma 1. The following descent inequality holds:
F (δt+1, ϕt+1, ˜K , ωt+1, ˜K ) ≤ F (δt, ϕt, ˜K , ωt, ˜K ) − α 2 ‖‖∇δ F (δt, ϕt, ˜K , ωt, ˜K ) ‖‖2
+ α 2 ϵ2 IGA + LF α2 2 ( GF + ϵIGA )2 .
Lemma 2. The inner updates in BMAT (i.e., SWM) satisfy the following bounds:
‖‖ϕt+1, ˜K − ϕ∗(δt+1) ‖‖2 ≤ ( 1 + β2L2 ϕ ) ˜K ‖‖δt − ϕ∗(δt+1) ‖‖2 + β2 ˜K ϵ2 ϕ,
‖‖ωt+1, ˜K − ω∗(δt+1) ‖‖2 ≤ ( 1 + γ2L2 ω ) ˜K ‖‖ω0 − ω∗(δt+1) ‖‖2 + γ2 ˜K ϵ2 ω .
The following result characterizes the averaged stationarity behavior of the outer
updates and provides insight into the stability of coupled optimization dynamics.
Theorem 1. After running BMAT for T iterations with step sizes α = β = γ = c√ T
(where c > 0 is a suitable constant), there exist a constant C > 0 and error terms
ϵIGA, ϵ( ˜K) ϕ , ϵ( ˜K) ω such that
1
T + 1
T∑
t=0
‖‖∇δ F (δt, ϕt, ˜K , ωt, ˜K ) ‖‖2 ≤ C√ T + ϵ2 IGA + ( ϵ( ˜K) ϕ )2 + ( ϵ( ˜K) ω )2 .
```

<!-- pdf-extraction:end -->
