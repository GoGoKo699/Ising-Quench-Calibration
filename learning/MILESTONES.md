# Calibration limits for Ising quenches

The first 12 steps build the model. Before moving to the proof, answer the question in step 12. **Which modes are hardest to flip?** The remaining 18 steps work through the argument and its physical implications.

## Background

Start with the [source guide](BRIDGE.md) and [model](../science/model.md).

1. **What is calibrated?** Separate the commanded field from the unknown common shift.
2. **Which information is supplied?** Fix one waveform for every offset and momentum.
3. **What is prepared?** Read the ground state at the actual initial field.
4. **Which modes evolve together?** Identify each pair of opposite momenta as a two-level sector.
5. **How large is its avoided crossing?** Compute the gap from the two Pauli coefficients.
6. **Which outcome counts as excitation?** Project onto the actual endpoint excited eigenstate.
7. **Why the factor of two?** Count both quasiparticles in each excited pair.
8. **When are defects domain walls?** Check whether the actual endpoint field vanishes.
9. **What does the thermodynamic limit fix?** Use a continuous momentum density before increasing time.
10. **Which uncertainty is worst?** Take the supremum after integrating all modes at one offset.
11. **Where can the critical point move?** Translate the width into a commanded-field interval.
12. **Which modes are hardest to flip?** Relate the transverse matrix element to small positive momentum.

## From the model to the result

Use the [proof](../science/result.md) and [finite examples](../verification/README.md).

13. **Why is survival a cost?** Compare the initial ground and final excited vectors with the same pole.
14. **What limits one mode?** Bound transverse evolution after removing the longitudinal field.
15. **How can an integrable command be split?** Control the error of a diagonal phase followed by a short transverse rotation.
16. **Which polynomial coefficient matters?** Recover the no-flip path by setting the offset phase variable to zero.
17. **Why average logarithms?** Apply the circular mean bound to the survival amplitude.
18. **How does phase become offset?** Include both the period Jacobian and the square converting amplitude to probability.
19. **Why take compact intervals first?** Pass to arbitrary commands by positivity and Fatou’s lemma.
20. **Where does the Gaussian enter?** Convert the integrated logarithmic constraint to an arithmetic mean bound.
21. **Which momenta supply the sharp lower bound?** Scale momentum by the square root of width over time.
22. **How wide is the linear segment?** Cover the unknown crossings with extra room at both ends.
23. **What fixes the ramp speed?** Integrate reciprocal speed to enforce the exact duration.
24. **How do amplitudes change?** Differentiate the instantaneous eigenbasis and separate the dynamical phases.
25. **Why is variation controlled?** Count critical points of the coupling divided by the energy gap.
26. **What makes the tails integrable?** Square the amplitude estimate for momenta larger than the crossover scale.
27. **What happens to a fixed scaled mode?** Center and rescale time on its linear crossing.
28. **Why can the outer phases be discarded?** Bound changes of eigenstate amplitudes by the total angle outside a compact time interval.
29. **What sets the multiplier?** Insert the two Pauli coefficients in the full-line crossing formula and integrate.
30. **How much precision is necessary?** Compare the calibrated floor and the offset-limited optimum at fixed duration.

## Applying the final milestone to [a noisy sweep with an uncertain crossing](../science/noisy-sweep.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (Cambridge, 2018) for the relation between channels, measurement effects and outcome probabilities. Follow a low-momentum trajectory backwards and check why the same offset prior works for every command. Compare your calculation with the [finite check](../verification/check_noisy_sweep.py).
