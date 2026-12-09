---
title: Z-pole physics with a polarised beam
summary: The Z couplings, the asymmetries that measure them, and what a polarised electron beam adds, written in the conventions of the SLD analyses.
references:
  schael2006zpole: "S. Schael et al. (ALEPH, DELPHI, L3, OPAL and SLD Collaborations, LEP Electroweak Working Group, SLD Electroweak and Heavy Flavour Groups), *Precision electroweak measurements on the Z resonance*, Phys. Rept. **427** (2006) 257, [arXiv:hep-ex/0509008](https://arxiv.org/abs/hep-ex/0509008)."
  erler2024pdg: "J. Erler and A. Freitas, *Electroweak model and constraints on new physics*, in S. Navas et al. (Particle Data Group), Phys. Rev. D **110** (2024) 030001, [doi:10.1103/PhysRevD.110.030001](https://doi.org/10.1103/PhysRevD.110.030001)."
  abe2000alr: "K. Abe et al. (SLD Collaboration), *High-precision measurement of the left-right Z boson cross-section asymmetry*, Phys. Rev. Lett. **84** (2000) 5945, [arXiv:hep-ex/0004026](https://arxiv.org/abs/hep-ex/0004026)."
  abe2001lepton: "K. Abe et al. (SLD Collaboration), *Improved direct measurement of leptonic coupling asymmetries with polarized Z bosons*, Phys. Rev. Lett. **86** (2001) 1162, [arXiv:hep-ex/0010015](https://arxiv.org/abs/hep-ex/0010015)."
  abe2005rbrc: "K. Abe et al. (SLD Collaboration), *Measurement of the branching ratios of the Z⁰ into heavy quarks*, Phys. Rev. D **71** (2005) 112004, [arXiv:hep-ex/0503005](https://arxiv.org/abs/hep-ex/0503005)."
  abe2005abac: "K. Abe et al. (SLD Collaboration), *Direct measurements of $A_b$ and $A_c$ using vertex and kaon charge tags at the SLAC Detector*, Phys. Rev. Lett. **94** (2005) 091801, [arXiv:hep-ex/0410042](https://arxiv.org/abs/hep-ex/0410042)."
---

At a centre-of-mass energy near 91.2 GeV, electron–positron annihilation is dominated by
the production of a real Z boson, which decays to a fermion–antifermion pair. How often
the Z decays to each fermion and in which direction the fermion goes are fixed by the Z's
couplings, and the ratio of the couplings, which sets the angular distribution and the
asymmetries, depends on one parameter of the electroweak theory, the effective weak mixing
angle. SLD measured that angle, and the asymmetry parameters of the leptons and heavy
quarks, with an electron beam whose helicity it chose at random for every bunch.
This section sets out the quantities and their relations. The measurements themselves
are in the [last section of this chapter](measurements.md).

## The Z and its couplings

Figure 4.4 shows the annihilation. At the pole the photon contributes little, through
pure photon exchange and its interference with the Z, and initial-state radiation lowers
the effective collision energy. The analyses correct for all three. The Z couples to a
fermion f through an effective vector and axial-vector coupling [@schael2006zpole],

$$
g_{Vf} = \sqrt{\rho_f}\,\left(T_3^f - 2Q_f\sin^2\theta_{\mathrm{eff}}^f\right),\qquad
g_{Af} = \sqrt{\rho_f}\,T_3^f,
\label{eq:sld-couplings}
$$

where $T_3^f$ is the third component of weak isospin, $Q_f$ the electric charge,
$\sin^2\theta_{\mathrm{eff}}^f$ the effective mixing angle of that fermion and
$\rho_f \approx 1$ the effective normalisation of the coupling, which absorbs radiative
corrections to its overall strength. The asymmetries below depend only on the ratio of
the two couplings, through the **asymmetry parameter**

$$
\mathcal{A}_f = \frac{2\,g_{Vf}\,g_{Af}}{g_{Vf}^2 + g_{Af}^2}
= \frac{2\,g_{Vf}/g_{Af}}{1 + (g_{Vf}/g_{Af})^2},\qquad
\frac{g_{Vf}}{g_{Af}} = 1 - 4|Q_f|\sin^2\theta_{\mathrm{eff}}^f.
\label{eq:sld-af}
$$

For charged leptons, $|Q| = 1$ and $\sin^2\theta_{\mathrm{eff}}^{\mathrm{lept}} \approx
0.23$, so $g_V/g_A$ is small and $\mathcal{A}_\ell \approx 0.15$ changes about eight
times faster than the mixing angle [@schael2006zpole]:

$$
\mathcal{A}_e = \frac{2\,(1 - 4\sin^2\theta_{\mathrm{eff}}^{\mathrm{lept}})}
{1 + (1 - 4\sin^2\theta_{\mathrm{eff}}^{\mathrm{lept}})^2},\qquad
\delta\mathcal{A}_e \approx -8\,\delta\sin^2\theta_{\mathrm{eff}}^{\mathrm{lept}}.
\label{eq:sld-ae}
$$

For the b quark, with $|Q| = 1/3$, the same mixing angle gives $\mathcal{A}_b \approx
0.935$, close to its maximum and almost insensitive to the angle [@schael2006zpole].

![Annihilation at the Z pole. (a) Electron–positron annihilation through a photon or a Z into a fermion–antifermion pair. (b) A hadronic Z decay with a gluon radiated by the quark, the origin of three-jet events.](../figures/sld-feynman-z.svg)

## Asymmetries with a polarised beam

At the Z pole the electron mass is negligible, and the vector and axial-vector couplings
conserve helicity: a left-handed electron annihilates only with a right-handed positron,
and a right-handed electron only with a left-handed one [@schael2006zpole]. The two spins
add along the beam, so the Z is made with spin projection $J_z = \pm 1$ on the electron
direction, never 0. The Z couples to the left- and right-handed states of a fermion with

$$
\begin{aligned}
g_{Lf} &= \tfrac{1}{2}\left(g_{Vf} + g_{Af}\right),\qquad
g_{Rf} = \tfrac{1}{2}\left(g_{Vf} - g_{Af}\right),\\
\mathcal{A}_f &= \frac{g_{Lf}^2 - g_{Rf}^2}{g_{Lf}^2 + g_{Rf}^2},
\end{aligned}
\label{eq:sld-glr}
$$

the second line being equation $\eqref{eq:sld-af}$ written in these couplings. For the
electron, with $\rho_e = 1$, $g_{Le} = -\tfrac{1}{2} + \sin^2\theta_{\mathrm{eff}}^{\mathrm{lept}} \approx -0.27$
and $g_{Re} = \sin^2\theta_{\mathrm{eff}}^{\mathrm{lept}} \approx 0.23$. The Z therefore
couples more strongly to left-handed electrons, and $\mathcal{A}_e \approx 0.15$ measures
by how much: a fully left-handed beam makes Z bosons $(1 + \mathcal{A}_e)/(1 - \mathcal{A}_e)
\approx 1.35$ times as often as a fully right-handed one.

An electron beam of longitudinal polarisation $P_e$ (equation $\eqref{eq:sld-pe}$) holds a
fraction $(1 - P_e)/2$ of left-handed electrons, which make Z bosons with $J_z = -1$ at a
rate proportional to $(1 - P_e)(1 + \mathcal{A}_e)$, and a fraction $(1 + P_e)/2$ of
right-handed ones, which make $J_z = +1$ at a rate proportional to
$(1 + P_e)(1 - \mathcal{A}_e)$. The positron beam is unpolarised. The total rate is
proportional to the sum, $2(1 - P_e\mathcal{A}_e)$.

!!! definition "Net helicity of the Z"
    The asymmetry of the cross sections $\sigma_-$ and $\sigma_+$ for producing a Z with
    spin projection $J_z = -1$ and $J_z = +1$ on the electron beam direction,

    $$
    \hat{\mathcal{A}} = \frac{\sigma_- - \sigma_+}{\sigma_- + \sigma_+}.
    \label{eq:sld-zhelicity-def}
    $$

    The Z is produced at rest, so its helicity is defined with respect to the electron
    beam.

With the production rates above, a beam of polarisation $P_e$ gives

$$
\begin{aligned}
\hat{\mathcal{A}}(P_e)
&= \frac{(1 - P_e)(1 + \mathcal{A}_e) - (1 + P_e)(1 - \mathcal{A}_e)}
{(1 - P_e)(1 + \mathcal{A}_e) + (1 + P_e)(1 - \mathcal{A}_e)}\\
&= \frac{\mathcal{A}_e - P_e}{1 - \mathcal{A}_e P_e}.
\end{aligned}
\label{eq:sld-zhelicity}
$$

The sign convention, positive for an excess of $J_z = -1$, follows $\mathcal{A}_e$ and
$A_{LR}$ and is opposite to that of $P_e$. An unpolarised beam still makes polarised Z bosons, with $\hat{\mathcal{A}}(0) =
\mathcal{A}_e \approx 0.15$, from the coupling asymmetry alone. At $|P_e| = 0.75$ the
left-handed beam gives $\hat{\mathcal{A}} \approx 0.81$, so that 90% of its Z bosons have
$J_z = -1$, and the right-handed beam gives $\hat{\mathcal{A}} \approx -0.68$. The
Born-level angular distribution of $e^+e^- \to Z \to f\bar f$ is then [@schael2006zpole]

$$
\begin{aligned}
\frac{\mathrm{d}\sigma_f}{\mathrm{d}\cos\theta}
&= \frac{3}{8}\,\sigma_f
\left[(1 - P_e\mathcal{A}_e)(1 + \cos^2\theta) + 2(\mathcal{A}_e - P_e)\,\mathcal{A}_f\cos\theta\right]\\
&= \frac{3}{8}\,\sigma_f\,(1 - P_e\mathcal{A}_e)
\left[1 + \cos^2\theta + 2\hat{\mathcal{A}}(P_e)\,\mathcal{A}_f\cos\theta\right],
\end{aligned}
\label{eq:sld-dsigma}
$$

with $\sigma_f$ the total cross section for unpolarised beams and $\theta$ the angle of the
outgoing fermion to the electron beam. The beam polarisation enters only through the rate
and the net helicity of the Z, and the final-state fermion analyses that helicity through
$\mathcal{A}_f$. A fermion with $\mathcal{A}_f > 0$ is mostly left-handed, so angular-momentum
conservation sends it along the electron direction when the Z has $J_z = -1$. Two
asymmetries follow.

!!! definition "Left-right asymmetry"
    The asymmetry of the cross sections for left- and right-handed electron beams,
    normalised by the luminosity-weighted magnitude of the beam polarisation. SLD
    measures it by counting Z decays produced with each helicity:

    $$
    A_{LR} = \frac{1}{\langle |P_e|\rangle}\,\frac{N_L - N_R}{N_L + N_R}.
    \label{eq:sld-alr}
    $$

Integrating equation $\eqref{eq:sld-dsigma}$ over the angle leaves only the first term, so
the left-right asymmetry measures $\mathcal{A}_e$ alone, whatever the final state.
After a correction of about 2% of its value for initial-state radiation and photon–Z
interference, the asymmetry at the pole equals it [@schael2006zpole]:
$A_{LR}^0 = \mathcal{A}_e$. The second term is a forward–backward asymmetry,
$\tfrac{3}{4}\hat{\mathcal{A}}\mathcal{A}_f$ for a beam of polarisation $P_e$. Without
polarisation $\hat{\mathcal{A}} = \mathcal{A}_e$, and it gives $A_{FB}^{0,f} = \tfrac{3}{4}\mathcal{A}_e\mathcal{A}_f$, which mixes
the couplings of the initial and the final state. With polarisation, the left-right
forward–backward asymmetry, or polarised forward–backward asymmetry, formed from the
forward ($\cos\theta > 0$) and backward cross sections $\sigma_F$ and $\sigma_B$ with left-
and right-handed beams, isolates the final state [@schael2006zpole; @abe2001lepton]:

$$
\tilde A_{FB}^{f} = \frac{(\sigma_F - \sigma_B)_L - (\sigma_F - \sigma_B)_R}
{(\sigma_F + \sigma_B)_L + (\sigma_F + \sigma_B)_R} = \frac{3}{4}\,|P_e|\,\mathcal{A}_f.
\label{eq:sld-alrfb}
$$

!!! remark "What polarisation buys"
    The left-right asymmetry needs neither the luminosity nor the detector acceptance,
    only the beam polarisation, and no QCD correction [@abe2000alr; @schael2006zpole].
    In principle any final state except electron–positron pairs, whose asymmetry the
    t-channel photon exchange dilutes, would serve. The SLD measurement counted hadronic
    Z decays, and its selection removed almost all τ and μ pairs
    [@abe2000alr; @schael2006zpole]. For the final-state couplings, the polarised
    forward–backward asymmetry of equation $\eqref{eq:sld-alrfb}$ is larger than the
    unpolarised one by $|P_e|/\mathcal{A}_e$; at $|P_e| = 0.75$ a polarised sample has the statistical power
    of an unpolarised sample $(0.75/0.15)^2 = 25$ times larger [@abe2001lepton].

## Heavy quarks and leptons

The partial widths of the Z to heavy quarks are measured as fractions of the hadronic
width [@schael2006zpole],

$$
R_b^0 = \frac{\Gamma_{b\bar b}}{\Gamma_{\mathrm{had}}},\qquad
R_c^0 = \frac{\Gamma_{c\bar c}}{\Gamma_{\mathrm{had}}},
\label{eq:sld-rq}
$$

and their asymmetry parameters $\mathcal{A}_b$ and $\mathcal{A}_c$ through equation
$\eqref{eq:sld-alrfb}$ applied to tagged b and c events. Both measurements lean on the
vertex detector: b and c hadrons decay at vertices displaced from the primary one, and the
tags are built from the tracks and the mass of those secondary vertices
[@abe2005rbrc; @abe2005abac].

For the leptons, every lepton-pair final state measures $\mathcal{A}_e$ through the
left-right asymmetry and its own $\mathcal{A}_\ell$ through equation
$\eqref{eq:sld-alrfb}$, in an event-by-event likelihood fit [@abe2001lepton]. In electron
pairs the final-state asymmetry is $\mathcal{A}_e$ itself, and Bhabha scattering, in which
the photon is exchanged in the t-channel as well (Figure 4.5), adds terms that the fit
includes. The Bhabha rate at small angles is large and calculable, which
is why the luminosity monitors count small-angle Bhabha events. The τ is the one lepton
that decays inside the detector, through a W, and the spin of a τ shapes the momentum of
its decay products (Figure 4.6). The high beam polarisation makes the τ polarisation
large and dependent on the polar angle, so the τ selection, through its cut on the event
mass, changes the polar-angle dependence of the efficiency. This shifts the
fitted $\mathcal{A}_\tau$ by about $+0.018$, which the analysis subtracts. The left-right
efficiencies, and with them $\mathcal{A}_e$ from τ pairs, are not affected
[@abe2001lepton].

![Bhabha scattering, $e^+e^- \to e^+e^-$: (a) annihilation and (b) photon exchange in the t-channel, which dominates at small angles.](../figures/sld-feynman-bhabha.svg)

![The decay $\tau^- \to \nu_\tau\pi^-$ through a virtual W. The pion direction in the τ rest frame, and hence its energy in the laboratory, depends on the τ polarisation, which makes the τ its own polarimeter.](../figures/sld-feynman-tau.svg)

!!! summary "Key points"
    - The asymmetries depend on the ratio of the Z couplings through $\mathcal{A}_f$, and
      that ratio depends only on the effective mixing angle.
    - Helicity is conserved at the Z vertex, and the Z couples more strongly to
      left-handed electrons. Its net helicity, $\mathcal{A}_e \approx 0.15$ for an
      unpolarised beam, is about $0.81$ or $-0.68$ at $|P_e| = 0.75$, and it sets the
      asymmetry between forward and backward fermions in every final state.
    - With a polarised electron beam the left-right asymmetry measures $\mathcal{A}_e$
      from the helicity counts and the beam polarisation alone, and it changes eight times
      faster than the mixing angle.
    - The left-right forward–backward asymmetry measures each final state's
      $\mathcal{A}_f$ directly, with the statistics of a 25 times larger unpolarised
      sample at 75% polarisation.
    - $R_b$, $R_c$, $\mathcal{A}_b$ and $\mathcal{A}_c$ rest on vertex tagging.

## Further reading

The joint LEP and SLD report [@schael2006zpole] derives every relation above and gives
the corrections that turn measured asymmetries into pole quantities. The electroweak
review of the Particle Data Group [@erler2024pdg] uses the opposite sign of $P_e$; the
relations here follow the SLD convention.
