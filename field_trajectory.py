import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif"],
    "mathtext.fontset": "cm",
    "font.size": 15,
    "axes.labelsize": 16,
    "axes.titlesize": 14,
    "xtick.labelsize": 13,
    "ytick.labelsize": 13,
    "legend.fontsize": 12,
    "axes.linewidth": 1.3,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.top": True,
    "ytick.right": True,
})

# Defining the domain for wt
wt = np.linspace(0, 2 * np.pi, 500)

cases = [
    ("(a)", 1.0, 1.0, 0.0, 0.0),
    ("(b)", 1.0, 1.0, 0.0, np.pi / 4),
]

fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))

for ax, (label, AH, AV, phi_H, phi_V) in zip(axes, cases):
  # Electric field components (horizontal and vertical, respectively)
  Ex = AH * np.cos(-wt + phi_H)
  Ey = AV * np.cos(-wt + phi_V)

  ax.plot(Ex, Ey)
  ax.set_xlabel(r"$E_x$ (V/m)")
  ax.set_ylabel(r"$E_y$ (V/m)")
  ax.set_title(rf"{label}: $\phi_H = {phi_H/np.pi:.2g}\pi$, $\phi_V = {phi_V/np.pi:.2g}\pi$")
  ax.axis("equal")

plt.tight_layout()
plt.show()
plt.savefig("revised figure.pdf")