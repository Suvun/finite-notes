# A sharp amplitude threshold for logistic descent

**Suvun · P004 · Proof draft · v0.1.0**

Consider a finite sample of nonzero signed real features $x_i$ with both signs present. Labels are absorbed into the signs. Assume $1\le |x_i|\le\nu$, after common rescaling. Let $L$ be the mean of $\ln(1+\exp(-x_i w))$. Write $g=L'$, $h=L''$, and $w_*$ for the unique minimizer. There is no separate intercept or penalty. Scaling all features by the same positive factor $a$ and replacing $w$ by $w/a$ multiplies the gradient by $a$ and curvature by $a^2$, so the update scales by $1/a$. We study the one-dimensional full gradient update

```math
T(w)=w-\gamma g(w)/h(w_*),\qquad 0<\gamma<2.
```

**Theorem.** The iterates converge to the minimizer for every such sample, every allowed step and every real starting point exactly when $\nu\le\nu_*$. Above the threshold there is a finite sample and an allowed step with a nonconstant two-cycle. The threshold satisfies

```math
5.0252659047<\nu_*<5.0252659048.
```

Define $F(z)=\sqrt{6}\tanh z+\sqrt{1+3\tanh^2 z}$ and $G(z)=\sqrt{6}\tanh z-\sqrt{1+3\tanh^2 z}$. Then $\nu_*$ is the minimum over $z>0$ of the unique positive solution $s=s(z)$ of $sG(sz)=F(z)$. [Theorem 4](https://arxiv.org/pdf/2507.11228v2#page=13) of Meng et al. gives the sufficient constant 4. We use the inverse-gradient convexity idea of their [Corollary 1](https://arxiv.org/pdf/2507.11228v2#page=44) and optimize over amplitude mixtures.

## 1. From convergence to curvature

Allow positive real sample masses summing to one. Let $m_r$ be the total mass at magnitude $r$ and let $c$ be half the signed feature mean. Then

```math
g(w)=-c+\sum_r m_r(r/2)\tanh(rw/2).
```

The gradient is strictly increasing with opposite signs at its two limits. For $q>0$ such that both signs of $q$ lie in its range, write $a=g^{-1}(-q)$ and $b=g^{-1}(q)$. Put $R(q)=h(w_*)(b-a)/q$. This continuous function tends to 2 at zero. If $R(q)\le\gamma$, continuity gives equality at some positive argument no larger than $q$. The two inverse images there are exchanged by $T$.

Conversely, if $R(q)>\gamma$ throughout, then $|g(T(w))|<|g(w)|$ away from the minimizer. Indeed, starting at $b$ the next point is smaller than $b$ and strictly above $a$. If the negative gradient value is outside the range, every gradient is already strictly above it. Reflection proves the other direction.

An orbit that stays on one side moves monotonically toward the minimizer and is bounded. After any strict crossing, the new gradient magnitude is smaller than the previous one, so that magnitude is attained on both sides. Its closed sublevel set for the absolute gradient is a compact interval containing the remaining orbit. Landing on the minimizer gives a constant tail. In every case the absolute gradient has a limit, and continuity forces any cluster point to have unchanged absolute gradient after one step. Thus the only cluster point is $w_*$.

Let $\phi=(g^{-1})'$. Differentiation gives $\phi''=(3(h')^2-hh'')/h^5$ evaluated at the inverse image. If the numerator is everywhere nonnegative, the average of $\phi$ over $[-q,q]$ is at least $\phi(0)=1/h(w_*)$ by convexity. Hence $R(q)\ge2$.

## 2. The extremal pair

Fix $w=2z$ and put $t_r=\tanh(rz)$, $c_r=m_r r^2(1-t_r^2)/4$. At this point $h=\sum_r c_r$, $h'=-\sum_r c_r r t_r$ and $h''=\sum_r c_r r^2(3t_r^2-1)/2$. After normalizing $c_r$ to sum to one the required inequality becomes

```math
\sum_r c_r r^2(3t_r^2-1)\le 6(\sum_r c_r r t_r)^2.
```

Fix the mean inside the square. The left side is linear on a simplex subject to one additional linear equality. A maximizer can be chosen with at most two nonzero coordinates, since three positive coordinates admit a nonzero perturbation preserving both equalities in either direction. A single magnitude gives strict inequality. Reflection allows $z>0$, since at zero the inequality is immediate.

For two magnitudes $r<u$ put $P_r=r\sqrt{1+3t_r^2}$ and define $P_u$ similarly. Before normalization the left side multiplied by the sum of the two curvature weights minus the right side is

```math
-(P_r c_r-P_u c_u)^2+c_r c_u(6(u t_u-r t_r)^2-(P_r+P_u)^2).
```

It is nonpositive for all mixtures exactly when the bracket is nonpositive, as the square can vanish. Since $u t_u>r t_r$, division by $r$ reduces the condition to $K(s,v)=sG(sv)-F(v)\le0$ with $s=u/r$ and $v=rz$.

For $t=\tanh v$ one has $G'(v)=(1-t^2)(\sqrt{6}-3t/\sqrt{1+3t^2})>0$. The function increases from −1 to $\sqrt{6}-2$. Thus $sG(sv)$ is strictly increasing once positive and grows without bound. There is a unique root of $K(s,v)=0$, continuous in $v$, and the inequality holds up to and including that root.

The root exceeds $1/(\sqrt{6}-2)>2$. As $v$ tends to zero it diverges since $G(sv)>0$ requires $\tanh(sv)>1/\sqrt{3}$. At infinity it tends to $(\sqrt{6}+2)/(\sqrt{6}-2)>9$. Section 4 exhibits a value below 6, so the minimum is attained. This proves sufficiency including equality.

## 3. Necessity with integer samples

Choose $s$ strictly above the minimum and no larger than $\nu$. At a minimizing $z$ the bracket for magnitudes $1,s$ is strictly positive. Set $c_1:c_s=P_s:P_1$ and recover $m_r$ by dividing by $r^2(1-t_r^2)/4$ and normalizing. Allocate a common fraction $\theta$ of each magnitude to the positive sign, where

```math
2\theta-1=(\sum_r m_r r t_r)/(\sum_r m_r r).
```

This fraction is strictly between zero and one, and gives $w_*=2z$. Now $\phi''(0)<0$. The mean of $\phi$ over $[-q,q]$ equals $\phi(0)+\phi''(0)q^2/6+o(q^2)$, so $R(q)<2$ for small positive $q$. At a fixed such $q$, all three inverse images at $-q,0,q$ vary continuously with the masses since $h>0$. Rational approximation preserves both signs and the strict inequality. Clearing denominators yields integer multiplicities. Choosing $\gamma=R(q)$ gives the cycle.

## 4. A rational certificate

Let $l=5.0252659047$ and $u=5.0252659048$. The accompanying checker establishes $G(0.125l)<0$ and $l(\sqrt{6}-2)<F(0.47)$. Monotonicity of both functions excludes the two tails for $K(l,z)$. On the remaining interval, both second derivatives have absolute value below 12. Indeed, in the derivative formula above, the bracket and its plus-sign analogue have magnitude below 4, their derivatives in $t$ have magnitude at most 3, and $|t'|\le1$.

Thus $|K_{zz}|\le12(l^3+1)$. On each interval of width $d$, the larger endpoint upper bound plus $12(l^3+1)d^2/8$ bounds the function by linear interpolation. Bisection certifies negativity on 155 intervals. At $z=0.3427823795$ the checker gives $K(u,z)>0$, proving the stated bracket.

All comparisons use rational enclosures. For $0\le x\le64$, enclose $\exp(x/16)$ through order 48, rounding each term outwards in units of $10^{-24}$. Twice the next term bounds the remainder since later ratios are below one half. Raise the endpoints to power 32 to enclose $\exp(2x)$ and apply the increasing transform $(y-1)/(y+1)$. Square roots use scaled integer square roots.

**Additional checks.** For six samples supported on $-1,1,s$, the checker brackets the minimizer by bisection. On positive arguments $h$ decreases, so endpoint bounds enclose the normalized step. Interval evaluation gives opposite strict signs of $T(T(w))-w$ at two points below the minimizer. A zero between them is a genuine two-cycle. These are examples, not claims of optimal step sizes.

**Disclosure.** AI tools assisted with derivation, writing and verification. This draft is not a formal proof. Independent human review and priority are unconfirmed.

**Reference.** Si Yi Meng, Baptiste Goujaud, Antonio Orvieto & Christopher De Sa, [Gradient Descent on Logistic Regression: Do Large Step-Sizes Work with Data on the Sphere?](https://arxiv.org/abs/2507.11228v2), v2.

[Overview](README.md) · [中文](README.zh-CN.md) · [License](../../LICENSE.md)
