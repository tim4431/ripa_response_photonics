# EOM intermodulation versus number of tones, for the R3 "instability / 2D array size" reply.
# Ideal multi-tone phase modulation E(t) = exp(i sum_k beta_k cos(2 pi m_k t / T + phi_k)), tones on a common
# grid. N tones address N of K = 2N sites of the +1 band; the ghost level is the mean power at the unaddressed
# sites relative to the mean addressed-spot power. No RF-chain, TA, or optical-filter nonlinearity is modelled.
import numpy as np

rng = np.random.default_rng(1)
P = 2**17   # samples per period; aliasing is negligible for beta_rms <~ 1 rad
m0 = 4000   # first grid index of the +1 band
t = np.arange(P) / P


def run(N, beta_tone, phases):
    K = 2 * N
    sites = np.sort(rng.choice(K, N, replace=False))
    m = m0 + sites
    ph = rng.uniform(0, 2 * np.pi, N) if phases == 'random' else np.zeros(N)
    arg = (beta_tone * np.cos(2 * np.pi * np.outer(m, t) + ph[:, None])).sum(0)
    S = np.abs(np.fft.fft(np.exp(1j * arg)) / P)**2
    band = S[m0:m0 + K]
    on = np.zeros(K, bool)
    on[sites] = True
    return band[on].mean(), band[~on].mean(), band[~on].max()


def summary(N, beta_tone, phases, draws=6):
    r = [run(N, beta_tone, phases) for _ in range(draws)]
    spot = np.mean([x[0] for x in r])
    return spot, np.mean([x[1] for x in r]) / spot, np.mean([x[2] for x in r]) / spot


if __name__ == '__main__':
    for label, depth in [('fixed per-tone beta = 0.3 rad', lambda N: 0.3),
                         ('fixed total beta_rms = 1 rad', lambda N: 1.0 / np.sqrt(N))]:
        print(label)
        for phases in ['random', 'equal']:
            for N in [8, 16, 32, 64, 128]:
                spot, mean_g, max_g = summary(N, depth(N), phases)
                print(f'  {phases:6s} N={N:4d}  spot={spot:.2e}  mean ghost/spot={mean_g:.2e}  max ghost/spot={max_g:.2e}')
    print('N = 64, random phases, versus beta_rms')
    for b in [0.25, 0.5, 1.0]:
        print(f'  beta_rms={b}: mean ghost/spot={summary(64, b / np.sqrt(64), "random")[1]:.2e}')
