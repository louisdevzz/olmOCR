# OCR Result: congthuctinh.pdf


## Page 1


---
primary_language: en
is_rotation_valid: True
rotation_correction: 0
is_table: False
is_diagram: False
---
2.1. Canonical ensemble

Martyna, Tuckerman and Klein (MTK), following Nosé [3] and Hoover [4], employed a chain of Nosé–Hoover thermostats to drive a dynamical system to generate canonically distributed positions \( \mathbf{r}_i \), and momenta \( \mathbf{p}_i \). The equations of motion MTK proposed are as follows [6]:

\[
\dot{\mathbf{r}}_i = \frac{\mathbf{p}_i}{m_i},
\]
\[
\dot{\mathbf{p}}_i = \mathbf{F}_i - \mathbf{p}_i \frac{p_{\xi_i}}{Q_i},
\]
\[
\dot{\xi}_i = \frac{p_{\xi_i}}{Q_i},
\]
\[
\dot{p}_{\xi_1} = \left[ \sum_{i=1}^N \frac{\mathbf{p}_i^2}{m_i} -


## Page 2


---
primary_language: en
is_rotation_valid: True
rotation_correction: 0
is_table: False
is_diagram: False
---
2.2. Isothermal–isobaric ensemble (isotropic cell fluctuations)

In order to produce the isothermal–isobaric ensemble, the volume \( V \) of the simulation cell must be permitted to undergo only isotropic fluctuations. Following Anderson [2] and Hoover [4], the equations of motion are [7]:

\[
\dot{\mathbf{r}}_i = \frac{\mathbf{p}_i}{m_i} + \frac{p_e}{W} \mathbf{r}_i,
\]
\[
\dot{\mathbf{p}}_i = \mathbf{F}_i - \left(1 + \frac{d}{N_t}\right) \frac{p_e}{W} \mathbf{p}_i - \frac{p_e}{Q} \mathbf{p}_s,
\]
\[
\dot{V} = \frac{dV p_e}{W},
\]
\[
\dot{p}_e = dV (P_{int} - P_{ext}) + \


## Page 3


---
primary_language: en
is_rotation_valid: True
rotation_correction: 0
is_table: False
is_diagram: False
---
2.3. Isothermal–isobaric ensemble (full cell fluctuations)

If full fluctuations of the simulation cell size and shape are permitted then, following Parrinello and Rahman [5], the isothermal–isobaric (NPT) ensemble with partition function

\[
\Delta \propto \int d\vec{h} \exp\left[-\beta P_{\text{ext}} \det[\vec{h}] Q(\vec{h}) \det[\vec{h}]^{1-d}\right]
\]

is generated (to within a constant) by the following equations of motion [7]:

\[
\dot{\mathbf{r}}_i = \frac{\mathbf{p}_i}{m_i} + \frac{\vec{p}_g}{W_g} \mathbf{r}_i,
\]
\[
\dot{\mathbf{p}}_i = \mathbf{F}_i - \frac{\vec{p}_g}{W_g} \mathbf{p}_i - \left( \frac{1


## Page 4


---
primary_language: en
is_rotation_valid: True
rotation_correction: 0
is_table: False
is_diagram: False
---
equation (14)). If the pressure tensor is asymmetric (\( P_{\alpha \beta} \neq P_{\beta \alpha} \)) at a given instant of time, then there will be a net torque acting on the cell that will cause it to rotate. Cell rotations can be eliminated by using the symmetrized tensor \( \bar{P}_{\alpha \beta} = (P_{\alpha \beta} + P_{\beta \alpha})/2 \) in the equations of motion and setting the initial total angular momentum of the cell to zero (\( \vec{p}_g = \vec{p}_g^{\; i} \)).[7]. This approach is formally implemented by constraining \( \vec{g} = \vec{g}^{\; i} \), where \( \vec{p}_g = W \vec{g} \).

2.5. Choice of mass for the extended variables

It is generally useful to thermostat the particles and the barostats independently using Nosé–Hoover chains. It has been