import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import *
hbar = 1.055e-34
m = 9.11e-31
eV = 1.602e-19
N = 2048
x_nm = np.linspace(-20, 20, N, endpoint=False)
x = x_nm * 1e-9
dx = x[1] - x[0]
V_0 = 1.8 * eV
a = 0.55e-9
V = np.zeros(N)
V[np.abs(x) <= a/2] = V_0
E = 1.5 * eV
k0 = np.sqrt(2*m*E)/hbar
x0 = -10e-9
sigma = 2.5e-9
psi = np.exp(-(x-x0)**2/(4*sigma**2)) * np.exp(1j*k0*x)
psi= psi /np.sqrt(np.sum(np.abs(psi)**2)*dx)
W = np.zeros(N)
left = x_nm < -16
right = x_nm > 16
W[left] = 2.0 * eV * ((-16-x_nm[left])/4)**2
W[right] = 2.0 * eV * ((x_nm[right]-16)/4)**2
# Fourier space
k = 2*np.pi*np.fft.fftfreq(N, d=dx)
# Time evolution
dt = 0.02e-15
V_half = np.exp(-1j*(V-1j*W)*dt/(2*hbar))
K_full = np.exp(-1j*hbar*k**2*dt/(2*m))
fig, ax = plt.subplots(figsize=(10, 5))
ax2 = ax.twinx()
ax.set_xlim(-20, 20)
ax.set_ylim(0, 0.35)
ax2.set_ylim(0, 2.5)
ax.set_xlabel("Position (nm)-->")
ax.set_ylabel("Probability Density (nm$^{-1}$)-->")
ax2.set_ylabel("Potential (eV)-->")
ax.set_title("Quantum Tunnelling")
line, = ax.plot([], [], color="crimson", lw=1.8)
ax2.fill_between(x_nm, 0, V/eV,color="skyblue", alpha=0.5)
time_text = ax.text(0.03, 0.92, "",transform=ax.transAxes)
# Animation update
def update(frame):
    global psi
    for _ in range(10):
        psi = V_half * psi
        psi = np.fft.ifft(K_full * np.fft.fft(psi))
        psi = V_half * psi
    density = np.abs(psi)**2 * 1e-9
    line.set_data(x_nm, density)
    time_text.set_text(f"Time = {frame*10*dt*1e15:.2f} fs")
    return line, time_text
ani = FuncAnimation(fig,update,frames=300,interval=30,blit=False)
plt.tight_layout()
plt.show()