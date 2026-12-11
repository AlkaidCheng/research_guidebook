---
title: Uncertainty Intervals
summary: "How the error bar on a counted or weighted quantity is estimated and carried through histogram arithmetic: confidence intervals, Poisson and likelihood intervals, sums of squared weights, and the propagation of uncertainties."
references:
  neyman1937: "J. Neyman, *Outline of a theory of statistical estimation based on the classical theory of probability*, Phil. Trans. R. Soc. Lond. A **236** (1937) 333."
  pdg2024: "G. Cowan, *Statistics*, Chapter 40 in S. Navas et al. (Particle Data Group), *Review of Particle Physics*, Phys. Rev. D **110** (2024) 030001."
  feldman1998: "G. J. Feldman and R. D. Cousins, *A unified approach to the classical statistical analysis of small signals*, Phys. Rev. D **57** (1998) 3873, [arXiv:physics/9711021](https://arxiv.org/abs/physics/9711021)."
  garwood1936: "F. Garwood, *Fiducial limits for the Poisson distribution*, Biometrika **28** (1936) 437."
  wilks1938: "S. S. Wilks, *The large-sample distribution of the likelihood ratio for testing composite hypotheses*, Ann. Math. Statist. **9** (1938) 60."
  james1975: "F. James and M. Roos, *Minuit: a system for function minimization and analysis of the parameter errors and correlations*, Comput. Phys. Commun. **10** (1975) 343."
  cowan2011: "G. Cowan, K. Cranmer, E. Gross and O. Vitells, *Asymptotic formulae for likelihood-based tests of new physics*, Eur. Phys. J. C **71** (2011) 1554, [arXiv:1007.1727](https://arxiv.org/abs/1007.1727)."
  kish1965: "L. Kish, *Survey Sampling*, Wiley, New York (1965)."
  bohm2014: "G. Bohm and G. Zech, *Statistics of weighted Poisson events and its applications*, Nucl. Instrum. Meth. A **748** (2014) 1, [arXiv:1309.1287](https://arxiv.org/abs/1309.1287)."
  barlow1993: "R. Barlow and C. Beeston, *Fitting using finite Monte Carlo samples*, Comput. Phys. Commun. **77** (1993) 219."
  james2006: "F. James, *Statistical Methods in Experimental Physics*, 2nd edition, World Scientific, Singapore (2006)."
  cowan1998: "G. Cowan, *Statistical Data Analysis*, Oxford University Press, Oxford (1998)."
  clopper1934: "C. J. Clopper and E. S. Pearson, *The use of confidence or fiducial limits illustrated in the case of the binomial*, Biometrika **26** (1934) 404."
  barlow2003: "R. Barlow, *Asymmetric errors*, in *Proceedings of PHYSTAT2003*, SLAC, eConf C030908 (2003) WEMT002, [arXiv:physics/0401042](https://arxiv.org/abs/physics/0401042)."
  skellam1946: "J. G. Skellam, *The frequency distribution of the difference between two Poisson variates belonging to different populations*, J. R. Stat. Soc. **109** (1946) 296."
  cousins2008: "R. D. Cousins, J. T. Linnemann and J. Tucker, *Evaluation of three methods for calculating statistical significance when incorporating a systematic uncertainty into a test of the background-only hypothesis for a Poisson process*, Nucl. Instrum. Meth. A **595** (2008) 480, [arXiv:physics/0702156](https://arxiv.org/abs/physics/0702156)."
---

Every point drawn in a histogram carries an error bar, and every error bar
answers a statistical question: which values of the underlying parameter are
compatible with what was observed? For a large count of unweighted events the
answer is the familiar $n \pm \sqrt{n}$, and no more thought is needed. The
answer changes when the count is small, when the entries carry weights, and
when histograms are added, subtracted or divided. Mistakes made there are
silent, because a plausible error bar is drawn either way.

This chapter builds the answer from its foundations. It defines a confidence
interval and its coverage (Section 5.1), constructs intervals for a Poisson
count (Section 5.2) and from the likelihood (Section 5.3), treats histograms
filled with weighted events (Section 5.4), and derives the rules that carry
uncertainties through arithmetic, with the difference of two histograms of
counts as a worked case (Section 5.5). It closes with the conventions of the
ROOT histogram classes (Section 5.6), which most analyses rely on.

## Confidence intervals

### Definition and coverage

Let $x$ be the outcome of an experiment whose distribution depends on an
unknown parameter $\theta$. An interval estimate is a pair of functions of the
data, $\theta_\mathrm{lo}(x)$ and $\theta_\mathrm{hi}(x)$, chosen so that the
interval between them contains the true value of $\theta$ with a stated
probability.

!!! definition "Confidence interval"
    An interval $[\theta_\mathrm{lo}(x), \theta_\mathrm{hi}(x)]$ is a
    confidence interval at confidence level $1 - \alpha$ if, whatever the true
    value of $\theta$,

    $$
    P\big(\theta_\mathrm{lo}(X) \le \theta \le \theta_\mathrm{hi}(X);\, \theta\big) \ge 1 - \alpha .
    \label{eq:ui-coverage}
    $$

    The probability on the left, a function of $\theta$, is the *coverage* of
    the interval.

The probability in $\eqref{eq:ui-coverage}$ is a statement about the
procedure, not about the parameter: $\theta$ is fixed and the interval is
random. Of many repetitions of the experiment, at least a fraction $1 - \alpha$
yield an interval that contains $\theta$; a single interval either contains it
or does not. The construction is due to Neyman [@neyman1937], and the
Statistics review of the Particle Data Group [@pdg2024] records the
conventions that particle physics follows.

### The confidence level of an error bar

By convention, an error bar carries the probability content of one standard
deviation of a Gaussian distribution,

$$
1 - \alpha = \operatorname{erf}\!\left(\tfrac{1}{\sqrt{2}}\right) = 0.6827 ,
\label{eq:ui-one-sigma}
$$

and limits are quoted at 90% or 95%. A standard deviation and a confidence
interval are nevertheless different objects. The standard deviation $\sigma$ is
a property of the sampling distribution of an estimator $\hat\theta$; the
interval $\hat\theta \pm \hat\sigma$ is a 68.27% confidence interval only when
$\hat\theta$ is Gaussian-distributed about $\theta$ with a width that does not
depend on $\theta$. For a small count neither condition holds. A result written
$\hat\theta^{+a}_{-b}$ reports the interval
$[\hat\theta - b, \hat\theta + a]$; the half-widths $a$ and $b$ are not
standard deviations, and Section 5.5.3 shows why the distinction matters.

### Ordering and discreteness

The requirement $\eqref{eq:ui-coverage}$ does not fix the interval. A
*central* interval leaves probability $\alpha/2$ in each tail of the sampling
distribution; an upper limit leaves all of $\alpha$ below; the
likelihood-ratio ordering of Feldman and Cousins [@feldman1998] passes
smoothly from an upper limit to a two-sided interval as the signal grows, and
never returns an empty interval near a physical boundary. Error bars on
histogram contents are central intervals unless stated otherwise.

For discrete data the coverage cannot equal $1 - \alpha$ for every value of
$\theta$: the data take countably many values, so the intervals do too, and
the coverage jumps whenever $\theta$ crosses an interval end. An interval
that satisfies $\eqref{eq:ui-coverage}$ therefore *over-covers* for most
values of $\theta$; such an interval is called conservative.

!!! remark "Coverage is the test of a method"
    An interval construction, exact or approximate, is judged by its coverage
    as a function of the true parameter, computed from the sampling
    distribution or by simulation. Figure 5.2 and Table 5.4 are checks of this
    kind.

## Counting experiments

### The Poisson model

When events occur independently at a constant mean rate, the number $n$
recorded in a bin follows the Poisson distribution

$$
P(n; \mu) = \frac{\mu^n e^{-\mu}}{n!} ,
\label{eq:ui-poisson}
$$

whose mean and variance both equal $\mu$. The maximum-likelihood estimate is
$\hat\mu = n$, and estimating the variance $\mu$ by $n$ gives the error bar
$\sqrt{n}$.

### The $n \pm \sqrt{n}$ interval

The interval $[n - \sqrt{n}, n + \sqrt{n}]$ replaces the Poisson distribution
by a Gaussian of variance $n$. It is adequate for large $n$ and fails for
small $n$ in three ways. At $n = 0$ it has zero width and asserts $\mu = 0$
exactly. It is symmetric, while the Poisson distribution is skewed towards
large values. And its coverage, shown in Figure 5.2, falls to 0.30 at
$\mu = 0.5$ and oscillates between 0.53 and 0.81 for $2 \le \mu \le 15$.

### The central interval

The central confidence interval follows from Neyman's construction. Its
lower end $\mu_\mathrm{lo}$ is the mean for which a count of $n$ or more has
probability $\alpha/2$, and its upper end $\mu_\mathrm{hi}$ the mean for which a
count of $n$ or fewer has probability $\alpha/2$:

$$
\sum_{k=n}^{\infty} P(k; \mu_\mathrm{lo}) = \frac{\alpha}{2} , \qquad
\sum_{k=0}^{n} P(k; \mu_\mathrm{hi}) = \frac{\alpha}{2} .
\label{eq:ui-central-conditions}
$$

The Poisson tail sums equal the distribution function $F_{\chi^2_m}$ of a
$\chi^2$ variable with $m$ degrees of freedom,

$$
\sum_{k=0}^{n} P(k; \mu) = 1 - F_{\chi^2_{2n+2}}(2\mu) ,
\label{eq:ui-poisson-chi2}
$$

which turns $\eqref{eq:ui-central-conditions}$ into the closed form of
Garwood [@garwood1936],

$$
\mu_\mathrm{lo} = \tfrac{1}{2} F^{-1}_{\chi^2_{2n}}\!\left(\tfrac{\alpha}{2}\right) , \qquad
\mu_\mathrm{hi} = \tfrac{1}{2} F^{-1}_{\chi^2_{2n+2}}\!\left(1 - \tfrac{\alpha}{2}\right) ,
\label{eq:ui-garwood}
$$

with $\mu_\mathrm{lo} = 0$ for $n = 0$. An empty bin has the upper end
$\mu_\mathrm{hi} = -\ln(\alpha/2) = 1.84$. The interval is often called the
Garwood interval, or the exact Poisson interval: exact in the sense that its
coverage is at least $1 - \alpha$ for every $\mu$, not that it equals
$1 - \alpha$. Table 5.1 lists it for a range of counts, beside the
likelihood-ratio interval of Section 5.3, and Figure 5.1 draws the three
intervals of this chapter side by side.

| $n$ | $n \pm \sqrt{n}$ | Central (Garwood) | Likelihood ratio |
|---:|:---:|:---:|:---:|
| 0 | $\pm 0$ | $0\,/\,{+1.84}$ | $0\,/\,{+0.50}$ |
| 1 | $\pm 1.00$ | $-0.83\,/\,{+2.30}$ | $-0.70\,/\,{+1.36}$ |
| 2 | $\pm 1.41$ | $-1.29\,/\,{+2.64}$ | $-1.10\,/\,{+1.77}$ |
| 3 | $\pm 1.73$ | $-1.63\,/\,{+2.92}$ | $-1.42\,/\,{+2.08}$ |
| 5 | $\pm 2.24$ | $-2.16\,/\,{+3.38}$ | $-1.92\,/\,{+2.58}$ |
| 10 | $\pm 3.16$ | $-3.11\,/\,{+4.27}$ | $-2.84\,/\,{+3.50}$ |
| 25 | $\pm 5.00$ | $-4.97\,/\,{+6.07}$ | $-4.67\,/\,{+5.34}$ |
| 100 | $\pm 10.00$ | $-9.98\,/\,{+11.03}$ | $-9.67\,/\,{+10.34}$ |

Table: 68.27% intervals for the mean of a Poisson count $n$, written as
the errors below and above $n$. The central interval is wider than the other two
at every $n$; all three approach $\pm\sqrt{n}$ as $n$ grows.

![The 68.27% intervals for the mean of a Poisson count: $n \pm \sqrt{n}$ (grey), the likelihood-ratio interval (blue) and the central Garwood interval (red), for observed counts from 0 to 10. The dot marks the observed count. At $n = 0$ the first interval has zero width.](figures/poisson-intervals.svg)

### Coverage

Figure 5.2 shows the coverage of the three intervals as a function of the
true mean, computed exactly by summing $\eqref{eq:ui-poisson}$ over the counts
whose interval contains $\mu$. The central interval never falls below
68.27%, as its construction guarantees, and over-covers by a wide margin: its
average coverage for $2 \le \mu \le 15$ is 0.76. The other two oscillate about
the nominal value, with averages of 0.67 ($n \pm \sqrt{n}$) and 0.68
(likelihood ratio) over the same range but excursions down to 0.53 and 0.55.
Below $\mu = 1$ both fail badly. The $n \pm \sqrt{n}$ interval of an empty
bin never contains a positive mean, so that interval's coverage starts from
zero and stays below 0.33 up to $\mu = 0.59$. The likelihood-ratio interval
of an empty bin, $[0, 0.5]$, stops containing the mean above $\mu = 0.5$,
where the coverage drops to 0.30.

![Coverage of the three 68.27% intervals of Figure 5.1 as a function of the true Poisson mean. The sawtooth shape is the discreteness of the count: the coverage jumps whenever $\mu$ crosses an end of one of the intervals. The central interval never covers less than the nominal 68.27% (dashed).](figures/poisson-coverage.svg)

!!! remark "Error bars on data points"
    Collider experiments commonly draw data points with the central interval,
    which ROOT provides as an option (Section 5.6). The conservative coverage
    is the price of a guarantee that holds at every count. An empty bin then
    carries an upper error of 1.84; whether empty bins are drawn with it is a
    presentation choice, and a plot should be consistent about it.

## Likelihood intervals

### The likelihood ratio

For data $x$ and a model with likelihood $L(\theta) = P(x; \theta)$, the
likelihood-ratio statistic compares each value of the parameter with the best
fit $\hat\theta$:

$$
t(\theta) = -2 \ln \frac{L(\theta)}{L(\hat\theta)} .
\label{eq:ui-lr}
$$

By Wilks' theorem [@wilks1938], $t(\theta)$ evaluated at the true value
follows a $\chi^2$ distribution with one degree of freedom when the sample is
large. The set $\{\theta : t(\theta) \le 1\}$ is then a 68.27% confidence
interval, and $t \le 3.84$ gives 95%. The interval is invariant under a
monotonic change of parameters, $\theta \to g(\theta)$, and is asymmetric
wherever the likelihood is.

For a single Poisson count, $\eqref{eq:ui-poisson}$ gives

$$
t(\mu) = 2\left[\mu - n + n \ln\frac{n}{\mu}\right] ,
\label{eq:ui-poisson-lr}
$$

where the logarithmic term vanishes for $n = 0$, so that $t = 2\mu$ and the
interval is $[0, 0.5]$. The last column of Table 5.1 lists the interval for
other counts. Wilks' theorem is asymptotic, and Figure 5.2 shows its limit:
the interval covers 68% on average but not at every $\mu$.

### Parabolic errors

Expanding $t(\theta)$ to second order about its minimum gives

$$
t(\theta) \approx \frac{(\theta - \hat\theta)^2}{\hat\sigma^2} , \qquad
\hat\sigma^{-2} = -\frac{\partial^2 \ln L}{\partial \theta^2}\bigg|_{\theta = \hat\theta} ,
\label{eq:ui-parabolic}
$$

so the parabolic approximation to the likelihood-ratio interval is
$\hat\theta \pm \hat\sigma$. For a Poisson count, $-\partial^2 \ln L /
\partial\mu^2 = n/\mu^2$, and at $\hat\mu = n$ this gives $\hat\sigma =
\sqrt{n}$: the $n \pm \sqrt{n}$ interval is the parabolic approximation to the
likelihood-ratio interval, and the difference between the two columns of
Table 5.1 measures how far the Poisson likelihood is from a parabola.

The minimiser MINUIT [@james1975] computes both. HESSE evaluates
$\hat\sigma$ from the matrix of second derivatives; MINOS searches for the
parameter values at which $t$ has risen by one (the negative log-likelihood by
one half) and returns asymmetric errors. The two agree when the likelihood is
Gaussian in the parameter, and their difference is a quick test of that
assumption.

### Profiling nuisance parameters

A model usually has parameters besides the one of interest. These nuisance
parameters $\nu$ are eliminated by maximising the likelihood over them at each
value of $\theta$, which defines the profile likelihood ratio

$$
\lambda_\mathrm{p}(\theta) = \frac{L\big(\theta, \hat{\hat\nu}(\theta)\big)}{L(\hat\theta, \hat\nu)} ,
\label{eq:ui-profile}
$$

where $\hat{\hat\nu}(\theta)$ is the conditional maximum-likelihood estimate.
Wilks' theorem applies to $t_\mathrm{p} = -2 \ln \lambda_\mathrm{p}$ as it does
to $\eqref{eq:ui-lr}$, so $t_\mathrm{p} \le 1$ defines a 68.27% interval. This
is the statistic behind the limits and significances of the
[Statistical Inference](../hep/statistical-inference.md) chapter [@cowan2011], and the
interval MINOS reports when other parameters float in the fit.

!!! example "The difference of two Poisson means"
    Two independent counts $A$ and $B$ have means $\mu_A$ and $\mu_B$; the
    parameter of interest is $\delta = \mu_A - \mu_B$, and $\mu_B$ is the
    nuisance parameter. The likelihood is
    $L(\delta, \mu_B) = P(A; \delta + \mu_B)\, P(B; \mu_B)$. Setting its
    derivative with respect to $\mu_B$ to zero gives a quadratic equation whose
    positive root is the conditional estimate

    $$
    \hat{\hat\mu}_B(\delta) = \frac{A + B - 2\delta + \sqrt{(A + B - 2\delta)^2 + 8B\delta}}{4} .
    \label{eq:ui-profile-mub}
    $$

    Inserting it into $\eqref{eq:ui-profile}$ gives $t_\mathrm{p}(\delta)$,
    and the two solutions of $t_\mathrm{p}(\delta) = 1$ are the interval ends.
    For $A = 5$ and $B = 2$ the interval is $3^{+2.85}_{-2.59}$. Table 5.3
    compares it with other error bars for the same difference.

## Weighted histograms

### The sum of squared weights

Simulated events carry weights: generator weights, which are negative for
part of a next-to-leading-order sample; the normalisation of a sample to an
integrated luminosity; and corrections applied event by event, such as
pile-up reweighting and efficiency scale factors. The content of a bin is then
the sum $S = \sum_i w_i$ over the events that fall into it.

Let the number of events $N$ in the bin be Poisson-distributed with mean
$\nu$, and the weights be independent draws from a common distribution,
independent of $N$. Then $S$ follows a compound Poisson distribution with

$$
E[S] = \nu\, E[w] , \qquad
V[S] = E[N]\, V[w] + V[N]\, E[w]^2 = \nu\, E[w^2] .
\label{eq:ui-compound}
$$

Since $E\big[\sum_i w_i^2\big] = \nu\, E[w^2]$, the sum of squared weights is
an unbiased estimate of the variance of the bin content, and its square root is
the error of the bin:

$$
\hat\sigma_S = \sqrt{\textstyle\sum_i w_i^2} .
\label{eq:ui-sumw2}
$$

!!! definition "Sum of squared weights"
    For a bin filled with weights $w_i$, the sum $\sum_i w_i^2$, which
    estimates the variance of the bin content. Its square root is the
    *sumw2 error* of the bin, after the ROOT method that enables it. For unit
    weights it reduces to $\sqrt{N}$.

The result holds for negative weights as well: the bin content may then be
negative, while its variance estimate stays positive. It needs one number per
bin besides the content, and that number cannot be recovered from the content
afterwards. A histogram that stores only $\sum_i w_i$ has lost its errors.

### Scaling and normalisation

Multiplying a histogram by a constant $c$ multiplies every content by $c$ and
every sum of squared weights by $c^2$, so errors scale by $|c|$. Normalising a
simulated sample to an integrated luminosity $\mathcal{L}$ assigns each event
the weight $\sigma\mathcal{L}/N_\mathrm{gen}$; the relative error of a bin is
then $1/\sqrt{N}$ for the $N$ simulated events in it. This describes the size
of the simulated sample, not the statistical uncertainty of the data the
prediction will be compared with.

Normalising to unit area divides every bin by the total, which is itself
random. The bins of the normalised histogram are correlated, and the per-bin
error obtained by scaling treats the total as a constant.

### The effective number of entries

The statistical power of a weighted bin is measured by the effective number
of entries [@kish1965]

$$
n_\mathrm{eff} = \frac{\left(\sum_i w_i\right)^2}{\sum_i w_i^2} ,
\label{eq:ui-neff}
$$

the number of unweighted events whose count would have the same relative
error, $\hat\sigma_S / S = 1/\sqrt{n_\mathrm{eff}}$. By the Cauchy–Schwarz
inequality $n_\mathrm{eff} \le N$, with equality when all weights are
equal; a few large weights reduce it sharply, which makes it a
useful diagnostic for a reweighted sample. It loses its meaning when
$\sum_i w_i \le 0$.

### Intervals for weighted bins

A weighted bin content is not Poisson-distributed, and no exact interval
exists for it. Two approximations are in use. The Gaussian interval
$S \pm \sqrt{\sum_i w_i^2}$ is adequate when $n_\mathrm{eff}$ is large. The
*scaled Poisson* approximation [@bohm2014] treats $S/s$, with
$s = \sum_i w_i^2 / \sum_i w_i$, as a Poisson count of mean $n_\mathrm{eff}$,
which reproduces the mean and variance of $S$. The central interval
$\eqref{eq:ui-garwood}$ for $n_\mathrm{eff}$, which need not be an integer, is
multiplied by $s$ and gives an asymmetric interval for $S$.

!!! example "A bin with three weighted events"
    Weights 0.5, 0.5 and 2.0 give $S = 3.0$ and $\sum_i w_i^2 = 4.5$, so the
    Gaussian interval is $3.0 \pm 2.12$. The effective number of entries is
    $n_\mathrm{eff} = 9/4.5 = 2.0$ and the scale $s = 1.5$. The central
    interval for a count of 2 is $[0.71, 4.64]$, and scaling it gives
    $[1.06, 6.96]$, that is $S = 3.0^{+3.96}_{-1.94}$.

!!! warning "Poisson intervals belong to counts"
    A Poisson interval describes the mean of a count. A histogram holds
    counts only if it was filled with unit weights and has not been scaled,
    subtracted or divided since. The content of any other histogram is not
    Poisson-distributed, and a Poisson interval computed from it does not
    describe its uncertainty. The commonest case is the difference of two
    histograms of counts: its contents are integers and look like counts, but
    its variance is the sum of the two counts (Section 5.5.4).

When a simulated template enters a binned likelihood fit, the finite size of
the simulated sample is an uncertainty of the model, not of the data. Barlow
and Beeston [@barlow1993] treat it with one nuisance parameter per template
and bin, constrained by the simulated count; the HistFactory models of the
[Statistical Inference](../hep/statistical-inference.md) chapter use a simplified
form with one parameter per bin.

## Propagation of uncertainties

### Linear propagation

Let $f(x)$ be a function of variables $x$ with covariance matrix $V$. A
first-order Taylor expansion about the estimates gives the covariance of $f$,

$$
V_f \approx J V J^\mathsf{T} , \qquad J_{ij} = \frac{\partial f_i}{\partial x_j} ,
\label{eq:ui-propagation}
$$

and for a single function of uncorrelated variables
$\sigma_f^2 = \sum_i (\partial f / \partial x_i)^2 \sigma_i^2$. The result is
exact for linear functions; for others it holds when the uncertainties are
small compared with the scale over which the derivatives of $f$ change
[@james2006; @cowan1998]. Table 5.2 gives the rules for two variables.

| Operation | Variance of the result | Validity |
|---|---|---|
| $a + b$ | $\sigma_a^2 + \sigma_b^2 + 2\rho\,\sigma_a\sigma_b$ | exact |
| $a - b$ | $\sigma_a^2 + \sigma_b^2 - 2\rho\,\sigma_a\sigma_b$ | exact |
| $c\,a$ | $c^2 \sigma_a^2$ | exact |
| $a\,b$ | $(ab)^2 \left[\dfrac{\sigma_a^2}{a^2} + \dfrac{\sigma_b^2}{b^2} + \dfrac{2\rho\,\sigma_a\sigma_b}{ab}\right]$ | first order |
| $a / b$ | $\left(\dfrac{a}{b}\right)^2 \left[\dfrac{\sigma_a^2}{a^2} + \dfrac{\sigma_b^2}{b^2} - \dfrac{2\rho\,\sigma_a\sigma_b}{ab}\right]$ | first order |

Table: Propagation of uncertainties for two quantities with standard
deviations $\sigma_a$ and $\sigma_b$ and correlation coefficient $\rho$, and a
constant $c$. Variances add for sums and differences alike.

In histogram arithmetic the rules apply bin by bin, with $\rho = 0$ when the
two histograms are filled from independent samples. They combine variances,
which for a count is the count itself and for a weighted bin is
$\sum_i w_i^2$.

### Correlated operands

Histograms filled from overlapping event samples are correlated, and the rules
with $\rho = 0$ then fail. Two cases recur.

*Subtracting a subset.* When $B$ counts the events of $A$ that pass a
selection, $A - B$ counts the events that fail it. It is a count in its own
right, with variance $A - B$, not $A + B$.

*Efficiencies.* The efficiency $\varepsilon = k/N$, with the $k$ selected
events a subset of the $N$, is binomial, with
$\sigma_\varepsilon = \sqrt{\varepsilon(1 - \varepsilon)/N}$. This error
vanishes at $\varepsilon = 0$ and $\varepsilon = 1$, where an interval is
most needed. The central interval of the binomial distribution, due to
Clopper and Pearson [@clopper1934], has guaranteed coverage and stays
meaningful at the boundaries; it is given by $\eqref{eq:ui-clopper-pearson}$
below with $A = k$ and $A + B = N$.

### Asymmetric errors

The propagation rules combine variances. A result quoted as $x^{+a}_{-b}$
carries no variance: $a$ and $b$ are the half-widths of an interval. No rule
for combining asymmetric errors is correct in general, and the common one,
adding upper errors with upper errors and lower with lower in quadrature, has
no derivation. The correct combination depends on the shapes of the
underlying likelihoods, which two numbers do not record [@barlow2003]. In
practice:

1. When the quantities enter a further fit, combine their likelihoods, not
   their errors.
2. For display, propagate variances, $n$ for a count and $\sum_i w_i^2$ for a
   weighted bin, and accept symmetric errors on derived quantities.
3. Where an asymmetric interval matters, construct it for the derived quantity
   itself, from the profile likelihood (Section 5.3.3) or an exact
   construction (Section 5.5.5).
4. If asymmetric errors must be combined, pair them by direction. When the
   result decreases as an operand increases, as it does for a subtrahend or a
   denominator, the lower error of the result takes the upper error of that
   operand.

### The difference of two counts

Comparing two histograms of counts bin by bin, as in the difference panel
under a distribution, poses the question in its simplest form. In one bin let
$A$ and $B$ be independent Poisson counts. Their difference $D = A - B$
follows the Skellam distribution [@skellam1946], with

$$
E[D] = \mu_A - \mu_B , \qquad V[D] = \mu_A + \mu_B .
\label{eq:ui-skellam}
$$

The sum $A + B$ is an unbiased estimate of the variance, so the standard
error of the difference is $\sqrt{A + B}$. This is the rule of Table 5.2 with
$\sigma_A^2 = A$ and $\sigma_B^2 = B$, and it is what ROOT returns for
`h1.Add(h2, -1)` (Section 5.6). $D$ is not a count: it can be negative and its
variance exceeds its mean, so no Poisson interval describes it.

Three error bars for $D$ are in use: the standard error $\sqrt{A + B}$; the
profile-likelihood interval of the example in Section 5.3.3; and the central
Poisson intervals of $A$ and $B$ combined in quadrature, the lower error of $D$
from the lower error of $A$ and the upper error of $B$ and the upper error
the other way round. Table 5.3 lists the three for a range of counts.

| $A$ | $B$ | $\sqrt{A + B}$ | Profile likelihood | Central intervals in quadrature |
|---:|---:|:---:|:---:|:---:|
| 0 | 0 | $\pm 0$ | $\pm 0.50$ | $\pm 1.84$ |
| 1 | 0 | $\pm 1.00$ | $-0.81\,/\,{+1.36}$ | $-2.02\,/\,{+2.30}$ |
| 2 | 1 | $\pm 1.73$ | $-1.76\,/\,{+1.94}$ | $-2.64\,/\,{+2.77}$ |
| 1 | 3 | $\pm 2.00$ | $-2.24\,/\,{+1.95}$ | $-3.03\,/\,{+2.82}$ |
| 5 | 2 | $\pm 2.65$ | $-2.59\,/\,{+2.85}$ | $-3.41\,/\,{+3.62}$ |
| 20 | 12 | $\pm 5.66$ | $-5.62\,/\,{+5.78}$ | $-6.36\,/\,{+6.51}$ |
| 150 | 184 | $\pm 18.28$ | $-18.32\,/\,{+18.26}$ | $-19.04\,/\,{+18.97}$ |

Table: Error bars at 68.27% for the difference $A - B$ of two Poisson counts,
written as the errors below and above $A - B$.
The profile-likelihood interval stays close to $\sqrt{A + B}$; combining the
central intervals in quadrature gives larger errors at every count.

Table 5.4 gives the coverage of each, computed exactly by summing the
probabilities of all pairs $(A, B)$ whose interval contains
$\mu_A - \mu_B$.

| $\mu_A$ | $\mu_B$ | $\sqrt{A + B}$ | Profile likelihood | Central intervals in quadrature |
|---:|---:|:---:|:---:|:---:|
| 1 | 0.5 | 0.46 | 0.68 | 0.92 |
| 2 | 2 | 0.73 | 0.56 | 0.82 |
| 3 | 1 | 0.73 | 0.67 | 0.82 |
| 6 | 2 | 0.70 | 0.68 | 0.80 |
| 12 | 8 | 0.69 | 0.68 | 0.76 |
| 30 | 20 | 0.69 | 0.68 | 0.73 |

Table: Coverage of the three error bars of Table 5.3 for the true difference
$\mu_A - \mu_B$, against the nominal 0.6827.

The tables settle the choice. Combining central intervals in quadrature is
wider than the other two everywhere: by half at $A = 2$, $B = 1$, and still by
4% at 150 against 184 events. Its coverage of 0.73 to 0.92 is the
over-coverage of the central interval compounded by its upper half-width,
which exceeds $\sqrt{n}$. The standard error $\sqrt{A + B}$ reaches the
nominal coverage once $\mu_A + \mu_B$ exceeds a few events and falls short
below that: at $\mu_A = 1$, $\mu_B = 0.5$ both counts are zero in 22% of the
experiments, where the error is zero. The profile-likelihood interval is
closest to nominal on average, with dips such as 0.56 at $\mu_A = \mu_B = 2$
that come from discreteness.

The standard error $\sqrt{A + B}$ is therefore the error bar for a difference
of counts, and the one ROOT computes. The profile-likelihood interval is the
refinement when the counts are a few events and an asymmetric interval is
wanted. Combining Poisson intervals in quadrature has no justification.

When $B$ is a prediction rather than a count, with an uncertainty $\sigma_B$
from the simulated sample size or from systematic sources, the variance of
the difference is $N + \sigma_B^2$ for $N$ observed events. A common
presentation keeps the two apart instead: the data points carry their own
Poisson intervals, and the uncertainty of the prediction is drawn as a band
around zero.

### The ratio of two counts

For the ratio $r = A/B$ of two independent counts, Table 5.2 gives the
first-order error $r\sqrt{1/A + 1/B}$. Unlike the difference, the ratio of two
Poisson means $\rho = \mu_A / \mu_B$ has an exact construction. Given the
total $n = A + B$, the count $A$ follows a binomial distribution whose
parameter depends on $\rho$ alone,

$$
A \mid n \sim \mathrm{Bin}(n, p) , \qquad p = \frac{\rho}{1 + \rho} ,
\label{eq:ui-ratio-binomial}
$$

so the nuisance parameter drops out. The central Clopper–Pearson interval for
$p$,

$$
p_\mathrm{lo} = B^{-1}\!\left(\tfrac{\alpha}{2};\, A,\, n - A + 1\right) , \qquad
p_\mathrm{hi} = B^{-1}\!\left(1 - \tfrac{\alpha}{2};\, A + 1,\, n - A\right) ,
\label{eq:ui-clopper-pearson}
$$

where $B^{-1}(q; a, b)$ is the quantile function of the beta distribution,
maps to an interval for $\rho = p/(1 - p)$. Its coverage is at least
$1 - \alpha$ for every $n$, and therefore unconditionally [@cousins2008].

!!! example "Nine events against three"
    For $A = 9$ and $B = 3$ the ratio is $r = 3$. The first-order error is
    $3\sqrt{1/9 + 1/3} = 2.0$, an interval $[1.0, 5.0]$. The conditional
    construction gives $p \in [0.565, 0.883]$, hence $\rho \in [1.30, 7.53]$,
    that is $r = 3^{+4.53}_{-1.70}$. The first-order interval misses the long
    upper tail that a small denominator produces.

## Histogram uncertainties in ROOT

The ROOT histogram classes derive from `TH1`, and their conventions decide
the error bars of most analyses. Table 5.5 summarises them, as documented in
the `TH1` and `TEfficiency` class references and checked with ROOT 6.40.

| Operation | Error of the result |
|---|---|
| Filling, no sum of squares stored | $\sqrt{\text{content}}$ |
| `Sumw2()`, or `TH1::SetDefaultSumw2()` before the histogram is created | $\sqrt{\sum_i w_i^2}$; called after filling, `Sumw2()` sets $\sum_i w_i^2$ to the content |
| `SetBinErrorOption(TH1::kPoisson)` | `GetBinErrorLow` and `GetBinErrorUp` return the central 68.27% interval; `GetBinError` still returns $\sqrt{n}$ |
| `Add(h, c)` | sums of squares added with weight $c^2$; the sum of squares is created when `h` has one or $c \ne 1$ |
| `Scale(c)` | sum of squares created unless the option `"nosw2"` is given; errors multiplied by $\lvert c \rvert$ |
| `Multiply(h)`, `Divide(h)` | relative errors added in quadrature, if the sum of squares is stored |
| `Divide(h1, h2, 1, 1, "B")` | binomial error $\sqrt{\varepsilon(1-\varepsilon)/N}$, for unweighted histograms |
| `TEfficiency` | Clopper–Pearson interval at 68.27% by default |
| `GetEffectiveEntries()` | $\left(\sum_i w_i\right)^2 / \sum_i w_i^2$ over the histogram |

Table: Uncertainty conventions of the ROOT histogram classes. A difference
of two histograms of counts, `h1.Add(h2, -1)`, stores a sum of squares and
gets the error $\sqrt{A + B}$ of Section 5.5.4.

!!! warning "Store the sum of squares before any arithmetic"
    Without a stored sum of squares, `Multiply` and `Divide` set the error of
    the result to the square root of its own content: nine events divided by
    three gives $3 \pm 1.73$ instead of $3 \pm 2.00$. Call
    `TH1::SetDefaultSumw2()` at the start of a program, or `Sumw2()` on each
    histogram before it is filled; called after filling, `Sumw2()` cannot
    recover the weights.

!!! remark "The Poisson option is decided for the whole histogram"
    `GetBinErrorLow` and `GetBinErrorUp` return the Poisson interval only
    while the histogram as a whole is unweighted, that is while its total sum
    of weights equals its total sum of squared weights. Otherwise every bin
    falls back to $\sqrt{\sum_i w_i^2}$, including bins whose weights are all
    one. A difference of two histograms of counts, or a copy scaled by a
    factor other than one, is weighted in this sense, so its errors are
    symmetric even with `kPoisson` set.

!!! recipe "Data, prediction and their difference in PyROOT"
    ```python
    import ROOT

    ROOT.TH1.SetDefaultSumw2(True)  # every histogram below stores the sum of w^2

    data = ROOT.TH1D("data", "", 20, 0.0, 200.0)
    prediction = ROOT.TH1D("prediction", "", 20, 0.0, 200.0)
    # ... fill data with unit weights and prediction with event weights ...

    data.SetBinErrorOption(ROOT.TH1.kPoisson)  # central intervals on the points

    difference = data.Clone("difference")
    difference.Add(prediction, -1.0)  # error: sqrt(n + sum of w^2), symmetric

    ratio = data.Clone("ratio")
    ratio.Divide(prediction)  # relative errors of both added in quadrature
    ```

!!! recipe "Poisson, difference and ratio intervals with SciPy"
    ```python
    import numpy as np
    from scipy import stats

    CL = 0.682689492137086  # erf(1/sqrt(2)), the content of one sigma


    def poisson_interval(n, cl=CL):
        """Central (Garwood) interval for the mean of a Poisson count n."""
        n = np.asarray(n, dtype=float)
        alpha = 1.0 - cl
        lo = np.where(n > 0, 0.5 * stats.chi2.ppf(alpha / 2, 2 * n), 0.0)
        hi = 0.5 * stats.chi2.ppf(1 - alpha / 2, 2 * n + 2)
        return lo, hi


    def difference_error(a, b):
        """Standard error of a - b for independent Poisson counts a and b."""
        return np.sqrt(np.asarray(a, dtype=float) + b)


    def ratio_interval(a, b, cl=CL):
        """Interval for mu_a / mu_b from the binomial distribution of a given a + b."""
        alpha = 1.0 - cl
        n = a + b
        p_lo = stats.beta.ppf(alpha / 2, a, n - a + 1) if a > 0 else 0.0
        p_hi = stats.beta.ppf(1 - alpha / 2, a + 1, n - a) if b > 0 else 1.0
        r_hi = p_hi / (1 - p_hi) if p_hi < 1 else np.inf
        return p_lo / (1 - p_lo), r_hi


    poisson_interval([0, 1, 5])  # lower [0, 0.173, 2.84], upper [1.84, 3.30, 8.38]
    ratio_interval(9, 3)         # (1.30, 7.53)
    ```

!!! summary "Key points"
    - A confidence interval is a procedure, judged by its coverage. The
      interval $\hat\theta \pm \hat\sigma$ has 68.27% coverage only for a
      Gaussian estimator.
    - For a count, $n \pm \sqrt{n}$ fails at small $n$. The central (Garwood)
      interval guarantees its coverage and is the usual error bar for data;
      the likelihood-ratio interval is correct on average but not at every
      mean.
    - The profile likelihood ratio gives an interval for any parameter, with
      the nuisance parameters fitted at each value. MINOS computes it; HESSE
      gives its parabolic approximation.
    - The variance of a weighted bin is $\sum_i w_i^2$, and
      $n_\mathrm{eff} = (\sum_i w_i)^2 / \sum_i w_i^2$ measures its
      statistical power. Poisson intervals apply to counts only.
    - Variances add; interval half-widths do not. The difference of two counts
      has the error $\sqrt{A + B}$; the ratio has an exact interval from the
      binomial distribution.
    - In ROOT, store the sum of squares before any arithmetic. The Poisson
      error option applies only to unweighted histograms.

## Further reading

Particle Data Group, *Statistics*
:   <https://pdg.lbl.gov/2024/reviews/rpp2024-rev-statistics.pdf>. The
    review [@pdg2024] covers estimation, confidence intervals and limits in a
    few pages. Its Section 40.4.2.3 gives the $\chi^2$ quantile formulas of
    the central Poisson interval and the corresponding binomial interval.

G. Cowan, *Statistical Data Analysis*
:   An introduction for physicists [@cowan1998]. Its chapters on parameter
    estimation and confidence intervals develop this chapter's first three
    sections in more detail.

F. James, *Statistical Methods in Experimental Physics*
:   The standard reference text [@james2006], with full treatments of
    interval construction, error propagation and the likelihood.

R. Barlow, *Asymmetric errors*
:   A short note [@barlow2003] on why asymmetric errors cannot be combined by
    a general rule, with approximations that do better than adding them in
    quadrature.

ROOT `TH1` class reference
:   <https://root.cern/doc/master/classTH1.html>. The sections on associated
    errors and on operations between histograms give the conventions of
    Table 5.5.
