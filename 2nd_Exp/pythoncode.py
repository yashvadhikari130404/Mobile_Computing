import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erfc

N = 10**6

np.random.seed(100)

ip = np.random.rand(N) > 0.5
s = 2 * ip - 1

n = (1 / np.sqrt(2)) * (
    np.random.randn(N) + 1j * np.random.randn(N)
)

EB_NO_DB = np.arange(-3, 11)

nErr = np.zeros(len(EB_NO_DB))

for ii in range(len(EB_NO_DB)):

    y = s + 10**(-EB_NO_DB[ii] / 20) * n

    ip_hat = np.real(y) > 0

    nErr[ii] = np.sum(ip != ip_hat)

simBerr = nErr / N

theoryBerr = 0.5 * erfc(np.sqrt(10**(EB_NO_DB / 10)))

plt.figure()

plt.semilogy(EB_NO_DB, simBerr, 'mx-')
plt.semilogy(EB_NO_DB, theoryBerr, 'b-')

plt.axis([-3, 10, 10**-5, 0.5])

plt.grid(True)

plt.legend(['Simulated BER', 'Theoretical BER'])

plt.xlabel('E_b/N_0 (dB)')
plt.ylabel('Bit Error Rate')

plt.title('BER curve for BPSK modulation')



# for Rayleigh fading channel

EBNO_DB = np.arange(0, 36, 2)

nErr_ray = np.zeros(len(EBNO_DB))

for ii in range(len(EBNO_DB)):

    h = (1 / np.sqrt(2)) * (
        np.random.randn(N) + 1j * np.random.randn(N)
    )

    n = (1 / np.sqrt(2)) * (
        np.random.randn(N) + 1j * np.random.randn(N)
    )

    y = h * s + 10**(-EBNO_DB[ii] / 20) * n

    yhat = y / h

    ip_hat = np.real(yhat) > 0

    nErr_ray[ii] = np.sum(ip != ip_hat)

simBerr_ray = nErr_ray / N

theoryBerr_ray = 0.5 * (
    1 - np.sqrt(
        (10**(EBNO_DB / 10)) /
        ((10**(EBNO_DB / 10)) + 1)
    )
)

theoryBerr_awgn = 0.5 * erfc(
    np.sqrt(10**(EBNO_DB / 10))
)

plt.figure()

plt.semilogy(EBNO_DB, theoryBerr_awgn, 'd-')
plt.semilogy(EBNO_DB, theoryBerr_ray, 's-')
plt.semilogy(EBNO_DB, simBerr_ray, 'x-')

plt.axis([0, 35, 10**-5, 0.5])

plt.grid(True)

plt.legend([
    'AWGN theory',
    'Rayleigh theory',
    'Rayleigh simulated'
])

plt.xlabel('E_b/N_0 (dB)')
plt.ylabel('Bit Error Rate')

plt.title('BER for BPSK modulation in Rayleigh fading channel')

plt.show()