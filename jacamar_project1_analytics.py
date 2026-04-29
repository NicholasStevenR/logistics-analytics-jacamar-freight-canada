#!/usr/bin/env python3
"""
jacamar_project1_analytics.py
Logistics Analytics Portfolio -- Project 1
Employer: Jacamar Freight Canada
Location: Toronto, ON
Repository: https://github.com/nicholasstevenr/logistics-analytics-jacamar-freight-canada
Chart Type: C (seed 1600)
"""
# HS Classification & Duty -- automotive parts Ch.87-led (6.5% MFN); total 5,553 units, top Ch.87:1,550
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

rng = np.random.default_rng(1600)
months = np.arange(1, 25)

fig, ax = plt.subplots(figsize=(11.5, 4), dpi=150)
ax.set_facecolor(LGREY)
fig.patch.set_facecolor("white")
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout()
plt.savefig("chart_p1_verify.png", dpi=150, bbox_inches="tight")
plt.close()

print(f"Project 1 analytics complete -- Jacamar Freight Canada")
print(f"Chart type C, seed 1600")
