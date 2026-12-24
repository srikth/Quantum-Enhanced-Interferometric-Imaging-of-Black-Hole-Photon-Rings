# Quantum-Enhanced Interferometric Imaging of Black Hole Photon Rings

### Black Hole Astrophysics | Quantum Optics | Interferometry | Computational Physics

## Overview

Black holes are among the most extreme objects predicted by general relativity. Their strong gravitational fields produce characteristic photon-ring structures formed by light travelling along highly curved trajectories around the black hole.

Imaging these structures requires exceptionally high angular resolution and sensitivity. Very Long Baseline Interferometry (VLBI) provides a framework for combining observations from widely separated radio telescopes to investigate compact astronomical sources.

This project presents a numerical investigation of **quantum-enhanced interferometric imaging of black-hole photon rings**. It explores the relationship between photon-ring visibility signatures, interferometric baseline measurements, measurement noise, and the estimation of angular ring diameter.

A simulated quantum-noise-reduction bound is compared against a conventional heterodyne receiver model to investigate potential improvements in diameter estimation.

## Scientific Objectives

- Investigate photon-ring visibility signatures in interferometric observations.
- Model noisy visibility measurements across different interferometric baselines.
- Examine oscillatory visibility structures associated with photon-ring imaging.
- Explore quantum-noise-reduction limits in interferometric measurements.
- Compare conventional heterodyne receiver performance with a quantum-noise-reduction bound.
- Evaluate the statistical distribution of estimated photon-ring diameters.
- Investigate the potential relevance of quantum measurement techniques to black-hole imaging.

## Theoretical Framework

### 1. Black Hole Photon Rings

Strong gravitational lensing around a black hole produces a sequence of increasingly higher-order photon-ring structures.

These structures contain information about the spacetime geometry and the gravitational environment surrounding the black hole.

Their angular dimensions and visibility signatures provide useful quantities for interferometric modelling.

### 2. Interferometric Visibility

Interferometric measurements are represented through complex visibility, which describes the spatial-frequency structure of the observed astronomical brightness distribution.

The visibility amplitude is examined as a function of baseline measured in units of Gλ.

Oscillatory visibility behaviour is investigated as a characteristic signature of compact ring-like emission structures.

### 3. Photon-Ring Visibility Modelling

A theoretical oscillatory model is compared against simulated noisy visibility measurements.

The objective is to examine how photon-ring-related structures appear in interferometric visibility data and how measurement noise affects their interpretation.

### 4. Quantum-Enhanced Measurement Framework

The project investigates a quantum-noise-reduction bound as a theoretical comparison with a conventional heterodyne receiver.

This provides a framework for examining how reduced measurement uncertainty could influence the precision of astronomical parameter estimation.

### 5. Photon-Ring Diameter Estimation

The angular diameter of the simulated photon ring is estimated through repeated numerical trials.

A total of 500 trials are used to examine the distribution of fitted diameter measurements under two receiver assumptions:

- Conventional heterodyne receiver.
- Quantum-noise-reduction bound.

The resulting distributions provide a statistical comparison of measurement uncertainty.

## Simulation Parameters

| Parameter | Configuration |
|---|---|
| Interferometric baseline | 20–40 Gλ |
| Visibility observable | Visibility amplitude, \|V\| |
| Statistical trials | 500 |
| Estimated parameter | Angular photon-ring diameter |
| Diameter unit | Microarcseconds (μas) |
| Receiver comparison | Heterodyne vs quantum-noise-reduction bound |
| Model | Oscillatory photon-ring visibility |

## Results and Analysis

The simulation produces two primary visualizations.

### 1. Photon-Ring Visibility

The first visualization compares simulated noisy visibility measurements with an oscillatory theoretical model.

The visibility amplitude exhibits repeated oscillatory features across the sampled baseline range.

These features illustrate how ring-like emission structures can produce characteristic signatures in interferometric measurements.

### 2. Quantum-Enhanced Diameter Estimation

The second visualization compares the fitted angular diameter distributions across 500 simulated trials.

The results show:

- Both receiver distributions are centred near 42 μas.
- The conventional heterodyne receiver exhibits a broader distribution.
- The quantum-noise-reduction bound produces a more concentrated distribution.
- The narrower distribution illustrates the potential for improved parameter-estimation precision under the assumed noise model.

### Scientific Interpretation

The simulations investigate the potential relationship between quantum measurement noise and the precision of black-hole photon-ring parameter estimation.

They provide a computational framework for studying how measurement sensitivity could influence the reconstruction of compact astronomical structures.

## Technologies and Concepts

- Python
- NumPy
- SciPy
- Matplotlib
- Computational Astrophysics
- Black Hole Physics
- General Relativity
- Fourier Interferometry
- Quantum Measurement Theory
- Statistical Parameter Estimation

## Astrophysical Relevance

The concepts investigated are relevant to:

- Black-hole shadow and photon-ring studies.
- Very Long Baseline Interferometry (VLBI).
- Event Horizon Telescope-related imaging research.
- High-resolution radio astronomy.
- Quantum-enhanced astronomical measurement concepts.
- Precision estimation of compact-object parameters.

## Limitations

This project is a numerical investigation based on simulated interferometric measurements and an idealized quantum-noise-reduction bound.

The results should not be interpreted as experimental evidence of quantum-enhanced astronomical observations.

The assumed receiver models, noise characteristics, and visibility model define the scope of the comparison. Further work involving realistic telescope response, atmospheric and instrumental effects, and experimentally realizable quantum measurement systems would be necessary to assess practical implementation.

## Conclusion

This project explores the intersection of black-hole astrophysics, interferometric imaging, and quantum measurement theory.

By modelling photon-ring visibility signatures and comparing statistical diameter-estimation distributions, it investigates the potential role of quantum-noise reduction in precision astronomical measurements.

The work provides a computational perspective on emerging approaches to high-resolution black-hole imaging.

---

**Author:** Srikanth Shanmugam

**Research Interests:** Theoretical Astrophysics, Black Hole Physics, Computational Physics, Astronomy, and Quantum Measurement Theory.
