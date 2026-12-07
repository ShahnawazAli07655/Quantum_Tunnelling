# Quantum_Tunnelling
# ⚛️ Quantum Tunnelling Simulation Using Python

## 📌 Overview

This project presents a numerical simulation of **quantum tunnelling of an electron wave packet through a rectangular potential barrier** using Python.

The time evolution of the wave packet is obtained by numerically solving the one-dimensional time-dependent Schrödinger equation using the **Split-Operator Fourier Method (FFT)**.

The simulation visualizes the interaction of a Gaussian wave packet with a potential barrier and demonstrates the phenomenon of quantum tunnelling, in which a particle has a finite probability of penetrating a classically forbidden region.

## 📖 Physics and Mathematical Background

The one-dimensional time-dependent Schrödinger equation is

$$
i\hbar\frac{\partial\psi(x,t)}{\partial t}
=
-\frac{\hbar^2}{2m}\frac{\partial^2\psi(x,t)}{\partial x^2}
+V(x)\psi(x,t)
$$

where:

- $\psi(x,t)$ is the wave function.
- $\hbar$ is the reduced Planck constant.
- $m$ is the mass of the electron.
- $V(x)$ is the potential energy.

The Hamiltonian is separated into kinetic and potential energy operators:

$$
\hat{H}=\hat{T}+\hat{V}
$$

The time evolution operator is approximated using the second-order split-operator method:

$$

\hat{U}(\Delta t)\approx
e^{-i\hat{V}\Delta t/(2\hbar)}
e^{-i\hat{T}\Delta t/\hbar}
e^{-i\hat{V}\Delta t/(2\hbar)}

$$

The Fourier transform is used to evaluate the kinetic energy evolution efficiently in momentum space.

## ⚙️ Simulation Parameters

| Parameter | Value |
|:---|:---|
| Particle | Electron |
| Initial kinetic energy | 1.5 eV |
| Potential barrier height | 1.8 eV |
| Barrier width | 0.55 nm |
| Spatial domain | -20 nm to +20 nm |
| Number of grid points | 2048 |
| Time step | 0.02 fs |
| Initial wave packet centre | -10 nm |
| Gaussian width parameter | 2.5 nm |
| Total simulated time | 60 fs |

Since the initial kinetic energy is lower than the barrier height ($$E<V_0$$), the simulation demonstrates quantum tunnelling.

## 🔬 Numerical Method

The simulation follows these steps:

1. Define the spatial grid and rectangular potential barrier.
2. Construct an initial Gaussian wave packet with a specified momentum.
3. Normalize the initial wave function.
4. Calculate the kinetic energy evolution operator in Fourier space.
5. Apply the split-operator method to evolve the wave function in time.
6. Use absorbing imaginary potentials near the boundaries to minimize artificial wave reflections.
7. Visualize the probability density as the wave packet interacts with the barrier.

The probability density is given by

$$
\rho(x,t)=|\psi(x,t)|^2
$$

## 💻 Technologies Used

- Python 3
- NumPy
- Matplotlib
- Fast Fourier Transform (FFT)
- Matplotlib Animation

## 📦 Installation

Install the required Python libraries:

```bash
pip install numpy matplotlib
```

## ▶️ How to Run

Clone this repository:

```bash
git clone https://github.com/ShahNawazAli07655/Quantum-Tunnelling.git
```

Navigate to the project directory:

```bash
cd Quantum-Tunnelling
```

Run the simulation:

```bash
python Gaussian_Q.py
```

The animation window will display the time evolution of the electron probability density and the rectangular potential barrier.

## 📊 Expected Results

The simulation illustrates:

- Propagation of an initially localized Gaussian wave packet.
- Interaction of the wave packet with the potential barrier.
- Partial reflection of the incident wave packet.
- Transmission through the classically forbidden barrier due to quantum tunnelling.
-  ![Snap of the output](QT.png)
- **[View simulation](Quanta.mp4)** 

## 🚀 Possible Extensions

The simulation can be extended to investigate:

1. Dependence of transmission probability on barrier width.
2. Dependence of tunnelling on barrier height.
3. Variation of transmission with incident particle energy.
4. Effects of initial wave packet width.
5. Comparison of numerical results with analytical tunnelling predictions.
6. Numerical accuracy and convergence of the split-operator method.

## 🌌 Applications

Quantum tunnelling is an important phenomenon in several areas of physics, including:

- Alpha decay
- Scanning Tunnelling Microscopy (STM)
- Semiconductor devices
- Nuclear fusion
- Quantum transport

## 👨‍💻 Author

**Shah Nawaz Ali**  
Assistant Professor, Department of Physics  
Goalpara College, Assam, India

## 📜 Acknowledgement

This project is developed for computational exploration and visualization of fundamental concepts in quantum mechanics using Python.

## 📄 License

This project is available for educational and academic purposes.
