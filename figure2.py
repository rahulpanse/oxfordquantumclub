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


def draw_pattern(ax, AH, AV, phi_H, phi_V, title):
  wt = np.linspace(0, 2 * np.pi, 400)
  EH = AH * np.cos(-wt + phi_H)
  EV = AV * np.cos(-wt + phi_V)

  # Bounding box [-1, 1] x [-1, 1] reference
  ax.plot(
      [-1, 1, 1, -1, -1],
      [-1, -1, 1, 1, -1],
      color="lightgray",
      linestyle=":",
      linewidth=1.1,
  )
  ax.axhline(0, color="gray", linestyle="--", linewidth=0.9)
  ax.axvline(0, color="gray", linestyle="--", linewidth=0.9)

  # Polarization trajectory
  ax.plot(EH, EV, color="#1f77b4", linewidth=2.4)

  # Direction arrows showing evolution as wt increases
  for idx in np.linspace(15, len(wt) - 25, 6, dtype=int):
    ax.annotate(
        "",
        xy=(EH[idx + 1], EV[idx + 1]),
        xytext=(EH[idx], EV[idx]),
        arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.8),
    )

  # Mark starting point at t = 0
  ax.scatter([EH[0]], [EV[0]], color="black", s=45, zorder=5, label="t = 0")

  ax.set_xlim(-1.3, 1.3)
  ax.set_ylim(-1.3, 1.3)
  ax.set_aspect("equal", adjustable="box")
  ax.set_xlabel("$E_H$")
  ax.set_ylabel("$E_V$")
  # Uses rcParams["axes.titlesize"] instead of a tiny hardcoded fontsize=10
  ax.set_title(title, pad=10)
  ax.grid(True, alpha=0.2)


inputs = [
    ("8(a): φH=0, φV=0", 1.0, 1.0, 0.0, 0.0),
    ("8(b): φH=0, φV=π/4", 1.0, 1.0, 0.0, np.pi / 4),
]

waveplates = [
    ("HWP (δφ = π)", np.pi),
    ("QWP (δφ = +π/2)", np.pi / 2),
    ("QWP (δφ = -π/2)", -np.pi / 2),
]

# Larger canvas + extra vertical spacing so two-line titles never collide
fig, axes = plt.subplots(2, 3, figsize=(15, 10.5))

for row, (in_label, AH, AV, phi_H, phi_V) in enumerate(inputs):
  for col, (wp_label, dphi) in enumerate(waveplates):
    new_phi_V = phi_V + dphi
    title = f"{in_label}\n+ {wp_label} → φ'V = {new_phi_V/np.pi:.2f}π"
    draw_pattern(axes[row, col], AH, AV, phi_H, new_phi_V, title)

axes[0, 0].legend(loc="upper right")
plt.tight_layout(h_pad=2.5, w_pad=2.0)

# Save directly as crisp vector PDF (or use PNG with dpi=300)
plt.savefig("polarization_patterns.pdf", bbox_inches="tight")
plt.show()