
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import j0

rng = np.random.default_rng(3)
UAS = np.pi / 180 / 3600 / 1e6
H, KB, NU = 6.62607015e-34, 1.380649e-23, 345e9
T_SYS = 100.0                    # assumed system noise temperature (K)
SIGMA_REF = 0.003                # assumed visibility noise at T_SYS
D_TRUE, W_TRUE, F_RING = 42.0, 2.0, 0.10     # micro-arcsec, micro-arcsec, fraction


def gaussian(u, fwhm_uas):
    return np.exp(-(np.pi * fwhm_uas * UAS * u)**2 / (4 * np.log(2)))


def ring(u, diameter, width):
    return j0(np.pi * diameter * UAS * u) * gaussian(u, width)


def visibility(u):
    return F_RING * ring(u, D_TRUE, W_TRUE) + (1 - F_RING) * gaussian(u, 30.0)


def make_templates(u):
    d = np.linspace(38, 46, 801)
    w = np.linspace(0.5, 4, 36)
    t = np.array([[ring(u, di, wi) for wi in w] for di in d])
    return d, t


def fit_diameter(data, d, t):
    """Least squares over diameter and width; ring flux solved analytically."""
    score = (t @ data)**2 / (t**2).sum(axis=2)
    return d[np.unravel_index(np.argmax(score), score.shape)[0]]


def main():
    u = np.linspace(20e9, 40e9, 120)
    d, t = make_templates(u)
    t_q = H * NU / KB
    cases = {"Heterodyne receiver": T_SYS,
             "Quantum noise removed (bound)": T_SYS - t_q}
    print(f"Quantum noise temperature at 345 GHz: {t_q:.1f} K of {T_SYS:.0f} K\n")

    results = {}
    for name, temp in cases.items():
        sigma = SIGMA_REF * temp / T_SYS
        fits = np.array([fit_diameter(visibility(u) + rng.normal(0, sigma, u.size), d, t)
                         for _ in range(500)])
        results[name] = fits
        print(f"{name:32s} diameter {fits.mean():.3f} +/- {fits.std():.3f} micro-arcsec")

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    sample = visibility(u) + rng.normal(0, SIGMA_REF, u.size)
    ax[0].plot(u / 1e9, np.abs(sample), ".", label="noisy data")
    ax[0].plot(u / 1e9, np.abs(visibility(u)), label="model")
    ax[0].set(xlabel="Baseline (Gλ)", ylabel="|V|", title="Photon ring ringing")
    ax[0].legend()
    for name, fits in results.items():
        ax[1].hist(fits, bins=30, alpha=0.6, label=name)
    ax[1].set(xlabel="Fitted diameter (μas)", title="500 trials")
    ax[1].legend()
    fig.tight_layout()
    fig.savefig("photon_ring_results.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
